# مكتبة onepiece_lang للغة APL

مكتبة onepiece_interpreter للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `onepiece_interpreter`.

## التثبيت

```
عمار مكتبة تحميل onepiece_lang
```

أو من داخل مشروعك:

```apl
استورد onepiece_interpreter
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `onepiece_interpreter`، فلازم تكون متسطبة:

```
pip install onepiece-lang
```

## الكلمات اللي بتضيفها

**13 عنصراً عربياً** (الدوال: 13، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ونيبيك_ينتيربريتير_استدعاء_بويلتين` | `onepiece_interpreter.call_builtin` | دالة |
| `ونيبيك_ينتيربريتير_رونتيم_خطأ` | `onepiece_interpreter.RuntimeError_` | دالة |
| `ونيبيك_ينتيربريتير_ريتورن_سيجنال` | `onepiece_interpreter.ReturnSignal` | دالة |
| `ونيبيك_ينتيربريتير_شغّل_نص` | `onepiece_interpreter.run_string` | دالة |
| `ونيبيك_ينتيربريتير_قسّم_ارجس` | `onepiece_interpreter.split_args` | دالة |
| `ونيبيك_ينتيربريتير_قسّم_يكسبريسيون` | `onepiece_interpreter.split_expression` | دالة |
| `ونيبيك_ينتيربريتير_واحد_بيك_ينتيربريتير` | `onepiece_interpreter.OnePieceInterpreter` | دالة |
| `ونيبيك_ينتيربريتير_واحد_بيك_ينتيربريتير_بارس_بلوك` | `onepiece_interpreter.OnePieceInterpreter.parse_block` | دالة |
| `ونيبيك_ينتيربريتير_واحد_بيك_ينتيربريتير_شغّل` | `onepiece_interpreter.OnePieceInterpreter.run` | دالة |
| `ونيبيك_ينتيربريتير_واحد_بيك_ينتيربريتير_يفال_شرط` | `onepiece_interpreter.OnePieceInterpreter.eval_condition` | دالة |
| `ونيبيك_ينتيربريتير_واحد_بيك_ينتيربريتير_يفال_يكسبر` | `onepiece_interpreter.OnePieceInterpreter.eval_expr` | دالة |
| `ونيبيك_ينتيربريتير_واحد_بيك_ينتيربريتير_يكسيك_نود` | `onepiece_interpreter.OnePieceInterpreter.exec_node` | دالة |
| `ونيبيك_ينتيربريتير_يفال_ليتيرال` | `onepiece_interpreter.eval_literal` | دالة |
