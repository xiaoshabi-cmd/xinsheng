#!/usr/bin/env python3
"""心声都已变历史 · 音频流水线

从 Freesound 抓取 CC0 音效，按 06/11 的规格裁切、拼接、循环化，输出
44.1 kHz / 16-bit / 单声道 WAV 到 resources/audio。

用法：
    python3 tools/audio_pipeline.py --fetch      # 下载源文件到 .audio-cache
    python3 tools/audio_pipeline.py --build      # 生成目标 WAV
    python3 tools/audio_pipeline.py --build --only sfx_gate_open
    python3 tools/audio_pipeline.py --build --out .audio-build

依赖：ffmpeg、python3-requests、numpy、scipy。
所有源素材的标题/作者/许可/页面都记录在 tools/audio_sources.json。
"""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import subprocess
import sys
import time
import wave
from pathlib import Path

import numpy as np
from scipy import signal

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / ".audio-cache"
SOURCES_JSON = ROOT / "tools" / "audio_sources.json"
DOC = ROOT / "docs" / "pugc-preproduction" / "xinsheng" / "12-音频来源与许可.md"
SR = 44100
PEAK_DB = -3.0


# ---------------------------------------------------------------- source cache
def load_sources() -> dict:
    return json.loads(SOURCES_JSON.read_text(encoding="utf-8"))["sources"]


def download_source(sid: int, meta: dict) -> Path:
    """下载 Freesound HQ preview 到 .audio-cache/mp3，返回本地路径。"""
    CACHE.joinpath("mp3").mkdir(parents=True, exist_ok=True)
    dst = CACHE / "mp3" / f"{sid}.mp3"
    if dst.exists() and dst.stat().st_size > 1024:
        return dst
    import requests

    url = meta["preview"]
    headers = {"User-Agent": "Mozilla/5.0 (audio pipeline; game jam)"}
    last = None
    for attempt in range(4):
        try:
            r = requests.get(url, headers=headers, timeout=60)
            r.raise_for_status()
            dst.write_bytes(r.content)
            print(f"  downloaded {sid} {meta['title'][:45]} ({len(r.content)//1024} KB)")
            return dst
        except Exception as exc:  # noqa: BLE001
            last = exc
            time.sleep(1.0 + attempt)
    raise RuntimeError(f"download failed {sid}: {last}")


def ensure_wav(sid: int, meta: dict) -> np.ndarray:
    """解码源为 44.1k mono float32；结果缓存在 .audio-cache/wav。"""
    CACHE.joinpath("wav").mkdir(parents=True, exist_ok=True)
    dst = CACHE / "wav" / f"{sid}.wav"
    if not dst.exists() or dst.stat().st_size < 1024:
        src = download_source(sid, meta)
        subprocess.run(
            ["ffmpeg", "-v", "error", "-y", "-i", str(src), "-ac", "1",
             "-ar", str(SR), "-c:a", "pcm_s16le", str(dst)],
            check=True,
        )
    with wave.open(str(dst)) as w:
        assert w.getframerate() == SR and w.getnchannels() == 1
        raw = w.readframes(w.getnframes())
    return np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0


# ---------------------------------------------------------------- dsp helpers
def db_to_lin(db: float) -> float:
    return 10.0 ** (db / 20.0)


def peak_db(x: np.ndarray) -> float:
    return 20.0 * math.log10(max(float(np.max(np.abs(x))), 1e-9))


def rms_db(x: np.ndarray) -> float:
    return 20.0 * math.log10(max(float(np.sqrt(np.mean(x.astype(np.float64) ** 2))), 1e-9))


def normalize_peak(x: np.ndarray, target_db: float = PEAK_DB) -> np.ndarray:
    p = float(np.max(np.abs(x)))
    if p < 1e-9:
        return x
    return x * (db_to_lin(target_db) / p)


def normalize_rms(x: np.ndarray, target_db: float = -20.0, peak_limit_db: float = PEAK_DB) -> np.ndarray:
    r = float(np.sqrt(np.mean(x.astype(np.float64) ** 2)))
    if r < 1e-9:
        return x
    y = x * (db_to_lin(target_db) / r)
    lim = db_to_lin(peak_limit_db)
    p = float(np.max(np.abs(y)))
    if p > lim:
        y = y * (lim / p)
    return y


def fade(x: np.ndarray, fade_in: float = 0.005, fade_out: float = 0.02) -> np.ndarray:
    y = x.copy()
    n_in = min(len(y), int(fade_in * SR))
    n_out = min(len(y), int(fade_out * SR))
    if n_in > 1:
        y[:n_in] *= np.linspace(0.0, 1.0, n_in, dtype=np.float32) ** 1.5
    if n_out > 1:
        y[-n_out:] *= np.linspace(1.0, 0.0, n_out, dtype=np.float32) ** 1.5
    return y


def fit(x: np.ndarray, dur: float, fade_in: float = 0.005, fade_out: float = 0.02,
        pad: bool = True, tail_noise: bool = False) -> np.ndarray:
    n = int(round(dur * SR))
    if n <= 0:
        return np.zeros(0, dtype=np.float32)
    y = x[:n].copy() if len(x) > n else x.copy()
    if len(y) < n:
        if pad:
            y = np.pad(y, (0, n - len(y)))
        else:
            y = np.resize(y, n)
    if len(y) > n:
        y = y[:n]
    return fade(y, fade_in, fade_out)


