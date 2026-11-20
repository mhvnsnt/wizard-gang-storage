# Wizard Gang — Pipeline Stage Map (Harmony + Free Stack)

Branch: `tools/free-stack-wireup-20261120` (no merge, no PR).
Binaries: release `harmony-equivalents-20261120` + release
`production-stack-free-20261120`, both on mhvnsnt/dream-girl.
Fetch + verify all 10 binaries: `bash tools/free-stack/fetch-verify.sh`.

## Standing rule

**Pipeline One is the base layer.** These tools join for draw / rig /
composite experiments on top of Pipeline One — they do not replace it.
No repo pipeline doc exists in wizard-gang-storage yet (root holds
`AGENTS.md`, `WORKING-METHOD.md`, `docs/`, `drive-archive/` and no
`tools/` dir at all), so the slots below are per the owner wire-up brief
2026-11-20: Pipeline One base + this stack as the experiment layer.

## Stage map — each tool's exact slot in the Wizard Gang pipeline

| Tool | Version | Slot in this show's pipeline | Status |
|---|---|---|---|
| **Tahoma2D** (already wired in dream-girl, NOT re-pulled) | 1.6.3 | **Spine / best single Harmony equivalent.** Drawing, Xsheet, pegs, cameras, effects, headless render, bundled Rhubarb lip sync — the draw/produce/composite seat Pipeline One builds on. | LANDED (dream-girl) |
| **Synfig Studio** | 1.5.5 | **Rig / tween (cut-out).** Bone-rigged cut-out characters + automatic vector tweening — the best NEW pull; the one thing Tahoma2D does not do natively at the same depth. Pose keys, let the tweener do the in-betweens. | LANDED |
| **Glaxnimate** | 0.6.0 | **Motion graphics / Lottie.** Titles, UI motion, Lottie + animated SVG export, Kdenlive companion. Not character rigging. | LANDED |
| **Enve** | continuous d919d4d (2021-06-22) | **Spare vector / rigging seat.** Real and working, but **STALE upstream (last push 2022-09-25)** — do not plan new production on it without an eval; Synfig is the live rigging pick. | LANDED (stale) |
| **Wick Editor** | 1.19.0 pre-release (2020-12-11) | **Quick vector cartoons + interactive.** Flash-style drawing, timeline, symbols, motion tweens, in-editor JavaScript (games/interactive clips). **Desktop builds stale since 2020** — web editor at editor.wickeditor.com is live. | LANDED (stale desktop) |
| **AniCraft** | 0.2.1 | **Animate-format interchange experiments.** Clean-room Adobe Animate reimplementation (XFL/FLA/SWF per project description); shape tweens, Bone tool, camera layer. FLA-compat test against a real .fla still owed. | LANDED |
| **Pencil2D** | 0.7.2 | **Hand-drawn roughs / timing.** Lightweight raster+vector frame-by-frame, onion skin — TVPaint slot (lightweight end) for roughs, timing tests, simple hand-drawn cuts. | LANDED |
| **Rigby2D** | 0.5.1 | **Skeletal / game-runtime rig experiments.** 2D skeletal/mesh/IK/physics editor, JSON/.skel export — the live Spine/Moho cover. Complement, not core. | LANDED |
| **Olive** | 0.2.0-nightly (8ac191ce) | **Node-edit experiments only.** Alpha secondary NLE, upstream PAUSED — do NOT cut deadline work in it. Kdenlive is the editor for real work. | LANDED (alpha) |
| **Kdenlive** | 26.08.3 | **Finish — primary NLE.** Cutting episodes, assembling renders, subtitles, colour. | LANDED |
| **Douga** | build 1116 | **Pen-first cel timing (Windows-only).** Real dope sheet (keys, holds, loops, exposure on ones/twos) for hand-drawn timing work. Free exports carry a small "made with douga.app" watermark. | LANDED (Windows-only) |

## GPU routes (owner law: no-GPU is never an excuse)

GPU-dependent work (Rigby2D EGL, Kdenlive OpenGL) runs on a working GPU
source — **Kaggle GPU first** (validated live 2026-11-20: `kaggle kernels
list --mine` returns marsfmmg's kernels; T4/P100 free tier, 30 hrs/wk),
**Colab second** (free-tier T4 notebook via browser). Lightning AI is down
until its watch reports recovery; Oracle Cloud free tier is CPU-only and
is not a GPU route. Never write "can't run here / no GPU on this box" as
a blocker — route the test to Kaggle.

## What is NOT in this pipeline

- Toon Boom Harmony itself — paid, closed-source, subscription-only. The
  stack above composes its coverage; no single free tool replaces it.
- AnimLab — already staged on branch `tools/animlab-wireup-20261120`,
  NOT re-staged here.
- OpenToonz 1.8.0 — docs-only (cape-jones PR #165); no Linux binary,
  Tahoma2D carries the role.
