"""Measure cuts, frames and vocal delivery for one downloaded video.

usage: python -I scripts/measure_video.py <video.mp4> <out_dir> <transcript.txt>
Writes into out_dir: cuts.json, audio.json, hook/ (frames + sheet), sheets/ (contact sheets every 10 s).
Everything here is measurement. Interpretation happens in the analysis notes.
"""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np

import os, shutil, glob


def find_ffmpeg():
    """ffmpeg/ffprobe: env FFMPEG_DIR, then PATH, then the WinGet install folder."""
    exe = ".exe" if os.name == "nt" else ""
    cands = []
    if os.environ.get("FFMPEG_DIR"):
        cands.append(Path(os.environ["FFMPEG_DIR"]))
    on_path = shutil.which("ffmpeg")
    if on_path:
        cands.append(Path(on_path).parent)
    local = os.environ.get("LOCALAPPDATA", "")
    cands += [Path(p) for p in glob.glob(os.path.join(local, "Microsoft", "WinGet", "Packages", "Gyan.FFmpeg*", "*", "bin"))]
    for d in cands:
        if (d / f"ffmpeg{exe}").exists() and (d / f"ffprobe{exe}").exists():
            return str(d / f"ffmpeg{exe}"), str(d / f"ffprobe{exe}")
    sys.exit("ffmpeg not found. Install it, or set FFMPEG_DIR to its bin folder.")


FFMPEG, FFPROBE = find_ffmpeg()
video, out, transcript = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
out.mkdir(parents=True, exist_ok=True)


def run(args):
    return subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace")


