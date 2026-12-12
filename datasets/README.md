# Datasets

One folder per Reel. `scripts/analyse_video.py` creates records for reference Reels, and `scripts/learn.py record` creates them for your own posted Reels.

| Bucket | What goes in |
|---|---|
| `high_performing/` | Reference Reels that clearly beat their creator's usual views (pass `--creator-median-views` so the outlier claim can be checked) |
| `low_performing/` | Reels that flopped, useful for contrast: same niche, similar idea, far fewer views |
| `own_content/` | Your own posted Reels: the script plus real metrics |

## Record layout

```
datasets/<bucket>/<name>/
  metadata.json     source, url, creator, views/likes/comments/shares/saves you supplied, recorded_at
  transcript.txt    timestamped transcript (from captions, or the transcript you supplied)
  timeline.json     cuts, pacing, hook window, audio profile (video-eyes; video sources only)
  frames/           sampled frames + contact-sheet.jpg (video sources only)
  analysis.json     structured pattern analysis (hook, beats, triggers, driver, transferable patterns)
  analysis.md       the same analysis, readable
```

Own-content records hold `script.md` and `metrics.json` instead.

Metrics are only ever what you typed in or what a platform export showed. Nothing here is estimated.
