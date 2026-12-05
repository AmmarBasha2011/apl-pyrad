"""مولّد تلقائياً — مكتبة pyrad لـ APL.

مكتبة docs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية docs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYRAD_FUNCS = {
    "دوكس_جيندوكس_بارس_ارجس": "docs.gendocs.parse_args",
    "دوكس_جيندوكس_باليت_اسم_رتّب_مفتاح": "docs.gendocs.palette_name_sort_key",
    "دوكس_جيندوكس_جد_باليتيس": "docs.gendocs.find_palettes",
    "دوكس_جيندوكس_جين_يماجيس": "docs.gendocs.gen_images",
    "دوكس_جيندوكس_ريندير_دوك_باج": "docs.gendocs.render_doc_page",
    "دوكس_جيندوكس_مكدوكس": "docs.gendocs.mkdocs",
    "دوكس_جيندوكس_مين": "docs.gendocs.main",
}

PYRAD_CONSTS = {
}

IMPORT_MODULES = ['docs', 'docs.gendocs']
IMPORT_CHECK = r"(?<![\w.])(?:docs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYRAD_HELP = [
    "# pyrad - مكتبة docs للغة APL",
]

_PYRAD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyrad_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYRAD_CONSTS:
        return PYRAD_CONSTS[word]
    if word in PYRAD_FUNCS:
        return PYRAD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYRAD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYRAD_TOKEN.sub(_pyrad_replace, text)
