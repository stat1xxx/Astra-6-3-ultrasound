# code

| File | What it does |
|---|---|
| `recolor.py` | palette pass: HUD hues → cyan / gold, pink tint → navy, white chart → dark chart (lightness inverted, line colours kept and remapped); redraws the chart title, the nub label and the footer |

```bash
python code/recolor.py test 12        # one frame at 12 s -> o_12.jpg
python code/recolor.py run            # whole film, in.mp4 -> v.mp4
```
