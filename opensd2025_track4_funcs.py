"""مولّد تلقائياً — مكتبة opensd2025_track4 لـ APL.

مكتبة sdypy_template_project للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sdypy_template_project، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENSD2025_TRACK4_FUNCS = {
    "سديبي_تيمبلات_بروجيكت_افتح_سد_كليمين_مي_اسم": "sdypy_template_project.open_sd_klemen.my_name",
    "سديبي_تيمبلات_بروجيكت_فيسواليز_انيمات_فيديو": "sdypy_template_project.visualize.animate_video",
    "سديبي_تيمبلات_بروجيكت_فيسواليز_شو_ريفيرينك_يماج": "sdypy_template_project.visualize.show_reference_image",
    "سديبي_تيمبلات_بروجيكت_كور_ترجمة": "sdypy_template_project.core.translation",
    "سديبي_تيمبلات_بروجيكت_كور_جلب_ديسبلاسيمينتس": "sdypy_template_project.core.get_displacements",
    "سديبي_تيمبلات_بروجيكت_كور_روي_كسي": "sdypy_template_project.core.roi_xy",
    "سديبي_تيمبلات_بروجيكت_كور_كوست_فونكتيون": "sdypy_template_project.core.cost_function",
    "سديبي_تيمبلات_بروجيكت_وبينسد_لورينزو_مي_آخر_اسم": "sdypy_template_project.opensd_lorenzo.my_last_name",
}

OPENSD2025_TRACK4_CONSTS = {
}

IMPORT_MODULES = ['sdypy_template_project', 'sdypy_template_project.core', 'sdypy_template_project.open_sd_klemen', 'sdypy_template_project.opensd_lorenzo', 'sdypy_template_project.visualize']
IMPORT_CHECK = r"(?<![\w.])(?:sdypy_template_project)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENSD2025_TRACK4_HELP = [
    "# opensd2025_track4 - مكتبة sdypy_template_project للغة APL",
]

_OPENSD2025_TRACK4_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _opensd2025_track4_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENSD2025_TRACK4_CONSTS:
        return OPENSD2025_TRACK4_CONSTS[word]
    if word in OPENSD2025_TRACK4_FUNCS:
        return OPENSD2025_TRACK4_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENSD2025_TRACK4_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENSD2025_TRACK4_TOKEN.sub(_opensd2025_track4_replace, text)
