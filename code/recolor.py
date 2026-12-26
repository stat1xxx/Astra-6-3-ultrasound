import sys, subprocess, numpy as np, cv2, cairocffi as cairo
W, H, FPS = 1080, 1350, 30
CHART_Y = 780
# top hue map: pink/red bright->gold, dark->navy; yellow->cyan; green->cyan; orange->gold
def build_lut(top):
    lut = np.arange(180, dtype=np.uint8)
    for h in range(180):
        if h >= 150 or h <= 5: lut[h] = 22
        elif 6 <= h <= 16: lut[h] = 22 if top else 140
        elif 17 <= h <= 32 and top: lut[h] = 97
        elif 35 <= h <= 80: lut[h] = 97 if top else h
    return lut
LUT_T, LUT_B = build_lut(True), build_lut(False)
def remap(img, lut, smin=45):
    hls = cv2.cvtColor(img, cv2.COLOR_BGR2HLS_FULL if False else cv2.COLOR_BGR2HLS)
    h, l, s = cv2.split(hls)
    h2 = cv2.LUT(np.concatenate([h, np.zeros_like(h)], 1)[:, :h.shape[1]] if False else h, np.concatenate([lut, np.arange(180, 256, dtype=np.uint8)]))
    sat = s > smin
    red = ((h >= (130 if smin < 30 else 150)) | (h <= 5)) & sat
    darkred = red & ((l < 70) | (s < 120)) if smin < 30 else red & (l < 70)
    h2 = np.where(darkred, 108, h2).astype(np.uint8)
    s2 = np.where(darkred, np.minimum(s, 150), s).astype(np.uint8)
    h2 = np.where(sat, h2, h).astype(np.uint8)
    return cv2.cvtColor(cv2.merge([h2, l, s2]), cv2.COLOR_HLS2BGR)
def chart(img):
    hls = cv2.cvtColor(img, cv2.COLOR_BGR2HLS); h, l, s = cv2.split(hls)
    colorful = (s > 110) & (l > 40) & (l < 215)
    l2 = np.where(colorful, np.clip(l.astype(int) + 25, 0, 235), 255 - l.astype(int)).astype(np.uint8)
    # light tints (e.g. pink fill) become dark tints
    out = cv2.cvtColor(cv2.merge([h, l2, s]), cv2.COLOR_HLS2BGR)
    out = remap(out, LUT_B, 40)
    navy = np.array([24, 14, 6], np.float32)       # BGR #060e18
    k = (1 - l2.astype(np.float32) / 255.0)[..., None] ** 6
    return np.clip(out.astype(np.float32) * (1 - k * 0) + navy * k, 0, 255).astype(np.uint8)
CY = (0.35, 0.85, 1.0); GOLD = (1, 0.8, 0.3); DIM = (0.6, 0.66, 0.74)
def ss(a, b, x): x = min(1, max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x)
def overlay(fr, t):
    f4 = np.zeros((H, W, 4), np.uint8); f4[..., :3] = fr; f4[..., 3] = 255
    surf = cairo.ImageSurface.create_for_data(memoryview(f4.reshape(-1)), cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(surf)
    b, g, r = [int(v) for v in fr[1000, 1060]]
    cr.set_source_rgb(r / 255, g / 255, b / 255); cr.rectangle(28, 796, 880, 94); cr.fill()
    cr.rectangle(0, 1318, W, 32); cr.fill()
    cr.set_source_rgba(*CY, 0.35); cr.set_line_width(1); cr.move_to(48, 1311.5); cr.line_to(1032, 1311.5); cr.stroke()
    def txt(s, x, y, size, col, a, font, bold=True):
        if a <= 0: return
        cr.select_font_face(font, 0, 1 if bold else 0); cr.set_font_size(size); cr.set_source_rgba(*col, a); cr.move_to(x, y); cr.show_text(s)
    k = ss(21.0, 21.5, t)
    cr.set_source_rgba(*CY, 1 - k); cr.rectangle(48, 806, 5, 70); cr.fill()
    txt('BOY OR GIRL? 4 AIs READ THE ULTRASOUND', 66, 846, 38, (1, 1, 1), 1 - k, 'Oxanium')
    txt('live 14-week scan · probability of a girl', 68, 876, 18, DIM, 1 - k, 'JetBrains Mono', False)
    cr.set_source_rgba(*GOLD, k); cr.rectangle(48, 806, 5, 70); cr.fill()
    txt("IT'S A GIRL", 66, 852, 50, GOLD, k, 'Orbitron')
    txt('Astra called it at 4.9 s · the others are still guessing', 68, 880, 18, DIM, k, 'JetBrains Mono', False)
    if 9.0 <= t < 21.05:
        a = min(1, (t - 9.0) / 0.4) if t < 9.4 else 1
        x0, y0, w0, h0 = 642, 404, 184, 27
        cr.new_path(); cr.set_source_rgba(0.0, 0.06, 0.09, 1); cr.rectangle(x0 - 1, y0 - 1, w0 + 2, h0 + 2); cr.fill()
        r = 4; cr.new_path(); cr.arc(x0 + w0 - r, y0 + r, r, -1.5708, 0); cr.arc(x0 + w0 - r, y0 + h0 - r, r, 0, 1.5708); cr.arc(x0 + r, y0 + h0 - r, r, 1.5708, 3.1416); cr.arc(x0 + r, y0 + r, r, 3.1416, 4.7124); cr.close_path()
        cr.set_source_rgba(*GOLD, a); cr.set_line_width(1.6); cr.stroke()
        cr.select_font_face('JetBrains Mono', 0, 0); cr.set_font_size(15); s2 = 'NUB 8° < 30° → GIRL'
        w2 = cr.text_extents(s2)[4]; cr.set_source_rgba(*GOLD, a); cr.move_to(x0 + w0 / 2 - w2 / 2, y0 + 19); cr.show_text(s2)
    cr.select_font_face('JetBrains Mono', 0, 0); cr.set_font_size(13); s_ = 'Fictional AI concept  ·  stock ultrasound footage'
    w = cr.text_extents(s_)[4]; cr.set_source_rgba(*DIM, 1); cr.move_to(W / 2 - w / 2, 1338); cr.show_text(s_)
    surf.flush(); return f4[..., :3].copy()
def process(fr, t):
    out = fr.copy()
    out[:CHART_Y] = remap(fr[:CHART_Y], LUT_T, 15)
    ecg = fr[575:680, 60:380]; e = remap(ecg, LUT_T)
    hsv = cv2.cvtColor(e, cv2.COLOR_BGR2HSV); m = (hsv[..., 0] > 15) & (hsv[..., 0] < 30) & (hsv[..., 1] > 60)
    hsv[..., 0] = np.where(m, 97, hsv[..., 0]); out[575:680, 60:380] = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
    out[CHART_Y:] = chart(fr[CHART_Y:])
    return overlay(out, t)
if __name__ == '__main__':
    if sys.argv[1] == 'test':
        for v in sys.argv[2:]:
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', v, '-i', 'in.mp4', '-frames:v', '1', '/tmp/x.png'])
            cv2.imwrite(f'o_{v}.jpg', process(cv2.imread('/tmp/x.png'), float(v)))
    else:
        rd = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', 'in.mp4', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
        wr = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', 'v.mp4'], stdin=subprocess.PIPE)
        n = W * H * 3; i = 0
        while True:
            b = rd.stdout.read(n)
            if len(b) < n: break
            wr.stdin.write(process(np.frombuffer(b, np.uint8).reshape(H, W, 3), i / FPS).tobytes()); i += 1
        wr.stdin.close(); wr.wait(); print(i)
