---
name: video-studio
description: Analyze, edit, enhance, subtitle, reframe, and package raw video footage into polished long-form edits and social clips. Use when Codex must inspect one or many source videos, identify strong moments in long recordings, create shorts or reels, remove mistakes and dead time, correct color or lighting conservatively, clean and normalize audio, generate accurate subtitles, adapt aspect ratios, add optional motion graphics, iterate previews, or deliver production-ready video files without altering originals.
---

# Video Studio

Edit real footage non-destructively. Treat editorial judgment, technical correctness, and reviewability as separate concerns.

## Core rules

- Preserve every source file byte-for-byte. Write only inside the selected video project root.
- Inspect first, propose the editorial strategy second, render third. Never cut merely because silence or a filler word exists.
- Keep facts, transcript text, editorial inference, requested changes, and generated material distinguishable.
- Use local processing by default. Never upload footage, voices, transcripts, faces, or client material without explicit approval.
- Build proxies for analysis and previews; render the final from original media.
- Keep one canonical EDL and subtitle source. Every output must be reproducible from recorded inputs and settings.
- Never claim that a clip will go viral. Rank candidates by observable editorial qualities and explain uncertainty.
- Correct color, lighting, stabilization, and noise conservatively. Report damage that cannot be recovered.
- Require no code work from the operator. Detect dependencies, install safe local dependencies when authorized, and explain only material choices.

## Workflow

### 1. Initialize and inventory

Run `python scripts/init_video_project.py <project-root>`. If `_inputs/raw/` is empty, return control so the operator can drop all source material there; do not make them sort files manually. Resume automatically when material exists.

Run `python scripts/video_doctor.py --require-core` and `python scripts/inventory_media.py <project-root>/_inputs/raw <project-root>/.video-studio/media-inventory.json`. Read [workflow.md](references/workflow.md) and [technical-pipeline.md](references/technical-pipeline.md).

Inspect duration, streams, orientation, frame rate, variable-frame-rate risk, audio layout, resolution, rotation, transfer characteristics, file size, and obvious corruption. Estimate proxy, transcription, and render cost before starting expensive work.

### 2. Understand the material

Generate low-resolution proxies and representative frames. Transcribe speech with word timestamps and source identifiers. Prefer local `faster-whisper`; use another local engine when it is clearly better. Offer cloud transcription only when quality or turnaround materially improves and the operator approves upload and cost.

Read the full transcript and inspect visuals around decisions. Identify speakers, topics, retakes, mistakes, demonstrations, reactions, scene changes, audio problems, exposure shifts, and context needed to avoid misleading excerpts. Cache transcripts by source fingerprint.

Ask only questions that materially change the edit: intended audience/platform, desired outputs, tone/pacing, mandatory or forbidden moments, brand assets, language, and whether judgment is delegated. Infer non-critical choices and expose them in the strategy.

### 3. Select long-form structure and social candidates

Read [editorial-selection.md](references/editorial-selection.md). For a long source, produce a candidate sheet with exact source timecodes, proposed in/out, transcript excerpt, intended platform/aspect, estimated duration, rationale, context risk, and confidence.

Judge hook strength, clarity, self-containment, payoff, specificity, emotional or practical value, visual viability, and truthful context. Preserve diversity; do not return several versions of the same moment. Create lightweight candidate previews when timecodes alone are insufficient.

Present one compact approval gate covering the edit strategy and candidate set. If the operator explicitly delegates selection, proceed and record that delegation. Corrections to spelling, names, numbers, claims, or context remain valid at any later stage.

### 4. Build the edit

Create `.video-studio/edl.json` with immutable source IDs, ranges, output order, rationale, transforms, audio decisions, and target profiles. Keep all cut boundaries on safe speech or visual boundaries and use short audio fades to prevent clicks.

Use FFmpeg/ffprobe as the default engine for cuts, normalization, reframing, color, audio, subtitles, and exports. Use hardware encoding for previews when reliable; prefer quality-controlled software encoding or a verified hardware profile for finals.

Use Remotion only when animated captions, reusable branded motion, complex overlays, diagrams, or programmatic compositions materially improve the result. Read [motion-and-remotion.md](references/motion-and-remotion.md). Keep the Remotion project isolated and optional; never make a simple edit depend on Node or Chromium.

Read [subtitles-and-social.md](references/subtitles-and-social.md). Generate editable `.srt` and `.vtt` before burn-in. Verify names, numbers, technical terms, timing, line breaks, safe zones, and legibility. Use `scripts/build_subtitles.py` when transcript and EDL match its documented schema.

Use `scripts/render_edl.py` for deterministic straight-cut assemblies. For effects beyond its supported schema, produce an explicit reproducible render script or composition rather than opaque manual steps.

### 5. Preview, audit, and iterate

Render fast review files to `previews/revisions/`; promote only the current approved preview to `previews/current/`. Show playable files directly when the harness supports it.

Read [quality-and-safety.md](references/quality-and-safety.md). Audit the rendered output, not only sources: cut continuity, audio clicks, sync, caption accuracy, crop tracking, skin tones, exposure, noise, motion, safe zones, frame cadence, first/last frames, duration, codec, and file integrity. Fix critical failures before presenting.

Record feedback as a diff against the EDL, subtitle source, grade, crop track, or motion composition. Do not create uncontrolled copies. Preserve approved prior revisions internally until final sign-off.

### 6. Deliver

Export from original sources. Deliver only approved variants to `outputs/`: clean master, platform files, optional burned-caption versions, separate `.srt`/`.vtt`, thumbnail/contact sheet when requested, and a concise manifest with source fingerprints, EDL version, settings, checks, limitations, and rights notes.

Keep working artifacts outside `outputs/`. Never delete originals or overwrite a prior approved master. A final filename must describe content, aspect, language, caption state, and version without leaking private information.

## Capability routing

- **FFmpeg/ffprobe:** mandatory deterministic media core.
- **faster-whisper:** default local word-level transcription; optional and installed only when transcription is needed.
- **Remotion:** optional branded motion/caption engine, never the default cutter.
- **PySceneDetect/OpenCV/MediaPipe:** optional scene, quality, face, or crop assistance; their output is evidence, not final editorial authority.
- **Cloud transcription or video services:** optional adapters requiring approval for upload, credentials, retention, and cost.

## Completion bar

Do not claim completion without a playable verified output, synchronized audio/video, reviewed captions, documented source-to-output lineage, clean deliverables, and a reproducible project state. If source defects remain, describe them precisely instead of hiding them with aggressive processing.
