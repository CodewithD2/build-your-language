# مصطلحات الحلقة 1

| المصطلح | معناه |
|---|---|
| Source code | نص البرنامج زي ما كتبته |
| Implementation | البرنامج اللي بينفذ قواعد اللغة |
| Compiler / Interpreter / JIT | تلات طرق للتنفيذ، شرحهم في README |
| Bytecode | تعليمات بسيطة بين الكود والتنفيذ |
| Dynamic typing | اللغة بتعرف نوع القيمة وقت التشغيل |
| Paradigm | أسلوب تفكير في الكود: خطوات، functional، OOP |

# مشاكل هتقابلك وحلها (اتجربت على Python 3.13)

| الرسالة أو السلوك | السبب | الحل |
|---|---|---|
| `IndexError: list index out of range` | شغّلت `main.py` من غير اسم ملف | `python main.py hello.lang` |
| `FileNotFoundError: ... 'nope.lang'` | اسم الملف غلط، أو التيرمينال في مجلد تاني | ادخل مجلد الحلقة الأول |
| `I don't understand: print("a") ` والسطر شكله صح | مسافة في أول السطر أو آخره | شيلها. الحلقة 2 بتحلها |
| `I don't understand: print('x')` | علامة تنصيص مفردة | استعمل `"` |
| `print("a", "b")` بتطبع `a", "b` | إحنا بنقص الأطراف بس، مش فاهمين الفاصلة | طبيعي في الحلقة دي |
| `UnicodeEncodeError: 'charmap'...` مع العربي | بتحول الناتج لملف أو برنامج تاني على Windows | شغّل قبلها `$env:PYTHONUTF8=1` |
| غيرت `PRINT`، وكل السطور بقت `I don't understand` | الكلمة اتغيرت في `language.py` بس | غيّرها في ملف `.lang` كمان |
| `ImportError: cannot import name 'PRINT'` | السطر ممسوح من `language.py`، أو اسمه اتغير | الاسم اللي على الشمال `PRINT` ثابت، واللي بين العلامتين هو اللي بتغيره |
