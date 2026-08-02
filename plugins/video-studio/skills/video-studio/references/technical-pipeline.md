# Technical pipeline

## Ingest and proxies

Probe before decoding. Detect damaged files, rotation metadata, VFR, HDR/SDR, color primaries, audio sample rate, channel layout, and time-base anomalies. Create analysis proxies with preserved aspect and synchronized audio; never use proxies for the final export.

Normalize only when necessary. Do not silently reinterpret HDR as SDR. If tone mapping is required, state the target and inspect highlights and skin tones.

## Picture

Evaluate exposure, white balance, contrast, saturation, noise, flicker, stabilization, and shot-to-shot consistency on representative frames and scopes. Correct problems rather than imposing a preset. Avoid crushed blacks, clipped highlights, plastic skin, oversaturation, excessive sharpening, and stabilization crops that damage composition.

For vertical reframing, track the meaningful subject, not merely the largest face. Review every subject handoff, cut, graphic, screen recording, and moment with multiple speakers. Prefer designed split-screen or letterboxing when a destructive crop loses essential information.

## Audio

Check clipping, hum, broadband noise, room changes, intelligibility, phase, channel imbalance, and loudness. Preserve natural speech. Use denoise and gating conservatively; aggressive cleanup creates metallic artifacts. Apply short fades at cut boundaries and verify them by listening.

Match loudness to the intended delivery profile and record the measured integrated loudness and true peak. Never invent speech, clone a voice, or replace meaning without explicit approval.

## Encoding

Render finals from sources through the fewest reasonable lossy generations. Use H.264/AAC MP4 for broad compatibility unless the destination requires another codec. Use `yuv420p` and faststart for shareable files. Preserve a higher-quality master when downstream reuse is likely.
