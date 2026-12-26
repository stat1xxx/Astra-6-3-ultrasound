"""Fig. 1: the four-AI race, from data/race.csv. Run from repo root."""
import csv, pathlib, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
R = pathlib.Path(__file__).resolve().parent.parent
plt.rcParams.update({'figure.facecolor': '#060e18', 'axes.facecolor': '#060e18', 'text.color': '#e6edf3', 'axes.labelcolor': '#9aa7b4',
                     'xtick.color': '#9aa7b4', 'ytick.color': '#9aa7b4', 'axes.edgecolor': '#2b3a4a', 'font.family': 'monospace', 'font.size': 11})
rows = list(csv.DictReader(open(R / 'data/race.csv'))); t = [float(r['t_s']) for r in rows]
fig, ax = plt.subplots(figsize=(10, 4.8))
for key, name, col in (('astra', 'GPT-6.3 Astra', '#ffcc4d'), ('gemini', 'Gemini', '#5b8cff'), ('deepseek', 'DeepSeek', '#2fc6a8'), ('claude', 'Claude', '#c58cf0')):
    ax.plot(t, [float(r[f'{key}_girl_pct']) for r in rows], color=col, lw=2.2, label=name)
ax.axhline(50, color='#2b3a4a', ls='--', lw=1); ax.set_ylim(0, 100); ax.set_xlim(0, 20.5)
ax.set_yticks([0, 25, 50, 75, 100]); ax.set_yticklabels(['BOY', '25%', '50/50', '75%', 'GIRL'])
ax.set_xlabel('time in film (s)'); ax.set_ylabel('probability of a girl'); ax.legend(frameon=False, loc='upper left')
ax.set_title('Four AIs, one 14-week scan', loc='left', color='#e6edf3')
fig.tight_layout(); fig.savefig(R / 'figures/01-race.png', dpi=130); print('ok')
