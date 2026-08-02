# Project workflow

Use this stable layout:

```text
<project>/
  _inputs/{raw,brand,music,fonts,brief}/
  .video-studio/{state.json,media-inventory.json,decisions.md,edl.json}
  analysis/{frames,contact-sheets,scene-maps,candidates}/
  working/{proxies,transcripts,subtitles,audio,color,crops,motion,renders}/
  previews/{current,revisions}/
  outputs/
  docs/
```

Treat `_inputs/raw/` as immutable. Files can arrive mixed together; classify by content and metadata. Never rename or move originals. Use stable source IDs in the inventory and EDL.

Keep revisions internal as `r001`, `r002`, and so on. `previews/current/` contains only the promoted review file and its manifest. `outputs/` contains only approved finals and sidecars.

Pause points:

1. Pause after initialization only when no footage or materially useful operator-owned assets exist.
2. Pause once for editorial strategy and candidate approval unless judgment is delegated.
3. Pause for preview feedback.
4. Pause before paid/cloud processing, destructive action, rights ambiguity, or publishing.

Missing taste words, perfect transcripts, optional brand assets, or non-critical metadata are not blockers. Infer, label, and proceed.
