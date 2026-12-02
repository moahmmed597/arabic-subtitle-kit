"""Extract the English subtitle track(s) from a video and make an SRT the AMS skill can use.

Usage:
  python pgs_to_srt.py <video> [--out-dir DIR] [--track N] [--list]

- Lists English subtitle tracks (ffprobe). Picks SDH first (speaker names help gender), then a full
  English track; skips commentary/forced.
- Text tracks (subrip/ass) are extracted with mkvextract as-is.
- Image tracks (PGS / VobSub) are OCR'd with Subtitle Edit's seconv + Tesseract, then the OCR fix pass
  runs (no line merging), plus a few fixes for common Tesseract misreads (/m -> I'm, ♪ junk).
Prints JSON: {"tracks": [...], "outputs": [{"track", "kind", "srt"}]}.
"""
import argparse, json, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SECONV = os.path.join(HERE, "SeConv", "seconv.exe")
DICTS = os.path.join(HERE, "SeConv", "Dictionaries")
TESS_DIR = r"C:\Program Files\Tesseract-OCR"
IMAGE_CODECS = {"hdmv_pgs_subtitle", "dvd_subtitle", "dvb_subtitle"}
TEXT_EXT = {"subrip": "srt", "ass": "ass", "ssa": "ssa", "webvtt": "vtt", "mov_text": "srt"}
FCE_RULES = "all,-FixShortLines,-FixShortLinesAll,-FixShortLinesPixelWidth,-FixMissingPeriodsAtEndOfLine"


def tracks(video):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "s", "-show_entries",
                          "stream=index,codec_name:stream_tags=language,title:stream_disposition=forced",
                          "-of", "json", video], capture_output=True, text=True, encoding="utf-8").stdout
    res = []
    for s in json.loads(out or "{}").get("streams", []):
        tags = s.get("tags", {})
        title = tags.get("title", "") or ""
        res.append({"track": s["index"], "codec": s.get("codec_name"), "lang": tags.get("language", ""),
                    "title": title, "forced": bool(s.get("disposition", {}).get("forced")),
                    "sdh": bool(re.search(r"sdh|hearing|\bcc\b", title, re.I))})
    return res


def pick(ts):
    en = [t for t in ts if t["lang"] in ("eng", "en") and not t["forced"]
          and not re.search(r"comment|forced|sign", t["title"], re.I)]
    sdh = [t for t in en if t["sdh"]]
    full = [t for t in en if not t["sdh"]]
    picked = []
    if sdh: picked.append(("sdh", sdh[0]))
    if full: picked.append(("full", full[0]))
    return picked


def clean_ocr(path):
    txt = open(path, encoding="utf-8-sig").read()
    fixes = [
        (r"(?m)(^|[\s\-\[(\"])[/|\[]m\b", r"\1I'm"),          # /m, |m, [m -> I'm
        (r"(?m)(^|[\s\-\"])[/|]\s(?=[a-z])", r"\1I "),        # "/ wasn't" -> "I wasn't"
        (r"(?m)(^|[\s\-\"])[/|](?=('ll|'ve|'d)\b)", r"\1I"),
        (r"\[[/|I]\s", "[♪ "),                                # [/ music playing] -> [♪ music playing]
        (r"(?m)^(-\s*)?[/)>}2J]{1,2}\s*(?=[A-Z][a-z])", r"\1♪ "),  # sung lines starting with junk
        (r"(?m)(^|\s)7hat\b", r"\1That"),
    ]
    for a, b in fixes:
        txt = re.sub(a, b, txt)
    open(path, "w", encoding="utf-8").write(txt)


def run(cmd, env=None):
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
    if p.returncode != 0:
        sys.exit(f"failed: {' '.join(cmd[:2])}\n{p.stdout[-800:]}{p.stderr[-800:]}")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--out-dir")
    ap.add_argument("--track", type=int, action="append")
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()
    ts = tracks(a.video)
    if a.list:
        print(json.dumps({"tracks": ts}, ensure_ascii=False, indent=1)); return
    out_dir = a.out_dir or os.path.dirname(os.path.abspath(a.video))
    os.makedirs(out_dir, exist_ok=True)
    stem = os.path.splitext(os.path.basename(a.video))[0]
    chosen = [("track", t) for t in ts if t["track"] in a.track] if a.track else pick(ts)
    env = dict(os.environ, PATH=TESS_DIR + os.pathsep + os.environ.get("PATH", ""))
    outputs = []
    for kind, t in chosen:
        label = "en.sdh" if t["sdh"] else "en"
        if t["codec"] in IMAGE_CODECS:
            sup = os.path.join(out_dir, f"{stem}.{label}.sup")
            run(["mkvextract", a.video, "tracks", f"{t['track']}:{sup}"])
            run([SECONV, os.path.basename(sup), "subrip", f"--input-folder:{out_dir}", f"--output-folder:{out_dir}",
                 "--ocr-engine:tesseract", "--ocr-language:eng", "--no-language-suffix", "--overwrite", "--quiet"], env)
            srt = os.path.join(out_dir, f"{stem}.{label}.srt")
            run([SECONV, os.path.basename(srt), "subrip", f"--input-folder:{out_dir}", f"--output-folder:{out_dir}",
                 f"--dictionary-folder:{DICTS}", f"--fix-common-errors-rules:{FCE_RULES}", "--fce-language:en",
                 "--no-language-suffix", "--overwrite", "--quiet"], env)
            clean_ocr(srt)
            os.remove(sup)
        else:
            ext = TEXT_EXT.get(t["codec"], "srt")
            srt = os.path.join(out_dir, f"{stem}.{label}.{ext}")
            run(["mkvextract", a.video, "tracks", f"{t['track']}:{srt}"])
        outputs.append({"track": t["track"], "kind": kind, "codec": t["codec"], "srt": srt})
    print(json.dumps({"tracks": ts, "outputs": outputs}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
