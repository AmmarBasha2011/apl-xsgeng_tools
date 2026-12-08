"""مولّد تلقائياً — مكتبة xsgeng_tools لـ APL.

مكتبة mytools للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mytools، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

XSGENG_TOOLS_FUNCS = {
    "ميتولس_بلاسما_بك": "mytools.plasma.Pc",
    "ميتولس_بلاسما_تشي": "mytools.plasma.chi",
    "ميتولس_بلاسما_ماتشيد_ن_0": "mytools.plasma.matched_n0",
    "ميتولس_بلاسما_نك": "mytools.plasma.nc",
    "ميتولس_بلوت_أضف_تيتليس": "mytools.plot.add_titles",
    "ميتولس_بلوت_أضف_ينسيت_كولوربار": "mytools.plot.add_inset_colorbar",
    "ميتولس_بلوت_بلوت_جرادينت_سطر": "mytools.plot.plot_gradient_line",
    "ميتولس_سميلي_اقرأ_سكالار": "mytools.smilei.read_scalar",
    "ميتولس_سميلي_جلب_بارتيكل": "mytools.smilei.get_particle",
    "ميتولس_سميلي_جلب_تراج": "mytools.smilei.get_traj",
    "ميتولس_سميلي_جلب_تيميستيبس": "mytools.smilei.get_timesteps",
    "ميتولس_سميلي_جلب_سيلسيز": "mytools.smilei.get_cellsize",
    "ميتولس_سميلي_جلب_فيلد": "mytools.smilei.get_field",
    "ميتولس_سميلي_جلب_يكستينت": "mytools.smilei.get_extent",
    "ميتولس_فبيك_جلب_فيلد": "mytools.fbpic.get_field",
    "ميتولس_فبيك_جلب_فيلد_بارتيال": "mytools.fbpic.get_field_partial",
    "ميتولس_فبيك_جلب_فيلد_شريحة": "mytools.fbpic.get_field_slice",
    "ميتولس_فبيك_جلب_ه_5_فيليس": "mytools.fbpic.get_h5files",
    "ميتولس_لاسير_E0_فروم_I": "mytools.laser.E0_from_I",
    "ميتولس_لاسير_E0_فروم_ا_0": "mytools.laser.E0_from_a0",
    "ميتولس_لاسير_E0_فروم_بوير": "mytools.laser.E0_from_power",
    "ميتولس_لاسير_I_فروم_E0": "mytools.laser.I_from_E0",
    "ميتولس_لاسير_I_فروم_ا_0": "mytools.laser.I_from_a0",
    "ميتولس_لاسير_ا_0_فروم_E0": "mytools.laser.a0_from_E0",
    "ميتولس_لاسير_ا_0_فروم_I": "mytools.laser.a0_from_I",
    "ميتولس_لاسير_ا_0_فروم_بوير": "mytools.laser.a0_from_power",
    "ميتولس_لاسير_بوير": "mytools.laser.power",
    "ميتولس_لاسير_جاوسيان_سباك_بروفيل": "mytools.laser.GaussianSpaceProfile",
    "ميتولس_لاسير_و_0_فروم_بوير": "mytools.laser.w0_from_power",
}

XSGENG_TOOLS_CONSTS = {
}

IMPORT_MODULES = ['mytools', 'mytools.fbpic', 'mytools.laser', 'mytools.plasma', 'mytools.plot', 'mytools.smilei']
IMPORT_CHECK = r"(?<![\w.])(?:mytools)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

XSGENG_TOOLS_HELP = [
    "# xsgeng_tools - مكتبة mytools للغة APL",
]

_XSGENG_TOOLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _xsgeng_tools_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in XSGENG_TOOLS_CONSTS:
        return XSGENG_TOOLS_CONSTS[word]
    if word in XSGENG_TOOLS_FUNCS:
        return XSGENG_TOOLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def XSGENG_TOOLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _XSGENG_TOOLS_TOKEN.sub(_xsgeng_tools_replace, text)
