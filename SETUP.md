# دليل الإعداد (للمساعد الذكي)

أنت مساعد ذكي (Claude Code أو Antigravity) على **ويندوز**. نفّذ الخطوات بالترتيب، واطلب موافقة المستخدم قبل التنزيل والتثبيت. لا تطبع أي مفتاح، ولا تضع المفاتيح داخل أي مستودع. `C:\SubTools` مجلد مقترح؛ إن غيّرته فعدّل المسارات.

## 0. المتطلبات
```powershell
winget install Python.Python.3.11 Git.Git Gyan.FFmpeg MoritzBunkus.MKVToolNix UB-Mannheim.TesseractOCR
```
تأكد أن `mkvextract` على الـ PATH (مجلد MKVToolNix).

## 1. مهارة الترجمة ams-localization
- Claude Code: `git clone https://github.com/9jfcc/ams-localization "$env:USERPROFILE\.claude\skills\ams-localization"`
- Antigravity: انسخها إلى `%USERPROFILE%\.gemini\config\skills\ams-localization`
- طبّق التعديل المحلي: [patches/ams-local-preference.md](patches/ams-local-preference.md)

## 2. مفاتيح API (مجانية، يجلبها المستخدم بنفسه)
| الخدمة | من أين |
|---|---|
| SubDL | https://subdl.com/panel/api |
| SubSource | https://subsource.net ← لوحة الحساب ← تبويب API (الخطة المجانية تكفي) |
| TMDB | https://www.themoviedb.org/settings/api |

الأنمي (AniList) بلا مفتاح. احفظها في `%USERPROFILE%\.ams\api_keys.json` بصيغة [examples/api_keys.example.json](examples/api_keys.example.json). الأفضل أن يلصقها المستخدم في الملف بنفسه.

## 3. الأدوات (داخل C:\SubTools)
| الأداة | الرابط | يُفك إلى |
|---|---|---|
| alass 2.0.0 | https://github.com/kaegi/alass/releases/download/v2.0.0/alass-windows64.zip | `C:\SubTools\alass` |
| Subtitle Edit CLI (SeConv 5.4.0) | https://github.com/SubtitleEdit/subtitleedit/releases/download/v5.4.0/SeConv-Windows-x64.zip | `C:\SubTools\SeConv` |
| AutoSync 1.4.2 (≈306MB) | https://github.com/EVA0111/AutoSync/releases/download/v1.4.2/AutoSync-v1.4.2-Windows-Portable.zip | `C:\SubTools\AutoSync` |

- بصمة AutoSync (sha256): `9377f8b6aba6b4f9948b1e5f3733d4d3446e6265ddc96dd63eb24995f8d3913c`
- إن انقطع التنزيل فأكمله: `curl.exe -L -C - -o AutoSync.zip <الرابط>`
- قاموس تصحيح OCR إلى `C:\SubTools\SeConv\Dictionaries`: الملفات `eng_OCRFixReplaceList.xml` و`en_US.dic` و`en_US.aff` و`names.xml` من `https://raw.githubusercontent.com/SubtitleEdit/subtitleedit/main/Dictionaries/`
- انسخ [tools/pgs_to_srt.py](tools/pgs_to_srt.py) إلى `C:\SubTools\`
- مزامنة الصوت: `python -m pip install ffsubsync`
- اختياري (مطابقة لغتين في AutoSync، تضبط التوقيت ولا تترجم): `python -m pip install sentence-transformers torch scipy`

## 4. مهارة السينك
انسخ [skills/autosync/SKILL.md](skills/autosync/SKILL.md) إلى `.claude\skills\autosync\` و/أو `.gemini\config\skills\autosync\` داخل مجلد المستخدم.

## 5. ترتيب العمل
أضف [rules/workflow.md](rules/workflow.md) إلى ملف التعليمات.

## 6. التحقق (داخل مجلد ams-localization)
```powershell
python scripts/ams_run.py doctor
```
```powershell
python scripts/self_test.py
```
المتوقع: `"missing": "nothing: everything is set up"` و`RESULT: OK`.
