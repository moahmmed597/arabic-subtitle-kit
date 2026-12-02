# إعداد مساعد ذكي لترجمة ومزامنة الترجمات العربية

طريقة كاملة لتجهيز **Claude Code** أو **Antigravity** على ويندوز ليبحث عن ترجمة عربية، ويضبط توقيتها، وإن لم يجدها يترجمها.

## ابدأ بنسخ هذا السطر لمساعدك
```text
اقرأ https://github.com/moahmmed597/arabic-subtitle-kit وابدأ بملف LEARN.md، تعلّم كل ما فيه (القواعد والمهارات والأدوات)، ولخّص لي فهمك، ثم جهّز جهازي بعد موافقتي.
```

أو امسح الرمز بالجوال لفتح الصفحة:

![QR](qr.png)

## أسهل طريقة
أرسل لمساعدك رابط هذا المستودع وقل: **«جهّز لي هذا حسب SETUP.md»**.

## المكونات
| الجزء | المصدر |
|---|---|
| مهارة الترجمة ams-localization | [9jfcc/ams-localization](https://github.com/9jfcc/ams-localization) |
| مزامنة النسخ المختلفة والصوت | [EVA0111/AutoSync](https://github.com/EVA0111/AutoSync) |
| مزامنة على ترجمة مرجعية | [kaegi/alass](https://github.com/kaegi/alass) |
| مزامنة على الصوت | [ffsubsync](https://github.com/smacke/ffsubsync) |
| تحويل PGS إلى SRT | [Subtitle Edit](https://github.com/SubtitleEdit/subtitleedit) + Tesseract + `tools/pgs_to_srt.py` |

البرامج لأصحابها وتُنزّل من مصادرها الرسمية؛ هذا المستودع فيه دليل الإعداد وإضافاتنا فقط.

## دروس من التجربة
- **الإنجليزية المدمجة في الـ remux** أفضل غالباً من تنزيلها من المواقع، و**SDH** تساعد في التذكير والتأنيث.
- اختبار على ترجمة عربية أُخّرت 7.5 ثانية مع مرجع إنجليزي: **alass** ضبط 100% من الأسطر بفارق أقل من 0.3 ثانية، و**AutoSync** (مطابقة المعنى) 98.6% وطلب مراجعة الباقي.
- تحويل PGS لفيلم ≈4.5 دقيقة، وتبقى أخطاء قليلة في أسطر الغناء.
- **لم يُختبر بعد:** مزامنة الصوت/الدبلجة بـ AutoSync، وترجمة عمل كامل بالمهارة.

## الملفات
- [SETUP.md](SETUP.md) خطوات التثبيت
- [rules/workflow.md](rules/workflow.md) ترتيب العمل
- [patches/ams-local-preference.md](patches/ams-local-preference.md) تعديلنا على مهارة الترجمة
- [skills/autosync/SKILL.md](skills/autosync/SKILL.md) مهارة السينك
- [tools/pgs_to_srt.py](tools/pgs_to_srt.py)
- [extras/games-localization-prompt.md](extras/games-localization-prompt.md) الفكرة نفسها لتعريب الألعاب
- [LEARN.md](LEARN.md) و[CONSTITUTION.md](CONSTITUTION.md)