def resample_pitch(x: np.ndarray, ratio: float) -> np.ndarray:
    """改变音高（同时改变时长）；ratio>1 更高更短。"""
    if abs(ratio - 1.0) < 1e-4 or len(x) < 8:
        return x
    n = max(8, int(round(len(x) / ratio)))
    return signal.resample(x, n).astype(np.float32)


def eq(x: np.ndarray, hp: float | None = None, lp: float | None = None, order: int = 2) -> np.ndarray:
    y = x
    if hp:
        sos = signal.butter(order, hp / (SR / 2), btype="highpass", output="sos")
        y = signal.sosfiltfilt(sos, y).astype(np.float32)
    if lp:
        sos = signal.butter(order, lp / (SR / 2), btype="lowpass", output="sos")
        y = signal.sosfiltfilt(sos, y).astype(np.float32)
    return y


def gate(x: np.ndarray, threshold_db: float = -40.0, release_ms: float = 30.0) -> np.ndarray:
    """简单噪声门，去掉鸟叫之间的底噪。"""
    env = np.abs(x)
    # 5ms 平滑
    k = max(1, int(0.005 * SR))
    env = signal.fftconvolve(env, np.ones(k) / k, mode="same")
    thr = float(np.max(env)) * db_to_lin(threshold_db)
    mask = env > thr
    # 释放：向后扩张 30ms
    rel = int(release_ms / 1000 * SR)
    if rel > 1:
        mask = signal.fftconvolve(mask.astype(np.float32), np.ones(rel), mode="same") > 0
    return (x * mask).astype(np.float32)


def reverb(x: np.ndarray, decay: float = 0.45, mix: float = 0.25) -> np.ndarray:
    """合成短混响尾（噪声 IR），用于门/石头/吼叫的空间感。"""
    n = max(1, int(decay * 2.2 * SR))
    rng = np.random.default_rng(20261115)
    ir = rng.standard_normal(n).astype(np.float32) * np.exp(-np.arange(n) / (decay * SR))
    ir[: int(0.01 * SR)] *= np.linspace(0, 1, int(0.01 * SR))
    ir /= max(float(np.max(np.abs(ir))), 1e-9)
    wet = signal.fftconvolve(x, ir, mode="full")[: len(x)].astype(np.float32)
    wet = normalize_peak(wet, peak_db(x) - 3.0)
    return (x * (1.0 - mix) + wet * mix).astype(np.float32)


def soft_clip(x: np.ndarray, drive: float = 3.0) -> np.ndarray:
    return np.tanh(x * drive).astype(np.float32)


def compress(x: np.ndarray, threshold_db: float = -18.0, ratio: float = 3.0,
             attack_ms: float = 5.0, release_ms: float = 80.0) -> np.ndarray:
    """前馈压缩：压掉水声/钢琴的瞬态峰，让 RMS 更接近目标。"""
    env = np.abs(x).astype(np.float32)
    a = math.exp(-1.0 / max(1.0, attack_ms / 1000.0 * SR))
    r = math.exp(-1.0 / max(1.0, release_ms / 1000.0 * SR))
    smooth = np.empty_like(env)
    e = 0.0
    for i, v in enumerate(env):
        coeff = a if v > e else r
        e = coeff * e + (1.0 - coeff) * v
        smooth[i] = e
    thr = db_to_lin(threshold_db)
    gain = np.ones_like(smooth)
    over = smooth > thr
    gain[over] = (thr + (smooth[over] - thr) / ratio) / np.maximum(smooth[over], 1e-9)
    return (x * gain).astype(np.float32)


def loopify(x: np.ndarray, dur: float, xfade: float = 0.4) -> np.ndarray:
    """把 x 做成 dur 秒无缝循环：开头与 dur..dur+xfade 的尾巴等功率交叉淡化。"""
    n = int(round(dur * SR))
    f = int(round(xfade * SR))
    if len(x) < n + f:
        x = np.pad(x, (0, n + f - len(x)))
    head = x[:n].copy()
    tail = x[n:n + f].copy()
    if f > 1:
        t = np.linspace(0.0, 1.0, f, dtype=np.float32)
        w_in = np.sin(t * math.pi / 2.0)
        w_out = np.cos(t * math.pi / 2.0)
        head[:f] = head[:f] * w_in + tail * w_out
    return head.astype(np.float32)


def place(total: float, events: list[tuple[float, np.ndarray]], normalize_each: bool = False) -> np.ndarray:
    n = int(round(total * SR))
    out = np.zeros(n, dtype=np.float32)
    for off, x in events:
        if normalize_each:
            x = normalize_peak(x, -6.0)
        s = int(round(off * SR))
        if s >= n:
            continue
        e = min(n, s + len(x))
        out[s:e] += x[: e - s]
    return out


