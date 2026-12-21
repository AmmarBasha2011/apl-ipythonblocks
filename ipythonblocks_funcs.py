"""مولّد تلقائياً — مكتبة ipythonblocks لـ APL.

مكتبة ipythonblocks للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ipythonblocks، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IPYTHONBLOCKS_FUNCS = {
    "باي_موجة_ثالثة_يبيثونبلوكس_امسح": "ipythonblocks.ipythonblocks.clear",
    "باي_موجة_ثالثة_يبيثونبلوكس_بلوك": "ipythonblocks.ipythonblocks.Block",
    "باي_موجة_ثالثة_يبيثونبلوكس_بلوك_جريد": "ipythonblocks.ipythonblocks.BlockGrid",
    "باي_موجة_ثالثة_يبيثونبلوكس_بلوك_جريد_إلى_نص": "ipythonblocks.ipythonblocks.BlockGrid.to_text",
    "باي_موجة_ثالثة_يبيثونبلوكس_بلوك_جريد_انسخ": "ipythonblocks.ipythonblocks.BlockGrid.copy",
    "باي_موجة_ثالثة_يبيثونبلوكس_بلوك_جريد_انيمات": "ipythonblocks.ipythonblocks.BlockGrid.animate",
    "باي_موجة_ثالثة_يبيثونبلوكس_بلوك_جريد_بوست_إلى_ويب": "ipythonblocks.ipythonblocks.BlockGrid.post_to_web",
    "باي_موجة_ثالثة_يبيثونبلوكس_بلوك_جريد_ساف_يماج": "ipythonblocks.ipythonblocks.BlockGrid.save_image",
    "باي_موجة_ثالثة_يبيثونبلوكس_بلوك_جريد_شو": "ipythonblocks.ipythonblocks.BlockGrid.show",
    "باي_موجة_ثالثة_يبيثونبلوكس_بلوك_جريد_شو_يماج": "ipythonblocks.ipythonblocks.BlockGrid.show_image",
    "باي_موجة_ثالثة_يبيثونبلوكس_بلوك_جريد_فروم_ويب": "ipythonblocks.ipythonblocks.BlockGrid.from_web",
    "باي_موجة_ثالثة_يبيثونبلوكس_بلوك_جريد_فلاش": "ipythonblocks.ipythonblocks.BlockGrid.flash",
    "باي_موجة_ثالثة_يبيثونبلوكس_بلوك_شو": "ipythonblocks.ipythonblocks.Block.show",
    "باي_موجة_ثالثة_يبيثونبلوكس_بلوك_ضبط_كولورس": "ipythonblocks.ipythonblocks.Block.set_colors",
    "باي_موجة_ثالثة_يبيثونبلوكس_بيكسيل": "ipythonblocks.ipythonblocks.Pixel",
    "باي_موجة_ثالثة_يبيثونبلوكس_شاب_ميسماتش": "ipythonblocks.ipythonblocks.ShapeMismatch",
    "باي_موجة_ثالثة_يبيثونبلوكس_شو_كولور": "ipythonblocks.ipythonblocks.show_color",
    "باي_موجة_ثالثة_يبيثونبلوكس_شو_كولور_تريبل": "ipythonblocks.ipythonblocks.show_color_triple",
    "باي_موجة_ثالثة_يبيثونبلوكس_كولور": "ipythonblocks.ipythonblocks.Color",
    "باي_موجة_ثالثة_يبيثونبلوكس_يماج_جريد": "ipythonblocks.ipythonblocks.ImageGrid",
    "باي_موجة_ثالثة_يبيثونبلوكس_يماج_جريد_فروم_ويب": "ipythonblocks.ipythonblocks.ImageGrid.from_web",
    "باي_موجة_ثالثة_يبيثونبلوكس_يمبيد_كولوربيكير": "ipythonblocks.ipythonblocks.embed_colorpicker",
    "باي_موجة_ثالثة_يبيثونبلوكس_ينفاليد_كولور_سبيك": "ipythonblocks.ipythonblocks.InvalidColorSpec",
}

IPYTHONBLOCKS_CONSTS = {
}

IMPORT_MODULES = ['ipythonblocks', 'ipythonblocks.ipythonblocks']
IMPORT_CHECK = r"(?<![\w.])(?:ipythonblocks)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IPYTHONBLOCKS_HELP = [
    "# ipythonblocks - مكتبة ipythonblocks للغة APL",
]

_IPYTHONBLOCKS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ipythonblocks_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IPYTHONBLOCKS_CONSTS:
        return IPYTHONBLOCKS_CONSTS[word]
    if word in IPYTHONBLOCKS_FUNCS:
        return IPYTHONBLOCKS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IPYTHONBLOCKS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IPYTHONBLOCKS_TOKEN.sub(_ipythonblocks_replace, text)
