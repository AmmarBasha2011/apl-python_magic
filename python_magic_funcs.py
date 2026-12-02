"""مولّد تلقائياً — مكتبة python_magic لـ APL.

تحديد نوع الملف.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية magic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_MAGIC_FUNCS = {
    "ماجيك_فروم_بوفير": "magic.from_buffer",
    "ماجيك_فروم_ديسكريبتور": "magic.from_descriptor",
    "ماجيك_فروم_ملف": "magic.from_file",
    "ماجيك_فيرسيون": "magic.version",
    "ماجيك_كومبات_افتح": "magic.compat.open",
    "ماجيك_كومبات_ديتيكت_فروم_فوبج": "magic.compat.detect_from_fobj",
    "ماجيك_كومبات_ديتيكت_فروم_فيلينام": "magic.compat.detect_from_filename",
    "ماجيك_كومبات_ديتيكت_فروم_كونتينت": "magic.compat.detect_from_content",
    "ماجيك_كومبات_ماجيك": "magic.compat.Magic",
    "ماجيك_كومبات_ماجيك_أغلق": "magic.compat.Magic.close",
    "ماجيك_كومبات_ماجيك_بوفير": "magic.compat.Magic.buffer",
    "ماجيك_كومبات_ماجيك_تشيك": "magic.compat.Magic.check",
    "ماجيك_كومبات_ماجيك_حمّل": "magic.compat.Magic.load",
    "ماجيك_كومبات_ماجيك_خطأ": "magic.compat.Magic.error",
    "ماجيك_كومبات_ماجيك_ديسكريبتور": "magic.compat.Magic.descriptor",
    "ماجيك_كومبات_ماجيك_سيتفلاجس": "magic.compat.Magic.setflags",
    "ماجيك_كومبات_ماجيك_ضبط": "magic.compat.magic_set",
    "ماجيك_كومبات_ماجيك_قائمة": "magic.compat.Magic.list",
    "ماجيك_كومبات_ماجيك_كومبيل": "magic.compat.Magic.compile",
    "ماجيك_كومبات_ماجيك_ملف": "magic.compat.Magic.file",
    "ماجيك_كومبات_ماجيك_يرنو": "magic.compat.Magic.errno",
    "ماجيك_كومبات_ملف_ماجيك": "magic.compat.FileMagic",
    "ماجيك_كويرك_فيلينام": "magic.coerce_filename",
    "ماجيك_لودير_حمّل_ليب": "magic.loader.load_lib",
    "ماجيك_ماجيك": "magic.Magic",
    "ماجيك_ماجيك_استثناء": "magic.MagicException",
    "ماجيك_ماجيك_بوفير": "magic.magic_buffer",
    "ماجيك_ماجيك_جيتبارام": "magic.Magic.getparam",
    "ماجيك_ماجيك_جيتبارام_2": "magic.magic_getparam",
    "ماجيك_ماجيك_حمّل": "magic.magic_load",
    "ماجيك_ماجيك_ديسكريبتور": "magic.magic_descriptor",
    "ماجيك_ماجيك_سيتبارام": "magic.Magic.setparam",
    "ماجيك_ماجيك_سيتبارام_2": "magic.magic_setparam",
    "ماجيك_ماجيك_فروم_بوفير": "magic.Magic.from_buffer",
    "ماجيك_ماجيك_فروم_ديسكريبتور": "magic.Magic.from_descriptor",
    "ماجيك_ماجيك_فروم_ملف": "magic.Magic.from_file",
    "ماجيك_ماجيك_ملف": "magic.magic_file",
    "ماجيك_ميب_ديكود": "magic.maybe_decode",
    "ماجيك_ونباث": "magic.unpath",
    "ماجيك_يرورتشيك_نول": "magic.errorcheck_null",
    "ماجيك_يرورتشيك_نيجاتيف_واحد": "magic.errorcheck_negative_one",
}

PYTHON_MAGIC_CONSTS = {
    "ماجيك_APPLE": "magic.APPLE",
    "ماجيك_CHECK": "magic.CHECK",
    "ماجيك_DEBUG": "magic.DEBUG",
    "ماجيك_ERROR": "magic.ERROR",
    "ماجيك_MAGIC_APPLE": "magic.MAGIC_APPLE",
    "ماجيك_MAGIC_CHECK": "magic.MAGIC_CHECK",
    "ماجيك_MAGIC_DEBUG": "magic.MAGIC_DEBUG",
    "ماجيك_MAGIC_ERROR": "magic.MAGIC_ERROR",
    "ماجيك_MAGIC_MIME": "magic.MAGIC_MIME",
    "ماجيك_MAGIC_MIME_TYPE": "magic.MAGIC_MIME_TYPE",
    "ماجيك_MAGIC_MIME_ينكودينج": "magic.MAGIC_MIME_ENCODING",
    "ماجيك_MAGIC_NONE": "magic.MAGIC_NONE",
    "ماجيك_MAGIC_NO_CHECK_ASCII": "magic.MAGIC_NO_CHECK_ASCII",
    "ماجيك_MAGIC_NO_CHECK_CDF": "magic.MAGIC_NO_CHECK_CDF",
    "ماجيك_MAGIC_NO_CHECK_ELF": "magic.MAGIC_NO_CHECK_ELF",
    "ماجيك_MAGIC_NO_CHECK_SOFT": "magic.MAGIC_NO_CHECK_SOFT",
    "ماجيك_MAGIC_NO_CHECK_TAR": "magic.MAGIC_NO_CHECK_TAR",
    "ماجيك_MAGIC_NO_CHECK_TEXT": "magic.MAGIC_NO_CHECK_TEXT",
    "ماجيك_MAGIC_NO_CHECK_TROFF": "magic.MAGIC_NO_CHECK_TROFF",
    "ماجيك_MAGIC_NO_CHECK_ابتيب": "magic.MAGIC_NO_CHECK_APPTYPE",
    "ماجيك_MAGIC_NO_CHECK_بويلتين": "magic.MAGIC_NO_CHECK_BUILTIN",
    "ماجيك_MAGIC_NO_CHECK_توكينس": "magic.MAGIC_NO_CHECK_TOKENS",
    "ماجيك_MAGIC_NO_CHECK_فورتران": "magic.MAGIC_NO_CHECK_FORTRAN",
    "ماجيك_MAGIC_NO_CHECK_كومبريس": "magic.MAGIC_NO_CHECK_COMPRESS",
    "ماجيك_MAGIC_NO_CHECK_ينكودينج": "magic.MAGIC_NO_CHECK_ENCODING",
    "ماجيك_MAGIC_PARAM_BYTES_MAX": "magic.MAGIC_PARAM_BYTES_MAX",
    "ماجيك_MAGIC_PARAM_ELF_NOTES_MAX": "magic.MAGIC_PARAM_ELF_NOTES_MAX",
    "ماجيك_MAGIC_PARAM_ELF_PHNUM_MAX": "magic.MAGIC_PARAM_ELF_PHNUM_MAX",
    "ماجيك_MAGIC_PARAM_ELF_SHNUM_MAX": "magic.MAGIC_PARAM_ELF_SHNUM_MAX",
    "ماجيك_MAGIC_PARAM_INDIR_MAX": "magic.MAGIC_PARAM_INDIR_MAX",
    "ماجيك_MAGIC_PARAM_NAME_MAX": "magic.MAGIC_PARAM_NAME_MAX",
    "ماجيك_MAGIC_PARAM_REGEX_MAX": "magic.MAGIC_PARAM_REGEX_MAX",
    "ماجيك_MAGIC_RAW": "magic.MAGIC_RAW",
    "ماجيك_MAGIC_بريسيرف_ATIME": "magic.MAGIC_PRESERVE_ATIME",
    "ماجيك_MAGIC_ديفيسيس": "magic.MAGIC_DEVICES",
    "ماجيك_MAGIC_سيملينك": "magic.MAGIC_SYMLINK",
    "ماجيك_MAGIC_كومبريس": "magic.MAGIC_COMPRESS",
    "ماجيك_MAGIC_كونتينوي": "magic.MAGIC_CONTINUE",
    "ماجيك_MAGIC_يكستينسيون": "magic.MAGIC_EXTENSION",
    "ماجيك_MIME": "magic.MIME",
    "ماجيك_MIME_TYPE": "magic.MIME_TYPE",
    "ماجيك_MIME_ينكودينج": "magic.MIME_ENCODING",
    "ماجيك_NONE": "magic.NONE",
    "ماجيك_NO_CHECK_CDF": "magic.NO_CHECK_CDF",
    "ماجيك_NO_CHECK_ELF": "magic.NO_CHECK_ELF",
    "ماجيك_NO_CHECK_SOFT": "magic.NO_CHECK_SOFT",
    "ماجيك_NO_CHECK_TAR": "magic.NO_CHECK_TAR",
    "ماجيك_NO_CHECK_TEXT": "magic.NO_CHECK_TEXT",
    "ماجيك_NO_CHECK_ابتيب": "magic.NO_CHECK_APPTYPE",
    "ماجيك_NO_CHECK_بويلتين": "magic.NO_CHECK_BUILTIN",
    "ماجيك_NO_CHECK_توكينس": "magic.NO_CHECK_TOKENS",
    "ماجيك_NO_CHECK_كومبريس": "magic.NO_CHECK_COMPRESS",
    "ماجيك_NO_CHECK_ينكودينج": "magic.NO_CHECK_ENCODING",
    "ماجيك_RAW": "magic.RAW",
    "ماجيك_RTLD_LOCAL": "magic.RTLD_LOCAL",
    "ماجيك_RTLD_جلوبال": "magic.RTLD_GLOBAL",
    "ماجيك_افتراضي_MODE": "magic.DEFAULT_MODE",
    "ماجيك_بريسيرف_ATIME": "magic.PRESERVE_ATIME",
    "ماجيك_ديفيسيس": "magic.DEVICES",
    "ماجيك_سيملينك": "magic.SYMLINK",
    "ماجيك_كومبات_APPLE": "magic.compat.APPLE",
    "ماجيك_كومبات_CHECK": "magic.compat.CHECK",
    "ماجيك_كومبات_DEBUG": "magic.compat.DEBUG",
    "ماجيك_كومبات_ERROR": "magic.compat.ERROR",
    "ماجيك_كومبات_MAGIC_APPLE": "magic.compat.MAGIC_APPLE",
    "ماجيك_كومبات_MAGIC_CHECK": "magic.compat.MAGIC_CHECK",
    "ماجيك_كومبات_MAGIC_DEBUG": "magic.compat.MAGIC_DEBUG",
    "ماجيك_كومبات_MAGIC_ERROR": "magic.compat.MAGIC_ERROR",
    "ماجيك_كومبات_MAGIC_MIME": "magic.compat.MAGIC_MIME",
    "ماجيك_كومبات_MAGIC_MIME_TYPE": "magic.compat.MAGIC_MIME_TYPE",
    "ماجيك_كومبات_MAGIC_MIME_ينكودينج": "magic.compat.MAGIC_MIME_ENCODING",
    "ماجيك_كومبات_MAGIC_NONE": "magic.compat.MAGIC_NONE",
    "ماجيك_كومبات_MAGIC_NO_CHECK_CDF": "magic.compat.MAGIC_NO_CHECK_CDF",
    "ماجيك_كومبات_MAGIC_NO_CHECK_ELF": "magic.compat.MAGIC_NO_CHECK_ELF",
    "ماجيك_كومبات_MAGIC_NO_CHECK_SOFT": "magic.compat.MAGIC_NO_CHECK_SOFT",
    "ماجيك_كومبات_MAGIC_NO_CHECK_TAR": "magic.compat.MAGIC_NO_CHECK_TAR",
    "ماجيك_كومبات_MAGIC_NO_CHECK_TEXT": "magic.compat.MAGIC_NO_CHECK_TEXT",
    "ماجيك_كومبات_MAGIC_NO_CHECK_ابتيب": "magic.compat.MAGIC_NO_CHECK_APPTYPE",
    "ماجيك_كومبات_MAGIC_NO_CHECK_بويلتين": "magic.compat.MAGIC_NO_CHECK_BUILTIN",
    "ماجيك_كومبات_MAGIC_NO_CHECK_توكينس": "magic.compat.MAGIC_NO_CHECK_TOKENS",
    "ماجيك_كومبات_MAGIC_NO_CHECK_كومبريس": "magic.compat.MAGIC_NO_CHECK_COMPRESS",
    "ماجيك_كومبات_MAGIC_NO_CHECK_ينكودينج": "magic.compat.MAGIC_NO_CHECK_ENCODING",
    "ماجيك_كومبات_MAGIC_RAW": "magic.compat.MAGIC_RAW",
    "ماجيك_كومبات_MAGIC_بريسيرف_ATIME": "magic.compat.MAGIC_PRESERVE_ATIME",
    "ماجيك_كومبات_MAGIC_ديفيسيس": "magic.compat.MAGIC_DEVICES",
    "ماجيك_كومبات_MAGIC_سيملينك": "magic.compat.MAGIC_SYMLINK",
    "ماجيك_كومبات_MAGIC_كومبريس": "magic.compat.MAGIC_COMPRESS",
    "ماجيك_كومبات_MAGIC_كونتينوي": "magic.compat.MAGIC_CONTINUE",
    "ماجيك_كومبات_MIME": "magic.compat.MIME",
    "ماجيك_كومبات_MIME_TYPE": "magic.compat.MIME_TYPE",
    "ماجيك_كومبات_MIME_ينكودينج": "magic.compat.MIME_ENCODING",
    "ماجيك_كومبات_NONE": "magic.compat.NONE",
    "ماجيك_كومبات_NO_CHECK_CDF": "magic.compat.NO_CHECK_CDF",
    "ماجيك_كومبات_NO_CHECK_ELF": "magic.compat.NO_CHECK_ELF",
    "ماجيك_كومبات_NO_CHECK_SOFT": "magic.compat.NO_CHECK_SOFT",
    "ماجيك_كومبات_NO_CHECK_TAR": "magic.compat.NO_CHECK_TAR",
    "ماجيك_كومبات_NO_CHECK_TEXT": "magic.compat.NO_CHECK_TEXT",
    "ماجيك_كومبات_NO_CHECK_ابتيب": "magic.compat.NO_CHECK_APPTYPE",
    "ماجيك_كومبات_NO_CHECK_بويلتين": "magic.compat.NO_CHECK_BUILTIN",
    "ماجيك_كومبات_NO_CHECK_توكينس": "magic.compat.NO_CHECK_TOKENS",
    "ماجيك_كومبات_NO_CHECK_كومبريس": "magic.compat.NO_CHECK_COMPRESS",
    "ماجيك_كومبات_NO_CHECK_ينكودينج": "magic.compat.NO_CHECK_ENCODING",
    "ماجيك_كومبات_RAW": "magic.compat.RAW",
    "ماجيك_كومبات_RTLD_LOCAL": "magic.compat.RTLD_LOCAL",
    "ماجيك_كومبات_RTLD_جلوبال": "magic.compat.RTLD_GLOBAL",
    "ماجيك_كومبات_افتراضي_MODE": "magic.compat.DEFAULT_MODE",
    "ماجيك_كومبات_بريسيرف_ATIME": "magic.compat.PRESERVE_ATIME",
    "ماجيك_كومبات_ديفيسيس": "magic.compat.DEVICES",
    "ماجيك_كومبات_سيملينك": "magic.compat.SYMLINK",
    "ماجيك_كومبات_كومبريس": "magic.compat.COMPRESS",
    "ماجيك_كومبات_كونتينوي": "magic.compat.CONTINUE",
    "ماجيك_كومبريس": "magic.COMPRESS",
    "ماجيك_كونتينوي": "magic.CONTINUE",
}

IMPORT_MODULES = ['magic', 'magic.compat', 'magic.loader']
IMPORT_CHECK = r"(?<![\w.])(?:magic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_MAGIC_HELP = [
    "# python_magic - تحديد نوع الملف",
]

_PYTHON_MAGIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_magic_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_MAGIC_CONSTS:
        return PYTHON_MAGIC_CONSTS[word]
    if word in PYTHON_MAGIC_FUNCS:
        return PYTHON_MAGIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_MAGIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_MAGIC_TOKEN.sub(_python_magic_replace, text)
