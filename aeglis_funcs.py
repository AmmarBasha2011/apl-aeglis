"""مولّد تلقائياً — مكتبة aeglis لـ APL.

مكتبة aeglis للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aeglis، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AEGLIS_FUNCS = {
    "ايجليس_ايجليس": "aeglis.Aeglis",
    "ايجليس_ايجليس_خطأ": "aeglis.AeglisError",
    "ايجليس_ايجليس_ديب_سكان": "aeglis.Aeglis.deep_scan",
    "ايجليس_ايجليس_سكان": "aeglis.Aeglis.scan",
    "ايجليس_ايجليس_فيريفي_ويبهوك": "aeglis.Aeglis.verify_webhook",
}

AEGLIS_CONSTS = {
}

IMPORT_MODULES = ['aeglis']
IMPORT_CHECK = r"(?<![\w.])(?:aeglis)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AEGLIS_HELP = [
    "# aeglis - مكتبة aeglis للغة APL",
]

_AEGLIS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aeglis_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AEGLIS_CONSTS:
        return AEGLIS_CONSTS[word]
    if word in AEGLIS_FUNCS:
        return AEGLIS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AEGLIS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AEGLIS_TOKEN.sub(_aeglis_replace, text)
