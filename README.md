![سلسلة عمل لغة برمجة من الصفر](banner.png)

# سلسلة عمل لغة برمجة من الصفر

Build your own programming language, step by step, in Python. The explanations are in Egyptian Arabic.

الكود بتاع سلسلة [Code With D](https://www.youtube.com/@codewithd). في أول 4 حلقات هتعمل لغة بتاخد الحسبة اللي بتكتبها، وتفهمها، وترد عليك:

```
my language> 2 + 3 × 4
14
```

## اللغة دي بتاعتك
كل اختياراتك في ملف واحد: `language.py`. غيّر كلمة الطباعة، أو علامة الضرب، أو مين يتحسب الأول، ولغتك كلها هتمشي وراك.

ابدأ من [ورقة تصميم لغتي](MY-LANGUAGE.md).

## الحلقات

| # | الحلقة | أهم النقط | الفيديو |
|---|---|---|---|
| 1 | [يعني إيه لغة برمجة؟](01-what-is-a-language/) | لغة البرمجة، Compiler، Interpreter، JIT، Syntax وSemantics | [شوف الحلقة](https://youtu.be/YVI_PtjdNuw) |
| 2 | إزاي لغتك تقرا الكود؟ (Tokenizer) | Token، Tokenizer، 3 طرق | قريباً |
| 3 | الشجرة اللي جوه أي كود (AST) | AST، Parse tree، الحساب | قريباً |
| 4 | ليه 2 + 3 × 4 بـ 14 مش 20؟ (Parser) | Parser، بأداة، بالإيد، Pratt parsing، الأولوية | قريباً |

كل حلقة بتنزل هنا مع الفيديو بتاعها. كل فولدر بيشتغل لوحده، وفيه الشرح والتمرين وحله (`exercise.py`).

## التشغيل
محتاج Python 3.10 أو أحدث، ومن غير أي مكتبات.

```
cd 01-what-is-a-language
python main.py hello.lang
```

## بصراحة: الكود ده اتكتب إزاي؟
**Written with help from Claude and Gemini.** جزء من الكود مكتوب بمساعدة الذكاء الاصطناعي.

والهدف هنا مش إنك تكتب كل سطر بإيدك. الهدف إنك تفهم كل خطوة بتعمل إيه وليه، عشان تعرف تغيّر وتصلّح وتكمّل لوحدك.

## القراية
- [Crafting Interpreters](https://craftinginterpreters.com): المرجع الأساسي، ومجاني أونلاين.
- [Writing An Interpreter In Go](https://interpreterbook.com): لو بتحب تكتب مع الكتاب.
- [مقال matklad عن Pratt parsing](https://matklad.github.io/2020/04/13/simple-but-powerful-pratt-parsing.html): بعد الحلقة 4.

## الرخصة
[MIT](LICENSE): استعمل الكود وغيّر فيه براحتك.
