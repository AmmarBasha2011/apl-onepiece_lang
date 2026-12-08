"""مولّد تلقائياً — مكتبة onepiece_lang لـ APL.

مكتبة onepiece_interpreter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية onepiece_interpreter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ONEPIECE_LANG_FUNCS = {
    "ونيبيك_ينتيربريتير_استدعاء_بويلتين": "onepiece_interpreter.call_builtin",
    "ونيبيك_ينتيربريتير_رونتيم_خطأ": "onepiece_interpreter.RuntimeError_",
    "ونيبيك_ينتيربريتير_ريتورن_سيجنال": "onepiece_interpreter.ReturnSignal",
    "ونيبيك_ينتيربريتير_شغّل_نص": "onepiece_interpreter.run_string",
    "ونيبيك_ينتيربريتير_قسّم_ارجس": "onepiece_interpreter.split_args",
    "ونيبيك_ينتيربريتير_قسّم_يكسبريسيون": "onepiece_interpreter.split_expression",
    "ونيبيك_ينتيربريتير_واحد_بيك_ينتيربريتير": "onepiece_interpreter.OnePieceInterpreter",
    "ونيبيك_ينتيربريتير_واحد_بيك_ينتيربريتير_بارس_بلوك": "onepiece_interpreter.OnePieceInterpreter.parse_block",
    "ونيبيك_ينتيربريتير_واحد_بيك_ينتيربريتير_شغّل": "onepiece_interpreter.OnePieceInterpreter.run",
    "ونيبيك_ينتيربريتير_واحد_بيك_ينتيربريتير_يفال_شرط": "onepiece_interpreter.OnePieceInterpreter.eval_condition",
    "ونيبيك_ينتيربريتير_واحد_بيك_ينتيربريتير_يفال_يكسبر": "onepiece_interpreter.OnePieceInterpreter.eval_expr",
    "ونيبيك_ينتيربريتير_واحد_بيك_ينتيربريتير_يكسيك_نود": "onepiece_interpreter.OnePieceInterpreter.exec_node",
    "ونيبيك_ينتيربريتير_يفال_ليتيرال": "onepiece_interpreter.eval_literal",
}

ONEPIECE_LANG_CONSTS = {
}

IMPORT_MODULES = ['onepiece_interpreter']
IMPORT_CHECK = r"(?<![\w.])(?:onepiece_interpreter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ONEPIECE_LANG_HELP = [
    "# onepiece_lang - مكتبة onepiece_interpreter للغة APL",
]

_ONEPIECE_LANG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _onepiece_lang_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ONEPIECE_LANG_CONSTS:
        return ONEPIECE_LANG_CONSTS[word]
    if word in ONEPIECE_LANG_FUNCS:
        return ONEPIECE_LANG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ONEPIECE_LANG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ONEPIECE_LANG_TOKEN.sub(_onepiece_lang_replace, text)
