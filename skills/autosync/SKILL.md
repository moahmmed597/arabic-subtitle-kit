---
name: autosync
description: Sync subtitles or an audio track between video files with AutoSync (EVA0111/AutoSync). Use whenever the user asks to sync / سينك / مزامنة a subtitle or dub audio - fix subtitle timing, move subtitles from one release to another, or fit audio from one video edition onto another (different speed, openings, cut or censored scenes).
---

## ترتيب العمل عند إضافة ترجمة عربية (قاعدة المستخدم)
الناتج دائماً **ترجمة عربية**؛ الإنجليزية (أو لغة العمل) تُستعمل مرجعاً للتوقيت أو مصدراً للترجمة فقط.
1. **ابحث عن ترجمة عربية جاهزة أولاً** (SubSource وSubDL وغيرها).
2. **وُجدت:** افحص توقيتها مرة واحدة. سليم = انتهى. خربان = أصلحه بأول أداة مناسبة وتوقف عند أول نجاح:
   - **alass** (مرجع = الإنجليزية المدمجة).
   - بلا ترجمة مدمجة: **ffsubsync** على الصوت.
   - نسخة مختلفة / مشاهد محذوفة / دبلجة: **AutoSync**.
3. **لم توجد** (أو لم ينجح سينكها): **ابدأ الترجمة مباشرة بمهارة ams-localization** دون سؤال، وقل للمستخدم في سطر إنك بدأت. المصدر: الإنجليزية المدمجة (SDH أفضل؛ PGS عبر pgs_to_srt.py).
4. **الوقت مهم:** المترجَم من الإنجليزية المدمجة يحمل توقيتها، فلا تعمل له سينك. الفحص الثاني بأداة أخرى فقط عند الشك (انحراف ظاهر، `Review required: True`، ملف DRAFT). في المواسم: فحص سريع لكل حلقة، وأداة السينك للمنحرفة فقط.

# AutoSync (portable v1.4.2, command line)

Installed at `C:\SubTools\AutoSync\AutoSync-v1.4.2-Windows-Portable` (Python, NumPy, SciPy, FFmpeg bundled).
GUI: `AutoSync.exe` in that folder (open it only if the user wants to review/edit by hand).

```powershell
$AS = "C:\SubTools\AutoSync\AutoSync-v1.4.2-Windows-Portable\resources"
$env:PYTHONIOENCODING = "utf-8"
```

## Rules
- Originals are never modified. `--out` must be a folder that does **not** exist yet.
- List tracks first (`ffprobe`); never assume track 1. `--*-track` / `--*-stream` numbers are 0-based within that type (first audio = 0, first subtitle = 0).
- After running, read the printed summary and `report.txt` / `subtitle_report.json`. If `Review required: True` or cuts are flagged uncertain, tell the user; don't use `--allow-uncertain-cuts` without permission.
- Muxing the result into an MKV or deleting files: only when asked.

## Subtitle sync  (`engine\subtitle_sync.py`)
`& "$AS\python\python.exe" "$AS\engine\subtitle_sync.py" --mode <mode> --subtitle <sub or video> --out <new folder> ...`

| Case | mode and extra options |
|---|---|
| A well-timed subtitle for the same video exists (e.g. embedded English; same language works best) | `reference --reference-subtitle <file or video> [--reference-track N]`; add `--semantic` only for different languages |
| Subtitle made for another release; both videos available | `encodes --source-video <video the sub fits> --target-media <video to fit>` |
| Only audio of the same release timing | `sushi --source-video <fits> --target-media <target>` (`--source-audio-track`, `--audio-track`) |
| Reuse an earlier video analysis | `map --timing-map <plan.json>` |
| Only the target audio + subtitle in the spoken language | `audio --target-media <video> --language en` (needs faster-whisper, not installed) |

Output: `synced.srt` / `.ass` (styling preserved). `.mkv` can be given as `--subtitle` with `--subtitle-track`.
Arabic subtitle against English reference: prefer `encodes`/`sushi` when a second video exists; text `reference` mode relies on matching text.

## Audio / dub sync  (`engine\autosync.py`)
```powershell
& "$AS\python\python.exe" "$AS\engine\autosync.py" --source <video with wanted audio> --audio <same> --target <video to keep> --reference <same> --audio-stream N --reference-stream M --out <new folder>
```
- `--analyze-only` first on anything doubtful.
- Default output: full-length FLAC for the target video (mux at 0 ms delay).
- Different openings: `--keep-target-op-ed` or `--main-only`. Cut/censored dub: `--censored-dub restore|cut|recreate`.
- Large jobs take minutes: run in the background.

Full docs: https://github.com/EVA0111/AutoSync (docs/ wiki).

## Tool paths and cross-language check
- alass: `& "C:\SubTools\alass\alass-windows64\bin\alass-cli.exe" <reference.srt> <arabic.srt> <out.srt>`
- ffsubsync: `ffs <video> -i <arabic.srt> -o <out.srt>`
- AutoSync Arabic-vs-English text matching (second check only): run `subtitle_sync.py --mode reference --semantic` with the **system** `python` (sentence-transformers installed there, not in the bundled one). It only fixes timing; it never translates. A `DRAFT-review-required.srt` keeps the old timing on unmapped lines: don't mux it as is.
- Tested 2026-12-02 (a film's Arabic subtitle delayed 7.5 s, English reference): alass 100% of lines within 0.3 s; AutoSync semantic 98.6%, the rest unmapped.
