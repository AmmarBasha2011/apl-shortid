"""مولّد تلقائياً — مكتبة shortid لـ APL.

مكتبة shortid للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية shortid، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SHORTID_FUNCS = {
    "شورتيد_الفابيت_الفابيت": "shortid.alphabet.Alphabet",
    "شورتيد_الفابيت_الفابيت_جلب": "shortid.alphabet.Alphabet.get",
    "شورتيد_الفابيت_الفابيت_جلب_شوفليد": "shortid.alphabet.Alphabet.get_shuffled",
    "شورتيد_الفابيت_الفابيت_ريسيت": "shortid.alphabet.Alphabet.reset",
    "شورتيد_الفابيت_الفابيت_شوفل": "shortid.alphabet.Alphabet.shuffle",
    "شورتيد_الفابيت_الفابيت_ضبط": "shortid.alphabet.Alphabet.set",
    "شورتيد_الفابيت_الفابيت_لوكوب": "shortid.alphabet.Alphabet.lookup",
    "شورتيد_شورت_يد": "shortid.ShortId",
    "شورتيد_شورت_يد_جينيرات": "shortid.ShortId.generate",
    "شورتيد_ينكودير_ينكودير": "shortid.encoder.Encoder",
    "شورتيد_ينكودير_ينكودير_ينكود": "shortid.encoder.Encoder.encode",
}

SHORTID_CONSTS = {
    "شورتيد_الفابيت_الفابيت_وريجينال": "shortid.alphabet.Alphabet.ORIGINAL",
}

IMPORT_MODULES = ['shortid', 'shortid.alphabet', 'shortid.encoder']
IMPORT_CHECK = r"(?<![\w.])(?:shortid)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SHORTID_HELP = [
    "# shortid - مكتبة shortid للغة APL",
]

_SHORTID_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _shortid_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SHORTID_CONSTS:
        return SHORTID_CONSTS[word]
    if word in SHORTID_FUNCS:
        return SHORTID_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SHORTID_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SHORTID_TOKEN.sub(_shortid_replace, text)
