"""مولّد تلقائياً — مكتبة cwe2 لـ APL.

مكتبة cwe2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cwe2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CWE2_FUNCS = {
    "كو_2_داتاباس_جلب_حسب_كاتيجوري": "cwe2.database.get_by_category",
    "كو_2_داتاباس_داتاباس": "cwe2.database.Database",
    "كو_2_داتاباس_داتاباس_جلب": "cwe2.database.Database.get",
    "كو_2_داتاباس_داتاباس_جلب_توب_25_كو": "cwe2.database.Database.get_top_25_cwe",
    "كو_2_داتاباس_داتاباس_جلب_حسب_تاج": "cwe2.database.Database.get_by_tag",
    "كو_2_داتاباس_داتاباس_جلب_واسب_توب_تين_2021": "cwe2.database.Database.get_owasp_top_ten_2021",
    "كو_2_داتاباس_داتاباس_جلب_ويكنيسيس_وسيد_حسب_نفد": "cwe2.database.Database.get_weaknesses_used_by_nvd",
    "كو_2_داتاباس_داتاباس_هل_كو_توب_25": "cwe2.database.Database.is_cwe_top_25",
    "كو_2_داتاباس_داتاباس_هل_واسب_توب_تين_2021": "cwe2.database.Database.is_owasp_top_ten_2021",
    "كو_2_داتاباس_داتاباس_هل_ويكنيسيس_وسيد_حسب_نفد": "cwe2.database.Database.is_weaknesses_used_by_nvd",
    "كو_2_داتاباس_هل_ين_كاتيجوري": "cwe2.database.is_in_category",
    "كو_2_داتاباس_ينفاليد_CWE_خطأ": "cwe2.database.InvalidCWEError",
    "كو_2_مابينجس_جلب_بيانات_ملف_مسار": "cwe2.mappings.get_data_file_path",
    "كو_2_ويكنيس_ويكنيس": "cwe2.weakness.Weakness",
    "كو_2_ويكنيس_ويكنيس_جلب": "cwe2.weakness.Weakness.get",
}

CWE2_CONSTS = {
}

IMPORT_MODULES = ['cwe2', 'cwe2.database', 'cwe2.mappings', 'cwe2.weakness']
IMPORT_CHECK = r"(?<![\w.])(?:cwe2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CWE2_HELP = [
    "# cwe2 - مكتبة cwe2 للغة APL",
]

_CWE2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cwe2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CWE2_CONSTS:
        return CWE2_CONSTS[word]
    if word in CWE2_FUNCS:
        return CWE2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CWE2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CWE2_TOKEN.sub(_cwe2_replace, text)
