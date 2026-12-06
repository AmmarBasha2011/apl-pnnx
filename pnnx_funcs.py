"""مولّد تلقائياً — مكتبة pnnx لـ APL.

مكتبة pnnx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pnnx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PNNX_FUNCS = {
    "بنكس_بنكس": "pnnx.pnnx",
    "بنكس_وتيلس_وتيلس_تشيك_نوع": "pnnx.utils.utils.check_type",
    "بنكس_وتيلس_وتيلس_جلب_شاب_فروم_ينبوتس": "pnnx.utils.utils.get_shape_from_inputs",
    "بنكس_وتيلس_وتيلس_جلب_نوع_فروم_ينبوتس": "pnnx.utils.utils.get_type_from_inputs",
    "بنكس_وتيلس_وتيلس_جينيرات_ينبوتس_ارج": "pnnx.utils.utils.generate_inputs_arg",
    "بنكس_وتيلس_وتيلس_نص_ين_قائمة_إلى_نص": "pnnx.utils.utils.str_in_list_to_str",
    "بنكس_وتيلس_وتيلس_ينبوت_تورتش_نوع_إلى_نص": "pnnx.utils.utils.input_torch_type_to_str",
}

PNNX_CONSTS = {
    "بنكس_EXEC_DIR_PATH": "pnnx.EXEC_DIR_PATH",
    "بنكس_EXEC_PATH": "pnnx.EXEC_PATH",
}

IMPORT_MODULES = ['pnnx', 'pnnx.utils.convert', 'pnnx.utils.export', 'pnnx.utils.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pnnx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PNNX_HELP = [
    "# pnnx - مكتبة pnnx للغة APL",
]

_PNNX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pnnx_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PNNX_CONSTS:
        return PNNX_CONSTS[word]
    if word in PNNX_FUNCS:
        return PNNX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PNNX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PNNX_TOKEN.sub(_pnnx_replace, text)
