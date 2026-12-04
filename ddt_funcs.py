"""مولّد تلقائياً — مكتبة ddt لـ APL.

مكتبة ddt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ddt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DDT_FUNCS = {
    "دت_أضف_تيست": "ddt.add_test",
    "دت_بروسيس_ملف_بيانات": "ddt.process_file_data",
    "دت_بيانات": "ddt.data",
    "دت_تيست_اسم_فورمات": "ddt.TestNameFormat",
    "دت_دت": "ddt.ddt",
    "دت_فيد_بيانات": "ddt.feed_data",
    "دت_مك_تيست_اسم": "ddt.mk_test_name",
    "دت_ملف_بيانات": "ddt.file_data",
    "دت_ناميد_بيانات": "ddt.named_data",
    "دت_هل_تريفيال": "ddt.is_trivial",
    "دت_ونباك": "ddt.unpack",
    "دت_يداتا": "ddt.idata",
}

DDT_CONSTS = {
    "دت_DATA_ATTR": "ddt.DATA_ATTR",
    "دت_FILE_ATTR": "ddt.FILE_ATTR",
    "دت_INDEX_LEN": "ddt.INDEX_LEN",
    "دت_YAML_لودير_ATTR": "ddt.YAML_LOADER_ATTR",
    "دت_ونباك_ATTR": "ddt.UNPACK_ATTR",
}

IMPORT_MODULES = ['ddt']
IMPORT_CHECK = r"(?<![\w.])(?:ddt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DDT_HELP = [
    "# ddt - مكتبة ddt للغة APL",
]

_DDT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ddt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DDT_CONSTS:
        return DDT_CONSTS[word]
    if word in DDT_FUNCS:
        return DDT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DDT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DDT_TOKEN.sub(_ddt_replace, text)
