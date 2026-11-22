# HANDOFF — Wizard Gang Storage

**Last updated: 2026-11-22 (America/New_York).**
**Repo:** `mhvnsnt/wizard-gang-storage` (PRIVATE), default branch `main`.
**Purpose of this file:** any agent that picks up work here reads this FIRST, then the linked docs. It states what we've done, where we're at, and what we're working toward — so the owner can say "go to this repo, pick up the work" and you just know. Update this file in the same PR whenever the state changes (add, don't delete).

## 1. What this repo is

Second-copy archive of Wizard Gang production assets — voice, masters manifests, docs. Large video lives in B2; this repo holds everything under GitHub file limits. It is STORAGE, not the show repo: its job is that nothing is ever lost, and anything can be pulled back.

Wizard Gang canon (settled as HIS, not invention): Echo copies Cipher. Kiko is the dry observational detective. The Bill $aber voice references — "All 9", "Creepin N Lurkin", "Hallelujah" — are all fine to use; his confirmed voice ("All 9") now voices Ashes and the Narrator in Wizard Gang EP02. Pipeline One is the base layer: whole-figure motion through video generation, silent clips with voices laid in post. Kiko v4 is cleaned — floating splash stripped, right shoe restored, movement untouched — with paint fused into the art itself left for his call.

## 2. Where we're at

### DONE
- **AnimLab wire-up (2026-11-22, PR #6 merged, d347495).** AnimLab v0.2.27: pipeline stage — binary LANDED, Pipeline One wired; fetch script (Kaggle no-auth flow, Release home, v0.2.27 hashes); README with real install commands. Same wire-up as cape-jones (#426) and dream-girl (#92), add-only.
- **Release:** `wg-ep01-dialogue-smalls-20261017` (2026-10-17).

### IN PROGRESS
- **Anti-clobber law docs (open PRs #4 and #5).** #4 proposes the ANTI-CLOBBER LAW (owner 2026-10-17); #5 the ANTI-CLOBBER LAWS from the DXMMII 54k-file wipe. Both open, not merged. The law itself is already standing everywhere — these PRs are the paperwork catching up.

### BLOCKED
- **AnimLab smoke PARTIAL (same as the other show repos).** Installs and launches, but the board was NEVER opened — stuck at the first-run workspace chooser (no window manager; Tauri localstorage). Vector drawing, rig/deformer, export all UNPROVEN. Grease Pencil stays the core until AnimLab proves on a real shot.
- **Nothing else blocked.** This is an archive repo: its blockers are the show repos' blockers, not its own.

## 3. What we're working toward

**The goal:** every Wizard Gang production asset has a safe second copy here (or in B2 for large video), with manifests that say what each asset is and where its other copy lives — so any asset can be pulled back, verified, and used, and nothing is ever lost to a disk cleanup or a VM wipe.

**The bar:** the archive is complete and pull-back-proven. A listing alone is not proof — retrievability is proven by actually pulling the asset back. Disk is a cache, not storage: everything on disk must also live in a store.

## 4. Standing rules that apply here

- **Branch → PR → merge, always.** Never push to main directly. Add-only, zero-conflict PRs, no force pushes.
- **Checkpoint-and-save law:** CHECKPOINT.md first, update after every step; the repo is the save; resume, never restart.
- **No-temp-storage law:** nothing in /tmp or any wipeable location, ever. Everything goes straight into the repo or a durable folder the second it exists.
- **No-gaps / solve-it law:** a gap or block is never the end of the work — route-switch until it's done or every reasonable route is exhausted with exact errors recorded.
- **Real-source-only:** every part comes from the actual source code and files, wired up fully. No hand-tooled lookalikes.
- **Anti-clobber laws (owner, 2026-10-17):** add, don't delete; never overwrite working files. Born from the DXMMII 54k-file wipe. This repo exists because of that lesson — never be the repo that loses things.
- **Safe-storage-first:** everything lives in at least TWO places (local disk AND TeraBox or GitHub). Upload → verify byte-identical → THEN delete from disk. Never delete before safe storage is verified.
- **Never kill in-progress work.** Never delete game files or other lanes' work without the standing verification rules.
- **Sign-in standing approval:** Google/Gmail (fmmg.mars@gmail.com) and GitHub (mhvnsnt) are blanket-approved forever. Never ask him to do sign-in steps himself.

## 5. Key files and paths

| What | Where |
|---|---|
| Voice / masters manifests / docs | Repo root (see README) — voice, masters manifests, docs |
| Large video | B2 (not in this repo — GitHub file limits) |
| AnimLab wire-up | `tools/animlab/` + pipeline docs (PR #6) |
| Releases | `wg-ep01-dialogue-smalls-20261017` |
| Open PRs | #4 law: ANTI-CLOBBER LAW (owner 2026-10-17) · #5 ANTI-CLOBBER LAWS (owner 2026-10-17 — the DXMMII 54k-file wipe) |

## 6. Open decisions needing the owner

- **PRs #4 / #5 (anti-clobber law docs):** merge, or hold? His call if it needs one — the law is already standing, so this is paperwork, not a behavior change.
- **Kiko v4 paint-fused-into-art:** left for his call (per the canon note in §1). A storage repo doesn't decide it — the show lane asks him.

## 7. How to pick up

1. Read this HANDOFF.md first, then the README / manifests in the repo.
2. Check what other agents are already doing before starting anything (never start a duplicate session).
3. Resume from the stated next step — PRs #4/#5 are the only open items; new archiving follows the safe-storage pipeline (upload → verify → then clear disk). Never restart, never re-derive finished work.
4. Land work branch → PR → merge, add-only. Stage finished work to the repo as it lands.
5. Update this HANDOFF.md in the same PR when the state changes. Verify pull-back before claiming anything is safely stored.
