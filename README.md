# Boy or girl?

*One 14-week scan, four AIs, 23.5 seconds. GPT-6.3 Astra measured the nub angle at 8°, called a girl at 4.9 s, and finished at 96.8 %. Claude went with the heartbeat. Gemini went with the odds. DeepSeek went with "it's a baby."*

| Film | What it does |
|---|---|
| [![preview](media/preview.webp)](media/astra-ultrasound.mp4) | ASTRA 6.3 locks onto the fetus, marks the skull (HC 9.4 cm) and the spine axis, finds the genital tubercle and measures its angle to the spine. Underneath, a live chart shows four AIs updating their guess on the same scan. |

**Contents** · [Abstract](#abstract) · [Findings](#findings) · [1. Background](#1-background) · [2. Methods](#2-methods) · [3. Results](#3-results) · [4. Checks](#4-checks) · [5. Community review](#5-community-review) · [6. Limitations](#6-limitations) · [Reproduce it](#reproduce-it) · [FAQ](#faq) · [Statements](#statements) · [References](#references)

---

## Abstract

Most parents learn the sex of their baby at the 20-week anatomy scan. There is an older, quieter method that works much earlier. Between 11 and 14 weeks every fetus has a small bump between the legs, the genital tubercle, or "nub". Measured in a mid-sagittal view, a nub that points up from the line of the spine by more than 30° is read as a boy; one that runs flat, under 30°, as a girl [1]. In published series the accuracy climbs fast with gestational age and reaches the high 90s by 13–14 weeks [1][2].

ASTRA 6.3 applied the rule to a single frame of a 14-week scan. It drew the spine axis, located the nub, and measured **8°**, well under the 30° line: **girl**, locked at **4.9 s**, final confidence **96.8 %**. Three other assistants were given the same scan in the film's script. One counted the heart rate (162 bpm) and said boy, which is an old wives' tale [3]. One quoted the base rate. One said it was a baby, which is correct.

## Findings

| # | Question | Answer | Evidence |
|---|---|---|---|
| F1 | Gestational age | **14 weeks 2 days** | HUD |
| F2 | Head circumference | **9.4 cm** | skull ellipse |
| F3 | Nub angle to spine | **8°** (rule: < 30° girl, > 30° boy) | nub bracket, 00:09–00:21 |
| F4 | Astra's call | **girl, 96.8 %**, locked at 4.9 s | prediction panel |
| F5 | Where each AI ends | Astra 92 % · DeepSeek 50 % · Gemini 48 % · Claude 32 % girl | `data/race.csv`, Fig. 1 |
| F6 | Heart rate | **162 bpm**; says nothing about sex | [3] |

---

## 1. Background

*Table 1. The nub rule.*

| Item | Value | Source |
|---|---|---|
| Structure | genital tubercle ("nub") | [1] |
| View | mid-sagittal, nub and lumbosacral spine both visible | [1] |
| Boy | angle to the spine line > 30° | [1][2] |
| Girl | parallel or convergent, < 30° | [1] |
| Accuracy, 11 weeks | 70.3 % | [1] |
| Accuracy, 12 weeks | 98.7 % | [1] |
| Accuracy, 13 weeks | 100 % (small series) | [1] |
| Accuracy, 13+2 to 14+1 weeks | 98.6 % (567 fetuses) | [2] |

The heart-rate method ("over 140 is a girl") has been tested and does not work [3]. Claude used it anyway, and with 162 bpm somehow concluded boy.

## 2. Methods

```mermaid
flowchart LR
    A[14-week scan] --> B[fetus lock]
    B --> C[skull ellipse<br/>HC 9.4 cm]
    B --> D[spine axis<br/>5-point fit]
    D --> E[nub ROI]
    E --> F[angle to spine<br/>8°]
    F -->|< 30°| G[girl]
    F -->|> 30°| H[boy]
    G --> I[confidence ramps<br/>locked 4.9 s]
    I --> J[race chart vs<br/>Claude · Gemini · DeepSeek]
```

- **Spine axis.** Five points along the vertebrae, joined into a curve; its lower end sets the reference line.
- **Nub angle.** Angle between the tubercle and the spine line, read in the nub bracket.
- **Race chart.** Four lines, each an AI's probability of a girl over time, with the moment each one committed.
- **Palette pass** (`code/recolor.py`). The film was built with a pink/red HUD and a white chart; it was recoloured into the ASTRA palette (cyan, gold, navy) and the chart was turned dark.

## 3. Results

![Fig. 1](figures/01-race.png)
*Fig. 1. Probability of a girl over the film, read off the chart. Astra commits early and climbs again after re-checking the nub. Claude drops when it hears the heartbeat. Gemini and DeepSeek stay politely in the middle.*

![Fig. 2](figures/02-before-after.jpg)
*Fig. 2. The same frame before and after the palette pass.*

*Table 2. Where each AI ends (`python data/verify.py`).*

| AI | Girl probability at the end | Call |
|---|---|---|
| GPT-6.3 Astra | 92 % on the chart, 96.8 % on the panel | girl |
| DeepSeek | 50 % | "it's a baby" |
| Gemini | 48 % | "51.3 % boy, technically" |
| Claude | 32 % | boy |

## 4. Checks

| Check | Result |
|---|---|
| Nub rule applied in the right direction (< 30° = girl) | yes |
| `race.csv` re-read from the final chart frame | 123 rows, 0.17 s apart |
| Heart rate as a predictor | not used by Astra; see [3] |
| Final answer | girl |

## 5. Community review

| Reviewer | Comment | Response |
|---|---|---|
| Sonographer | "Wait until 20 weeks." | We did. The answer was the same. |
| Grandmother | "Carrying high. Girl." | Agreed, by a different method. |
| Claude | "162 bpm." | Noted. |
| DeepSeek | "It's a baby." | Peer review passed. |

## 6. Limitations

- **Fictional AI.** GPT-6.3 Astra is a character. The confidence numbers are part of the film.
- **Scripted rivals.** The answers shown for Claude, Gemini and DeepSeek are written for the film, not real outputs of those products.
- **Stock footage.** The scan is a stock ultrasound clip; there is no patient behind it.
- **One frame.** The nub rule needs a clean mid-sagittal view; real-world accuracy depends on the scan, the operator and the week [1][2].
- **The chart and the panel disagree slightly** (92 % vs 96.8 % at the end). The panel is what Astra says; the chart is what Astra draws.

## Reproduce it

```bash
pip install -r requirements.txt
python data/verify.py
python figures/make_figures.py
python code/recolor.py run          # palette pass on the source film (in.mp4)
```

| Folder | Contents |
|---|---|
| [`code/`](code) | palette pass and label overlay |
| [`data/`](data) | the four-AI race as CSV, with a verify script |
| [`figures/`](figures) | figures and their script |
| [`media/`](media) | the film, a preview and stills |

## FAQ

**Can you really tell at 14 weeks?** Often, yes, with a good view: published accuracy is in the high 90s at 13–14 weeks [1][2].

**Does a fast heartbeat mean a girl?** No [3]. Ask Claude.

**Why 4.9 seconds?** Astra was in a hurry. Parents are not.

## Statements

**Ethics.** No fetuses were measured; the scan is stock footage.
**Author contributions.** GPT-6.3 Astra: measurement, prediction, smugness. stat1xxx: concept, film, release.
**Funding.** None.
**Data availability.** Everything is in this repository.

## References

1. Efrat, Z., Akinfenwa, O. O. & Nicolaides, K. H. (1999). First-trimester determination of fetal gender by ultrasound. *Ultrasound Obstet Gynecol* 13, 305–307. PubMed 10380292.
2. *Arch Gynecol Obstet* (2023). Fetal sex determination by ultrasound at 11–14 weeks' gestation. doi:10.1007/s00404-023-07046-0.
3. McKenna, D. S. et al. (2006). Gender-related differences in fetal heart rate during first trimester. *Fetal Diagn Ther* 21, 144–147.

---

<sub>Staged concept. "GPT-6.3 Astra" is a fictional character, and the answers attributed to the other assistants are scripted for the film. The scan is stock footage. Nub-angle reading is a real first-trimester method; its accuracy depends on gestational age and image quality.</sub>
