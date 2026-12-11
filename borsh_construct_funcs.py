"""مولّد تلقائياً — مكتبة borsh_construct لـ APL.

مكتبة borsh_construct للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية borsh_construct، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BORSH_CONSTRUCT_FUNCS = {
    "بورش_كونستروكت_كور_C_ستروكت": "borsh_construct.core.CStruct",
    "بورش_كونستروكت_كور_تشيك_سوبكون_اسم": "borsh_construct.core.check_subcon_name",
    "بورش_كونستروكت_كور_خيار": "borsh_construct.core.Option",
    "بورش_كونستروكت_كور_صف_ستروكت": "borsh_construct.core.TupleStruct",
    "بورش_كونستروكت_كور_فورمات_فيلد_نو_نان": "borsh_construct.core.FormatFieldNoNan",
    "بورش_كونستروكت_كور_فيك": "borsh_construct.core.Vec",
    "بورش_كونستروكت_كور_هاش_ضبط": "borsh_construct.core.HashSet",
    "بورش_كونستروكت_كور_هاش_طبّق": "borsh_construct.core.HashMap",
    "بورش_كونستروكت_ينوم_ينوم": "borsh_construct.enum.Enum",
}

BORSH_CONSTRUCT_CONSTS = {
    "بورش_كونستروكت_كور_TUPLE_DATA": "borsh_construct.core.TUPLE_DATA",
    "بورش_كونستروكت_ينوم_TUPLE_DATA": "borsh_construct.enum.TUPLE_DATA",
}

IMPORT_MODULES = ['borsh_construct', 'borsh_construct.core', 'borsh_construct.enum']
IMPORT_CHECK = r"(?<![\w.])(?:borsh_construct)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BORSH_CONSTRUCT_HELP = [
    "# borsh_construct - مكتبة borsh_construct للغة APL",
]

_BORSH_CONSTRUCT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _borsh_construct_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BORSH_CONSTRUCT_CONSTS:
        return BORSH_CONSTRUCT_CONSTS[word]
    if word in BORSH_CONSTRUCT_FUNCS:
        return BORSH_CONSTRUCT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BORSH_CONSTRUCT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BORSH_CONSTRUCT_TOKEN.sub(_borsh_construct_replace, text)
