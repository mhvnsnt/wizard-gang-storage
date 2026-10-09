# wizard-gang-storage — Wizard Gang Production Archive (second copy)

Private archive of Wizard Gang production assets. Everything here is under
GitHub's file limits (no single file >90MB).

## Layout
- `docs/` — screenplay, storyboard, dialogue, provenance, voice status,
  EP02 spec/shot list/likeness bible/identity protocol/video build, research notes
- `rig-proofs/` — wizard character rig-proof reports (from God Molecule Show Studio tooling)
- `scripts/` — regenerable assembly/build scripts (assemble EP01/EP02, segment renderer)
- `voice/` — character voice recordings (mp3)
- `audio-stems/` — original audio stems, silence tracks (m4a)
- `character-refs/` — character reference sheets and expression/pose stills (jpg/png)
- `stills/` — EP02 animated-shot QC frames and generation thumbnails (jpg)
- `manifests/` — shot lists, stills manifest, segment lists, render logs
- `generation-records/` — media-generation records (json) for EP02 animated shots

## Large video lives OUTSIDE this repo
All video files (.mp4 masters, pilot cuts, episode renders) live in
Backblaze B2, bucket **wizard-gang-masters**. Voice-model weight files live in
B2 bucket **wizard-gang-voice**. This repo never holds video or model weights.

## Source of truth
Primary working copy: `TRIPPEDD-Production-studios-` repo,
`production/WIZARD_GANG_EP01/`. This archive is the second copy — originals are
never moved or deleted when archived here.
