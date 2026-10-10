# WG EP02 5:00 Cut — Mix Plan

**Video:** `wg-ep02-5min-cut-nomix.mp4` (300.00s, 1920x1080@30, h264, no audio).
**Structure:** intro card (0:00-0:05) → TRANSITION (0:05-0:10) → 29 segments with 4 pacing holds (0:10-4:42) → outro cards (4:42-5:00).

## Dialogue placement (when Static lines finish rendering)

All times in the 5:00 timeline. Static = `~/workspace/voice-clone-work/static/ep02_lines/static_{TAG}.wav`.

| Time | Line | File | Notes |
|---|---|---|---|
| 0:16 | L1 | static_L1.wav | Over seg-10-1 flare |
| 0:32 | L2 | static_L2.wav | seg-11-1 |
| 0:36 | L3 | static_L3.wav | seg-11-1 |
| 0:43 | L4 | static_L4.wav | seg-11-3 |
| 0:48 | L5 | static_L5.wav | seg-12-1 roll call |
| 0:58 | L6 | static_L6.wav | seg-12-2 |
| 1:03 | L7 | static_L7.wav | seg-12-3 war fund |
| 1:06 | H3 | sombra test-h3.wav | seg-12-3 (Sombra, Damian Priest voice) |
| 1:12 | L8 | static_L8.wav | seg-13-1 dice |
| 1:44 | L9 | static_L9.wav | seg-14-1 arcade |
| 1:54 | L10 | static_L10.wav | seg-15-1 basketball |
| 2:04 | L11 | static_L11.wav | seg-16-1 bodega |
| 2:13 | L12 | static_L12.wav | seg-17-1 night market |
| 2:22 | L13 | static_L13.wav | seg-18-1 subway |
| 2:32 | L14 | static_L14.wav | seg-19-1 bridge |
| 2:41 | L15 | static_L15.wav | seg-20-1 parking |
| 2:49 | L16 | static_L16.wav | seg-21-1 skate park |
| 2:57 | C1 | cipher_c1.m4a | seg-22-1 trick bet |
| 3:00 | C2 | cipher_c2.m4a | seg-22-1 (over hold) |
| 3:11 | L17 | static_L17.wav | seg-23-1 studio + mic-feedback SFX |
| 3:20 | L18 | static_L18.wav | seg-24-1 carnival |
| 3:30 | C3 | cipher_c3.m4a | seg-25-1 grill flare |
| 3:36 | L20 | static_L20.wav | seg-26-1 pier |
| 3:44 | L21 | static_L21.wav | seg-27-1 fireworks (soft) |
| 4:09 | L22 | static_L22.wav | seg-28-1 photo |
| 4:39 | L23 | static_L23.wav | seg-29-1 button |

**Skipped per voice law:** P1/P2 (pilot not in cut), N1/N2 (Narrator PENDING — Bill $aber clone not ready; episode cuts clean without).

## Music bed

`music-bed-300s.wav` (in ~/workspace/wg-ep02-finish/): ritual drums 0:10-1:30 (−6dB under dialogue) → Black Heat 1:10-3:09 (−4dB under Act 2) → blocsonic 3:09-4:42 (softer, Act 3).

## SFX

- `sfx-mic-feedback.wav` at 3:11 (L17's studio mic — scripted, keep it)
- `sfx-subbass-hit.wav` at 0:10 (S10 flare)

## Mix chain

Dialogue → loudnorm I=-16 TP=-1.5 → duck music −6dB (Act 1) / −4dB (Act 2) under dialogue → final AAC 128k.