duration = float(run([FFPROBE, "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)]).stdout.strip())

# ---------- cuts ----------
res = run([FFMPEG, "-hide_banner", "-i", str(video), "-an", "-vf", "select='gt(scene,0.30)',showinfo", "-f", "null", "-"])
cuts = [round(float(m), 2) for m in re.findall(r"pts_time:([\d.]+)", res.stderr)]
edges = [0.0] + cuts + [duration]
shots = np.diff(edges)
per_min = [sum(1 for c in cuts if m * 60 <= c < (m + 1) * 60) for m in range(int(np.ceil(duration / 60)))]
cut_info = {
    "method": "ffmpeg scene-change score > 0.30 (hard cuts and big visual changes; slow dissolves and continuous animation moves are under-counted)",
    "duration_s": round(duration, 1), "n_cuts": len(cuts),
    "cuts_per_min_overall": round(len(cuts) / duration * 60, 1),
    "median_shot_s": round(float(np.median(shots)), 2), "mean_shot_s": round(float(np.mean(shots)), 2),
    "cuts_first_3s": [c for c in cuts if c < 3], "cuts_first_30s": [c for c in cuts if c < 30],
    "cuts_per_minute_bucket": per_min, "cut_times": cuts,
}
(out / "cuts.json").write_text(json.dumps(cut_info, indent=1, default=float), encoding="utf-8")

# ---------- frames ----------
hook = out / "hook"; hook.mkdir(exist_ok=True)
times = [round(t * 0.5, 1) for t in range(13)] + list(range(8, 31, 2))
for t in times:
    run([FFMPEG, "-y", "-v", "error", "-ss", str(t), "-i", str(video), "-frames:v", "1", "-vf", "scale=480:-2",
         str(hook / f"t{t:05.1f}s.jpg")])
run([FFMPEG, "-y", "-v", "error", "-ss", "0", "-t", "6.5", "-i", str(video), "-vf",
     "fps=2,scale=320:-2,drawtext=text='%{pts\\:hms}':x=4:y=4:fontsize=14:fontcolor=yellow:box=1:boxcolor=black,tile=4x4",
     "-frames:v", "1", str(hook / "sheet_0-6s_every0.5s.jpg")])
sheets = out / "sheets"; sheets.mkdir(exist_ok=True)
run([FFMPEG, "-y", "-v", "error", "-i", str(video), "-vf",
     "fps=1/10,scale=320:-2,drawtext=text='%{pts\\:hms}':x=4:y=4:fontsize=14:fontcolor=yellow:box=1:boxcolor=black,tile=4x4",
     str(sheets / "sheet%02d_every10s.jpg")])

# ---------- audio ----------
SR = 16000
pcm = subprocess.run([FFMPEG, "-v", "error", "-i", str(video), "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                     capture_output=True).stdout
x = np.frombuffer(pcm, dtype=np.int16).astype(np.float32) / 32768.0
HOP, WIN = int(0.02 * SR), int(0.04 * SR)
n = (len(x) - WIN) // HOP
idx = np.arange(WIN)[None, :] + HOP * np.arange(n)[:, None]
rms_db = np.empty(n, np.float32); f0 = np.full(n, np.nan, np.float32)
lo, hi = SR // 400, SR // 70
for s in range(0, n, 8000):
    fr = x[idx[s:s + 8000]]
    fr = fr - fr.mean(axis=1, keepdims=True)
    rms_db[s:s + 8000] = 20 * np.log10(np.sqrt((fr ** 2).mean(axis=1)) + 1e-9)
    w = fr * np.hanning(WIN)
    spec = np.fft.rfft(w, 2 * WIN)
    ac = np.fft.irfft(np.abs(spec) ** 2)[:, :WIN]
    ac = ac / (ac[:, :1] + 1e-12)
    lag = lo + np.argmax(ac[:, lo:hi], axis=1)
    strength = ac[np.arange(len(lag)), lag]
    voiced = strength > 0.45
    f0[s:s + 8000][voiced] = SR / lag[voiced]
t_frames = np.arange(n) * HOP / SR

active = rms_db > (np.percentile(rms_db, 95) - 25)       # frames carrying sound clearly above the floor
voiced = (~np.isnan(f0)) & active
semis = 12 * np.log2(f0[voiced] / np.nanmedian(f0[voiced]))

# pauses: runs of low-energy frames >= 0.25 s, measured relative to this video's speech level
speech_level = np.percentile(rms_db[voiced], 50) if voiced.any() else np.percentile(rms_db, 80)
quiet = rms_db < speech_level - 18
pauses, start = [], None
for i, q in enumerate(quiet):
    if q and start is None: start = i
    if (not q or i == n - 1) and start is not None:
        if (i - start) * HOP / SR >= 0.25: pauses.append((round(t_frames[start], 2), round((i - start) * HOP / SR, 2)))
        start = None
floor_in_pauses = float(np.median(rms_db[quiet])) if quiet.any() else None


def seg_stats(a, b):
    m = (t_frames >= a) & (t_frames < b)
    v = m & voiced
    st = {"from_s": a, "to_s": round(min(b, duration), 1)}
    if v.sum() > 20:
        sm = 12 * np.log2(f0[v] / np.nanmedian(f0[voiced]))
        st.update(median_f0_hz=round(float(np.nanmedian(f0[v])), 1), pitch_spread_semitones_sd=round(float(np.std(sm)), 2),
                  loudness_median_db=round(float(np.median(rms_db[m & active])), 1),
                  loudness_p90_minus_p10_db=round(float(np.percentile(rms_db[m & active], 90) - np.percentile(rms_db[m & active], 10)), 1))
    st["pauses_ge_0.25s"] = sum(1 for p in pauses if a <= p[0] < b)
    st["pauses_ge_0.7s"] = sum(1 for p in pauses if a <= p[0] < b and p[1] >= 0.7)
    return st


# words per minute per 30 s window, from caption timestamps
wpm = []
lines = [(int(m.group(1)) * 60 + int(m.group(2)), len(m.group(3).split()))
         for m in re.finditer(r"^\[(\d+):(\d+)\] (.*)$", transcript.read_text(encoding="utf-8"), re.M)]
for a in range(0, int(duration), 30):
    wpm.append(round(sum(w for t, w in lines if a <= t < a + 30) * 2))

first_sound = float(t_frames[np.argmax(active)]) if active.any() else None
first_voice = float(t_frames[np.argmax(voiced)]) if voiced.any() else None
audio = {
    "method": "16 kHz mono; 40 ms frames, 20 ms hop; F0 by autocorrelation (70-400 Hz, strength>0.45). Background music can contaminate F0 and loudness, so treat numbers as indicative, not exact.",
    "first_audible_s": round(first_sound, 2) if first_sound is not None else None,
    "first_pitched_voice_s": round(first_voice, 2) if first_voice is not None else None,
    "voice_median_f0_hz": round(float(np.nanmedian(f0[voiced])), 1),
    "pitch_spread_semitones_sd_overall": round(float(np.std(semis)), 2),
    "pitch_range_semitones_p5_p95": [round(float(np.percentile(semis, 5)), 1), round(float(np.percentile(semis, 95)), 1)],
    "loudness_range_db_p10_p90_when_active": round(float(np.percentile(rms_db[active], 90) - np.percentile(rms_db[active], 10)), 1),
    "pause_count_ge_0.25s": len(pauses), "pause_count_ge_0.7s": sum(1 for p in pauses if p[1] >= 0.7),
    "pauses_per_min": round(len(pauses) / duration * 60, 1),
    "longest_pauses": sorted(pauses, key=lambda p: -p[1])[:8],
    "median_level_in_pauses_db_relative_to_speech": round(floor_in_pauses - speech_level, 1) if floor_in_pauses is not None else None,
    "music_bed_hint": "pauses stay well above silence: something (music/ambience) plays under the voice" if floor_in_pauses is not None and floor_in_pauses - speech_level > -30 else "pauses drop close to silence: little or no bed under the voice",
    "hook_first_10s": seg_stats(0, 10),
    "segments_60s": [seg_stats(a, a + 60) for a in range(0, int(duration), 60)],
    "words_per_min_per_30s_window": wpm,
}
(out / "audio.json").write_text(json.dumps(audio, indent=1, default=float), encoding="utf-8")
print(video.parent.name, "| dur", round(duration), "s | cuts", len(cuts), f"({cut_info['cuts_per_min_overall']}/min, median shot {cut_info['median_shot_s']}s)",
      "| f0", audio["voice_median_f0_hz"], "Hz, spread", audio["pitch_spread_semitones_sd_overall"], "st | pauses/min", audio["pauses_per_min"],
      "| bed rel", audio["median_level_in_pauses_db_relative_to_speech"], "dB | first voice", audio["first_pitched_voice_s"], "s")