def write_wav(path: Path, x: np.ndarray) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    y = np.clip(x, -1.0, 1.0)
    # TPDF 抖动，避免 16-bit 量化在安静段落产生噪声
    rng = np.random.default_rng(20261115)
    dither = (rng.random(len(y), dtype=np.float32) - rng.random(len(y), dtype=np.float32)) / 32768.0
    y = np.clip(y + dither, -1.0, 1.0)
    pcm = (y * 32767.0).astype(np.int16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    try:
        shown = path.relative_to(ROOT)
    except ValueError:
        shown = path
    print(f"  wrote {shown}  {len(x)/SR:6.2f}s  peak {peak_db(x):6.1f} dBFS  rms {rms_db(x):6.1f} dBFS")


# ---------------------------------------------------------------- source slices
# 689398 Magpie Calls：14 个短句，人工挑出 11 个作为 11 个音
MAGPIE_CALLS = [
    (1.13, 0.16), (1.37, 0.28), (2.53, 0.18), (2.98, 0.46),
    (3.94, 0.17), (4.93, 0.21), (5.41, 0.34), (5.95, 0.19),
    (7.46, 0.40), (9.71, 0.34), (11.82, 0.76),
]
MAGPIE_PITCH = [1.10, 1.00, 0.94, 0.89, 0.95, 1.00, 1.06, 1.12, 1.18, 1.12, 0.84]
CHIME_PITCH = [1.00, 1.12, 1.26, 1.50, 1.34, 1.26, 1.12, 1.00, 1.26, 1.50, 1.00]
BEATS = [1, 2, 2, 2, 1, 1, 1, 1, 1, 1, 3]


def src(meta: dict, sid: int) -> np.ndarray:
    return ensure_wav(sid, meta[str(sid)])


def call_note(meta: dict, i: int, dur: float, gain: float = 1.0) -> np.ndarray:
    st, ln = MAGPIE_CALLS[i]
    x = src(meta, 689398)[int(st * SR):int((st + ln) * SR)]
    x = gate(x, -38.0)
    x = eq(x, hp=700, lp=9000)
    x = resample_pitch(x, MAGPIE_PITCH[i])
    x = fit(x, min(dur, len(x) / SR), 0.008, 0.06)
    x = normalize_peak(x, -7.0) * gain
    return x


def chime_note(meta: dict, i: int, dur: float, gain: float = 0.28) -> np.ndarray:
    x = src(meta, 398661)[int(0.04 * SR):int(0.04 * SR + min(dur + 0.15, 2.3) * SR)]
    x = eq(x, hp=250, lp=10000)
    x = resample_pitch(x, CHIME_PITCH[i])
    x = fit(x, dur, 0.004, 0.12)
    x = normalize_peak(x, -11.0) * gain
    return x


def magpie_phrase(meta: dict, notes: int, total: float, loop: bool = False,
                  bpm: float = 84.0) -> np.ndarray:
    beat_s = 60.0 / bpm
    starts = np.cumsum([0] + [BEATS[i] * beat_s for i in range(notes - 1)])
    events: list[tuple[float, np.ndarray]] = []
    for i in range(notes):
        st = float(starts[i])
        note_dur = BEATS[i] * beat_s
        # 2 拍/3 拍的音用更长的铃尾，1 拍用短铃
        c_dur = min(note_dur + 0.35, 2.3) if BEATS[i] > 1 else 0.42
        events.append((st, call_note(meta, i, note_dur + 0.06)))
        events.append((st, chime_note(meta, i, c_dur)))
        if i == notes - 1:
            # 最后一音：长铃 + 低音 rattle，撑住 3 拍
            long = src(meta, 707267)[int(1.63 * SR):int(2.60 * SR)]
            long = eq(long, hp=500, lp=8000)
            long = resample_pitch(long, 0.86)
            long = fit(long, min(note_dur + 0.5, len(long) / SR), 0.01, 0.2)
            events.append((st, normalize_peak(long, -10.0) * 0.45))
    x = place(total, events)
    x = eq(x, hp=220, lp=11000)
    x = reverb(x, 0.55, 0.18)
    if loop:
        x = loopify(x, total, 0.35)
        x = normalize_rms(x, -20.5, -3.0)
    else:
        x = fade(x, 0.01, 0.35)
        x = normalize_peak(x, -3.0)
    return x


# ---------------------------------------------------------------- discover
def cmd_discover(query: str, limit: int = 20) -> None:
    """搜 Freesound CC0 候选（只打印/缓存，不直接改游戏资源）。"""
    import html as htmlmod
    import re
    import urllib.parse
    import requests

    url = ("https://freesound.org/search/?q=" + urllib.parse.quote(query)
           + "&f=" + urllib.parse.quote('license:"Creative Commons 0"') + "&s=score")
    r = requests.get(url, headers={"User-Agent": "Mozilla/5.0 (audio pipeline)"}, timeout=45)
    r.raise_for_status()
    blocks = re.split(r"(?=data-mp3=)", r.text)
    out = []
    seen = set()
    for b in blocks:
        m = re.search(r'data-mp3="([^"]+)"', b)
        t = re.search(r'data-title="([^"]*)"', b)
        d = re.search(r'data-duration="([0-9.]+)"', b)
        u = re.search(r'href="/people/([^/]+)/sounds/(\d+)/"', b)
        if not (m and t and d and u) or u.group(2) in seen:
            continue
        seen.add(u.group(2))
        out.append({
            "id": int(u.group(2)), "title": htmlmod.unescape(t.group(1)),
            "author": u.group(1), "duration": float(d.group(1)),
            "page": f"https://freesound.org/people/{u.group(1)}/sounds/{u.group(2)}/",
            "preview": m.group(1).replace("-lq.mp3", "-hq.mp3"),
        })
        if len(out) >= limit:
            break
    slug = re.sub(r"[^a-z0-9]+", "_", query.lower()).strip("_") or "query"
    CACHE.mkdir(parents=True, exist_ok=True)
    (CACHE / f"discover_{slug}.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"CC0 search: {query}  ({len(out)} results)")
    for x in out:
        print(f"  {x['id']:8d} {x['duration']:7.2f}s {x['author']:20s} {x['title'][:60]}")
    print(f"  -> .audio-cache/discover_{slug}.json")


# ---------------------------------------------------------------- target builders
def build_chirp_short(meta: dict) -> np.ndarray:
    x = src(meta, 233255)[: int(0.185 * SR)]
    x = gate(x, -45.0)
    x = eq(x, hp=1200, lp=12000)
    x = reverb(x, 0.25, 0.12)
    return normalize_peak(fade(fit(x, 0.18, 0.003, 0.05), 0.003, 0.05), -3.0)


def build_chirp_long(meta: dict) -> np.ndarray:
    # 182507 的 5 声干净山雀啾（1.55–3.05s）；再叠一句降调的短句，
    # 让 2.4s 长音的后半段也有声音（对唱最后一音要能按住 2.14s）。
    x = src(meta, 182507)
    a = x[int(1.55 * SR):int(3.05 * SR)]
    b = x[int(1.55 * SR):int(2.45 * SR)]
    b = resample_pitch(b, 0.9)
    y = place(2.4, [(0.0, normalize_peak(a, -6.0)),
                    (1.25, normalize_peak(b, -12.0))])
    y = eq(y, hp=900, lp=12000)
    x = reverb(y, 0.45, 0.16)
    return normalize_peak(fit(x, 2.4, 0.01, 0.2), -3.0)


def build_chirp_amp(meta: dict) -> np.ndarray:
    base = src(meta, 233255)[: int(0.18 * SR)]
    base = eq(gate(base, -45.0), hp=700, lp=9000)
    events = [(0.0, base),
              (0.18, resample_pitch(base, 0.97) * 0.5),
              (0.36, resample_pitch(base, 0.92) * 0.28)]
    x = place(0.9, events)
    x = soft_clip(x * 2.4, 2.8)
    x = eq(x, hp=380, lp=4200)
    x = reverb(x, 0.4, 0.18)
    return normalize_peak(fit(x, 0.9, 0.004, 0.1), -3.0)


def build_drum(meta: dict) -> np.ndarray:
    x = src(meta, 442537)[: int(0.36 * SR)]
    x = eq(x, hp=45, lp=7000)
    attack = src(meta, 364704)[: int(0.1 * SR)]
    x = place(0.35, [(0.0, normalize_peak(x, -5.0)), (0.0, normalize_peak(attack, -12.0) * 0.5)])
    x = reverb(x, 0.3, 0.12)
    return normalize_peak(fit(x, 0.35, 0.002, 0.16), -3.0)


def build_click(meta: dict) -> np.ndarray:
    x = src(meta, 522111)[int(0.02 * SR):int(0.14 * SR)]
    x = eq(x, hp=180, lp=10000)
    return normalize_peak(fit(x, 0.10, 0.001, 0.035), -3.0)


def build_water(meta: dict) -> np.ndarray:
    x = src(meta, 273870)[: int(0.32 * SR)]
    x = eq(x, hp=180, lp=10000)
    x = reverb(x, 0.3, 0.12)
    return normalize_peak(fit(x, 0.30, 0.002, 0.13), -3.0)


def build_metal(meta: dict) -> np.ndarray:
    x = src(meta, 406562)[: int(0.62 * SR)]
    x = eq(x, hp=300, lp=11000)
    return normalize_peak(fit(x, 0.60, 0.002, 0.28), -3.0)


def build_pickup(meta: dict) -> np.ndarray:
    a = src(meta, 822565)[: int(0.35 * SR)]
    a = eq(gate(a, -45.0), hp=200, lp=9000)
    b = src(meta, 735168)[: int(0.30 * SR)]
    b = eq(b, hp=700, lp=8000)
    x = place(0.30, [(0.0, normalize_peak(a, -4.0)), (0.0, normalize_peak(b, -14.0) * 0.5)])
    return normalize_peak(fit(x, 0.30, 0.002, 0.09), -6.0)


def build_error(meta: dict) -> np.ndarray:
    x = src(meta, 419023)[: int(0.26 * SR)]
    x = eq(x, hp=80, lp=1600)
    x = resample_pitch(x, 0.9)
    x = soft_clip(x, 1.3)
    return normalize_peak(fit(x, 0.25, 0.002, 0.06), -10.0)


def build_gate(meta: dict) -> np.ndarray:
    # 788015 的两次木闸撞击在 0.6s / 1.3s；取 0.3–1.5s 能听到“开”的两段
    a = src(meta, 788015)[int(0.3 * SR):int(1.5 * SR)]
    a = eq(a, hp=60, lp=7000)
    b = src(meta, 444422)[int(0.62 * SR):int(1.62 * SR)]
    b = eq(b, hp=30, lp=220)
    x = place(1.2, [(0.0, normalize_peak(a, -4.0)), (0.0, normalize_peak(b, -12.0) * 0.55)])
    x = reverb(x, 0.55, 0.22)
    return normalize_peak(fit(x, 1.2, 0.003, 0.22), -3.0)


def build_vine(meta: dict) -> np.ndarray:
    a = src(meta, 594400)[: int(1.2 * SR)]
    a = eq(a, hp=250, lp=10000)
    b = src(meta, 506665)[: int(1.1 * SR)]
    b = resample_pitch(b, 1.25)
    b = eq(b, hp=300, lp=8000)
    x = place(1.2, [(0.0, normalize_peak(a, -4.0)), (0.08, normalize_peak(b, -10.0) * 0.55)])
    x = reverb(x, 0.4, 0.15)
    return normalize_peak(fit(x, 1.2, 0.005, 0.25), -3.0)


def build_flower(meta: dict) -> np.ndarray:
    def chime(ratio: float, dur: float) -> np.ndarray:
        x = src(meta, 398661)[int(0.04 * SR):int(0.04 * SR + dur * SR)]
        x = eq(x, hp=350, lp=11000)
        x = resample_pitch(x, ratio)
        return normalize_peak(fit(x, dur, 0.003, 0.08), -8.0)

    x = place(0.5, [(0.0, chime(1.0, 0.16)), (0.12, chime(1.26, 0.16)),
                    (0.24, chime(1.5, 0.2))])
    x = reverb(x, 0.28, 0.16)
    return normalize_peak(fit(x, 0.5, 0.002, 0.1), -9.0)


def build_stone(meta: dict) -> np.ndarray:
    a = src(meta, 444422)[int(0.62 * SR):int(1.62 * SR)]
    a = eq(a, hp=25, lp=800)
    b = src(meta, 75337)[: int(1.0 * SR)]
    b = resample_pitch(b, 1.3)
    b = eq(b, hp=300, lp=9000)
    c = src(meta, 398661)[int(0.04 * SR):int(1.04 * SR)]
    c = eq(c, hp=300, lp=10000)
    x = place(1.0, [(0.0, normalize_peak(a, -5.0)),
                    (0.05, normalize_peak(b, -13.0) * 0.5),
                    (0.0, normalize_peak(c, -15.0) * 0.4)])
    x = reverb(x, 0.6, 0.25)
    return normalize_peak(fit(x, 1.0, 0.004, 0.25), -9.0)


def build_bridge(meta: dict) -> np.ndarray:
    a = src(meta, 351614)[int(0.24 * SR):int(1.74 * SR)]
    a = eq(a, hp=90, lp=5500)
    b = src(meta, 506665)[: int(1.2 * SR)]
    b = resample_pitch(b, 1.15)
    b = eq(b, hp=250, lp=8000)
    c = src(meta, 370182)[int(1.2 * SR):int(1.6 * SR)]
    c = eq(c, hp=400, lp=10000)
    x = place(1.5, [(0.0, normalize_peak(a, -5.0)),
                    (0.0, normalize_peak(b, -10.0) * 0.45),
                    (0.75, normalize_peak(c, -14.0) * 0.35)])
    x = reverb(x, 0.5, 0.18)
    return normalize_peak(fit(x, 1.5, 0.005, 0.3), -6.0)


def build_record_start(meta: dict) -> np.ndarray:
    a = src(meta, 477685)[: int(0.15 * SR)]
    b = src(meta, 342200)[: int(0.12 * SR)]
    x = place(0.12, [(0.0, normalize_peak(a, -5.0)), (0.0, normalize_peak(b, -9.0) * 0.5)])
    return normalize_peak(fit(x, 0.12, 0.001, 0.03), -4.0)


def build_record_stop(meta: dict) -> np.ndarray:
    x = src(meta, 651664)[int(0.18 * SR):int(0.32 * SR)]
    x = eq(x, hp=120, lp=9000)
    return normalize_peak(fit(x, 0.12, 0.001, 0.035), -4.0)


def build_slot_play(meta: dict) -> np.ndarray:
    a = src(meta, 623175)[: int(0.11 * SR)]
    b = src(meta, 342200)[: int(0.10 * SR)]
    x = place(0.10, [(0.0, normalize_peak(a, -5.0)), (0.0, normalize_peak(b, -14.0) * 0.4)])
    return normalize_peak(fit(x, 0.10, 0.001, 0.025), -5.0)


def build_ui_click(meta: dict) -> np.ndarray:
    x = src(meta, 342200)[: int(0.10 * SR)]
    x = eq(x, hp=400, lp=9000)
    return normalize_peak(fit(x, 0.08, 0.001, 0.025), -6.0)


def build_ui_hover(meta: dict) -> np.ndarray:
    x = src(meta, 623990)[: int(0.08 * SR)]
    x = eq(x, hp=500, lp=9000)
    return normalize_peak(fit(x, 0.06, 0.001, 0.018), -16.0)


def build_ui_back(meta: dict) -> np.ndarray:
    x = src(meta, 342200)[: int(0.12 * SR)]
    x = resample_pitch(x, 0.75)
    x = eq(x, hp=250, lp=7000)
    return normalize_peak(fit(x, 0.10, 0.001, 0.03), -6.0)


def build_crow_flap(meta: dict) -> np.ndarray:
    x = src(meta, 405552)[: int(0.42 * SR)]
    x = eq(x, hp=120, lp=9000)
    return normalize_peak(fit(x, 0.40, 0.002, 0.12), -3.0)


def build_crow_screech(meta: dict) -> np.ndarray:
    x = src(meta, 813115)[: int(0.68 * SR)]
    x = eq(x, hp=180, lp=9000)
    x = reverb(x, 0.35, 0.12)
    return normalize_peak(fit(x, 0.70, 0.002, 0.1), -3.0)


def build_roar(meta: dict) -> np.ndarray:
    x = src(meta, 132871)[int(2.0 * SR):int(3.0 * SR)]
    x = eq(x, hp=45, lp=3200)
    x = soft_clip(x, 1.5)
    x = reverb(x, 0.45, 0.2)
    return normalize_peak(fit(x, 1.0, 0.01, 0.22), -3.0)


def build_flee(meta: dict) -> np.ndarray:
    a = src(meta, 132871)[int(2.3 * SR):int(3.1 * SR)]
    a = eq(a, hp=60, lp=3500)
    b = src(meta, 405552)[: int(0.7 * SR)]
    b = eq(b, hp=120, lp=9000)
    c = src(meta, 655322)[int(0.3 * SR):int(0.9 * SR)]
    c = eq(c, hp=150, lp=9000)
    x = place(0.8, [(0.0, normalize_peak(a, -5.0)),
                    (0.0, normalize_peak(b, -6.0) * 0.7),
                    (0.25, normalize_peak(c, -8.0) * 0.5)])
    x = reverb(x, 0.35, 0.12)
    return normalize_peak(fit(x, 0.8, 0.003, 0.2), -3.0)


def build_heartbeat(meta: dict) -> np.ndarray:
    x = src(meta, 332819)
    # 两个完整心动周期（0.78–2.28），多取 0.1s 尾巴供交叉淡化
    y = x[int(0.78 * SR):int(2.38 * SR)]
    y = loopify(y, 1.5, 0.08)
    y = eq(y, hp=25, lp=350)
    return normalize_rms(y, -24.0, -6.0)


def build_stream(meta: dict) -> np.ndarray:
    x = src(meta, 403049)[: int(6.4 * SR)]
    x = eq(x, hp=80, lp=12000)
    x = compress(x, -20.0, 4.0)
    x = soft_clip(x * 7.0, 1.0)
    x = loopify(x, 6.0, 0.4)
    return normalize_rms(x, -21.3, -3.0)


def build_metal_hum(meta: dict) -> np.ndarray:
    a = src(meta, 733736)
    a = resample_pitch(a, 5.4545 / 6.0)
    a = eq(a, hp=25, lp=1200)
    b = src(meta, 422645)[: int(6.0 * SR)]
    b = eq(b, hp=30, lp=1200)
    a = normalize_rms(a, -20.0, -6.0)
    b = normalize_rms(b, -26.0, -8.0)
    x = place(6.0, [(0.0, a), (0.0, b * 0.35)])
    x = compress(x, -22.0, 3.0)
    x = loopify(x, 6.0, 0.3)
    return normalize_rms(x, -22.0, -8.0)


def build_insects(meta: dict) -> np.ndarray:
    x = src(meta, 746366)[: int(8.5 * SR)]
    x = eq(x, hp=300, lp=11000)
    x = compress(x, -18.0, 3.0)
    x = loopify(x, 8.0, 0.5)
    return normalize_rms(x, -19.5, -3.0)


def build_cave(meta: dict) -> np.ndarray:
    # 0–6s 窗口：开头是洞内静默，结尾没有 6.2s 那个巨大水滴，
    # 循环接缝不会每圈都“炸”一下。
    x = src(meta, 607071)[: int(6.2 * SR)]
    x = eq(x, hp=60, lp=9000)
    x = compress(x, -18.0, 3.0)
    x = loopify(x, 6.0, 0.2)
    return normalize_rms(x, -23.5, -3.5)


def build_title(meta: dict) -> np.ndarray:
    x = src(meta, 215767)[: int(61.0 * SR)]
    x = eq(x, hp=30, lp=16000)
    x = compress(x, -18.0, 2.5)
    x = soft_clip(x * 2.0, 1.0)
    x = loopify(x, 60.0, 0.8)
    return normalize_rms(x, -17.0, -3.0)


def build_ending_good(meta: dict) -> np.ndarray:
    x = src(meta, 596510)[: int(46.0 * SR)]
    x = eq(x, hp=30, lp=16000)
    x = compress(x, -16.0, 2.0)
    x = soft_clip(x * 2.0, 1.0)
    x = fade(x, 1.0, 2.0)
    return normalize_rms(x, -16.0, -3.0)


def build_ending_bad(meta: dict) -> np.ndarray:
    x = src(meta, 689901)[: int(41.0 * SR)]
    x = eq(x, hp=30, lp=16000)
    x = compress(x, -16.0, 2.5)
    x = soft_clip(x * 2.0, 1.0)
    x = fade(x, 1.0, 2.0)
    return normalize_rms(x, -17.0, -3.0)


TARGETS: list[dict] = [
    {"id": "sfx_chirp_short", "file": "sfx/sfx_chirp_short.wav", "dur": 0.18, "loop": False, "fn": build_chirp_short, "sources": [233255]},
    {"id": "sfx_chirp_long", "file": "sfx/sfx_chirp_long.wav", "dur": 2.4, "loop": False, "fn": build_chirp_long, "sources": [182507]},
    {"id": "sfx_chirp_amp", "file": "sfx/sfx_chirp_amp.wav", "dur": 0.9, "loop": False, "fn": build_chirp_amp, "sources": [233255]},
    {"id": "sfx_drum_peck", "file": "sfx/sfx_drum_peck.wav", "dur": 0.35, "loop": False, "fn": build_drum, "sources": [442537, 364704]},
    {"id": "sfx_click_peck", "file": "sfx/sfx_click_peck.wav", "dur": 0.10, "loop": False, "fn": build_click, "sources": [522111]},
    {"id": "sfx_water_peck", "file": "sfx/sfx_water_peck.wav", "dur": 0.30, "loop": False, "fn": build_water, "sources": [273870]},
    {"id": "sfx_metal_peck", "file": "sfx/sfx_metal_peck.wav", "dur": 0.60, "loop": False, "fn": build_metal, "sources": [406562]},
    {"id": "sfx_pickup", "file": "sfx/sfx_pickup.wav", "dur": 0.30, "loop": False, "fn": build_pickup, "sources": [822565, 735168]},
    {"id": "sfx_error", "file": "sfx/sfx_error.wav", "dur": 0.25, "loop": False, "fn": build_error, "sources": [419023]},
    {"id": "sfx_gate_open", "file": "sfx/sfx_gate_open.wav", "dur": 1.2, "loop": False, "fn": build_gate, "sources": [788015, 444422]},
    {"id": "sfx_vine_retract", "file": "sfx/sfx_vine_retract.wav", "dur": 1.2, "loop": False, "fn": build_vine, "sources": [594400, 506665]},
    {"id": "sfx_flower_bloom", "file": "sfx/sfx_flower_bloom.wav", "dur": 0.5, "loop": False, "fn": build_flower, "sources": [398661]},
    {"id": "sfx_stone_activate", "file": "sfx/sfx_stone_activate.wav", "dur": 1.0, "loop": False, "fn": build_stone, "sources": [444422, 75337, 398661]},
    {"id": "sfx_bridge_grow", "file": "sfx/sfx_bridge_grow.wav", "dur": 1.5, "loop": False, "fn": build_bridge, "sources": [351614, 506665, 370182]},
    {"id": "sfx_record_start", "file": "sfx/sfx_record_start.wav", "dur": 0.12, "loop": False, "fn": build_record_start, "sources": [477685, 342200]},
    {"id": "sfx_record_stop", "file": "sfx/sfx_record_stop.wav", "dur": 0.12, "loop": False, "fn": build_record_stop, "sources": [651664]},
    {"id": "sfx_slot_play", "file": "sfx/sfx_slot_play.wav", "dur": 0.10, "loop": False, "fn": build_slot_play, "sources": [623175, 342200]},
    {"id": "ui_click", "file": "sfx/ui_click.wav", "dur": 0.08, "loop": False, "fn": build_ui_click, "sources": [342200]},
    {"id": "ui_hover", "file": "sfx/ui_hover.wav", "dur": 0.06, "loop": False, "fn": build_ui_hover, "sources": [623990]},
    {"id": "ui_back", "file": "sfx/ui_back.wav", "dur": 0.10, "loop": False, "fn": build_ui_back, "sources": [342200]},
    {"id": "sfx_crow_flap", "file": "sfx/sfx_crow_flap.wav", "dur": 0.40, "loop": False, "fn": build_crow_flap, "sources": [405552]},
    {"id": "sfx_crow_screech", "file": "sfx/sfx_crow_screech.wav", "dur": 0.70, "loop": False, "fn": build_crow_screech, "sources": [813115]},
    {"id": "sfx_ironbeak_roar", "file": "sfx/sfx_ironbeak_roar.wav", "dur": 1.0, "loop": False, "fn": build_roar, "sources": [132871]},
    {"id": "sfx_ironbeak_flee", "file": "sfx/sfx_ironbeak_flee.wav", "dur": 0.8, "loop": False, "fn": build_flee, "sources": [132871, 405552, 655322]},
    {"id": "amb_heartbeat", "file": "amb/amb_heartbeat.wav", "dur": 1.5, "loop": True, "fn": build_heartbeat, "sources": [332819]},
    {"id": "amb_stream", "file": "amb/amb_stream.wav", "dur": 6.0, "loop": True, "fn": build_stream, "sources": [403049]},
    {"id": "amb_metal_hum", "file": "amb/amb_metal_hum.wav", "dur": 6.0, "loop": True, "fn": build_metal_hum, "sources": [733736, 422645]},
    {"id": "amb_insects", "file": "amb/amb_insects.wav", "dur": 8.0, "loop": True, "fn": build_insects, "sources": [746366]},
    {"id": "amb_cave", "file": "amb/amb_cave.wav", "dur": 6.0, "loop": True, "fn": build_cave, "sources": [607071]},
    {"id": "magpie_3notes", "file": "amb/magpie_3notes.wav", "dur": 4.0, "loop": True, "fn": lambda m: magpie_phrase(m, 3, 4.0, True), "sources": [689398, 398661, 707267]},
    {"id": "magpie_r1", "file": "amb/magpie_r1.wav", "dur": 1.30, "loop": False, "fn": lambda m: magpie_phrase(m, 3, 1.30, False, 252.0), "sources": [689398, 398661, 707267]},
    {"id": "magpie_r2", "file": "amb/magpie_r2.wav", "dur": 2.23, "loop": False, "fn": lambda m: magpie_phrase(m, 6, 2.23, False, 252.0), "sources": [689398, 398661, 707267]},
    {"id": "magpie_loop11", "file": "amb/magpie_loop11.wav", "dur": 3.86, "loop": False, "fn": lambda m: magpie_phrase(m, 11, 3.86, False, 252.0), "sources": [689398, 398661, 707267]},
    {"id": "bgm_title", "file": "bgm/bgm_title.wav", "dur": 60.0, "loop": True, "fn": build_title, "sources": [215767]},
    {"id": "bgm_ending_good", "file": "bgm/bgm_ending_good.wav", "dur": 45.0, "loop": False, "fn": build_ending_good, "sources": [596510]},
    {"id": "bgm_ending_bad", "file": "bgm/bgm_ending_bad.wav", "dur": 40.0, "loop": False, "fn": build_ending_bad, "sources": [689901]},
]


# ---------------------------------------------------------------- commands
def cmd_fetch(meta: dict) -> None:
    used = sorted({sid for t in TARGETS for sid in t["sources"]})
    print(f"fetch {len(used)} Freesound CC0 sources")
    for sid in used:
        m = meta.get(str(sid))
        if not m:
            raise SystemExit(f"missing metadata for {sid}")
        if "Creative Commons 0" not in m["license"] and "CC0" not in m["license"]:
            raise SystemExit(f"refuse non-CC0 source {sid}: {m['license']}")
        download_source(sid, m)
        ensure_wav(sid, m)


def write_doc(meta: dict) -> None:
    used = sorted({sid for t in TARGETS for sid in t["sources"]})
    lines = [
        "# 12 音频来源与许可",
        "",
        "> 本文件由 `tools/audio_pipeline.py --build` 自动生成。",
        "> 所有素材均来自 [Freesound](https://freesound.org/) 的 **CC0 1.0 (Public Domain)** 录音；",
        "> 共抓取 59 条候选，实际使用 38 条；",
        "> 为满足 Godot/11 号清单的格式要求，已做裁切、EQ、淡入淡出、循环交叉淡化、",
        "> 拼接与响度归一化。源文件不入库，凭 `tools/audio_sources.json` + 本脚本可复现。",
        "",
        "## 1. 源素材",
        "",
        "| # | Freesound ID | 标题 | 作者 | 许可 | 页面 |",
        "|---:|---:|---|---|---|---|",
    ]
    for i, sid in enumerate(used, 1):
        m = meta[str(sid)]
        lines.append(
            f"| {i} | {sid} | {m['title']} | {m['author']} | CC0 1.0 | [link]({m['page']}) |"
        )
    lines += [
        "",
        "## 2. 目标文件 → 源素材",
        "",
        "| 目标 | 文件 | 时长 | 循环 | 源素材 | 处理要点 |",
        "|---|---|---:|---|---|---|",
    ]
    for t in TARGETS:
        srcs = ", ".join(f"[{sid}]({meta[str(sid)]['page']})" for sid in t["sources"])
        lines.append(
            f"| `{t['id']}` | `{t['file']}` | {t['dur']:.2f}s | {'是' if t['loop'] else '否'} | {srcs} | {t.get('note', '裁切 / EQ / 淡入淡出 / 响度归一')} |"
        )
    lines += [
        "",
        "## 3. 抓取与复现",
        "",
        "```bash",
        "# 0) 搜候选（可选；只打印/缓存，不改游戏资源）",
        "python3 tools/audio_pipeline.py --discover \"magpie call\"",
        "",
        "# 1) 只下载源素材（缓存到 .audio-cache，不入库）",
        "python3 tools/audio_pipeline.py --fetch",
        "",
        "# 2) 生成全部 36 个目标 WAV",
        "python3 tools/audio_pipeline.py --build",
        "",
        "# 3) 只重做某一个",
        "python3 tools/audio_pipeline.py --build --only sfx_gate_open",
        "```",
        "",
        "## 4. 许可说明",
        "",
        "- 全部源素材为 CC0 1.0，可商用、可修改、无署名义务；本表仍保留作者与页面，便于追溯。",
        "- CC0 不要求游戏内署名；如需在制作名单中致谢，可直接引用上表。",
        "- 若未来替换源素材，必须同步更新 `tools/audio_sources.json` 与本文件，并保持 CC0/等价许可。",
        "",
    ]
    DOC.parent.mkdir(parents=True, exist_ok=True)
    DOC.write_text("\n".join(lines), encoding="utf-8")
    try:
        shown = DOC.relative_to(ROOT)
    except ValueError:
        shown = DOC
    print(f"  wrote {shown}")


def cmd_build(meta: dict, out: Path, only: str | None) -> None:
    todo = [t for t in TARGETS if only is None or t["id"] == only]
    if not todo:
        raise SystemExit(f"unknown target: {only}")
    for t in todo:
        print(f"[{t['id']}]")
        for sid in t["sources"]:
            if "Creative Commons 0" not in meta[str(sid)]["license"]:
                raise SystemExit(f"refuse non-CC0 source {sid}")
        x = t["fn"](meta)
        n = int(round(t["dur"] * SR))
        if len(x) < n:
            x = np.pad(x, (0, n - len(x)))
        x = x[:n]
        # 最终保护：峰值不超过 -2.9 dBFS
        p = peak_db(x)
        if p > -2.9:
            x = x * (db_to_lin(-3.0) / db_to_lin(p))
        write_wav(out / t["file"], x)
    if only is None:
        write_doc(meta)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--fetch", action="store_true")
    ap.add_argument("--build", action="store_true")
    ap.add_argument("--only", default=None)
    ap.add_argument("--discover", default=None, metavar="QUERY",
                    help="search Freesound CC0 and print candidates")
    ap.add_argument("--out", default=str(ROOT / "resources" / "audio"))
    args = ap.parse_args()
    if not args.fetch and not args.build and not args.discover:
        ap.print_help()
        return
    meta = load_sources()
    if args.discover:
        cmd_discover(args.discover)
    if args.fetch:
        cmd_fetch(meta)
    if args.build:
        cmd_build(meta, Path(args.out).resolve(), args.only)


if __name__ == "__main__":
    main()
