# مكتبة python_magic للغة APL

تحديد نوع الملف. كلمات عربية للغة APL تلف حزمة Python الحقيقية `magic`.

## التثبيت

```
عمار مكتبة تحميل python_magic
```

أو من داخل مشروعك:

```apl
استورد magic
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `magic`، فلازم تكون متسطبة:

```
pip install python-magic
```

## الكلمات اللي بتضيفها

**154 عنصراً عربياً** (الدوال: 41، الثوابت: 113).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ماجيك_فروم_بوفير` | `magic.from_buffer` | دالة |
| `ماجيك_فروم_ديسكريبتور` | `magic.from_descriptor` | دالة |
| `ماجيك_فروم_ملف` | `magic.from_file` | دالة |
| `ماجيك_فيرسيون` | `magic.version` | دالة |
| `ماجيك_كومبات_افتح` | `magic.compat.open` | دالة |
| `ماجيك_كومبات_ديتيكت_فروم_فوبج` | `magic.compat.detect_from_fobj` | دالة |
| `ماجيك_كومبات_ديتيكت_فروم_فيلينام` | `magic.compat.detect_from_filename` | دالة |
| `ماجيك_كومبات_ديتيكت_فروم_كونتينت` | `magic.compat.detect_from_content` | دالة |
| `ماجيك_كومبات_ماجيك` | `magic.compat.Magic` | دالة |
| `ماجيك_كومبات_ماجيك_أغلق` | `magic.compat.Magic.close` | دالة |
| `ماجيك_كومبات_ماجيك_بوفير` | `magic.compat.Magic.buffer` | دالة |
| `ماجيك_كومبات_ماجيك_تشيك` | `magic.compat.Magic.check` | دالة |
| `ماجيك_كومبات_ماجيك_حمّل` | `magic.compat.Magic.load` | دالة |
| `ماجيك_كومبات_ماجيك_خطأ` | `magic.compat.Magic.error` | دالة |
| `ماجيك_كومبات_ماجيك_ديسكريبتور` | `magic.compat.Magic.descriptor` | دالة |
| `ماجيك_كومبات_ماجيك_سيتفلاجس` | `magic.compat.Magic.setflags` | دالة |
| `ماجيك_كومبات_ماجيك_ضبط` | `magic.compat.magic_set` | دالة |
| `ماجيك_كومبات_ماجيك_قائمة` | `magic.compat.Magic.list` | دالة |
| `ماجيك_كومبات_ماجيك_كومبيل` | `magic.compat.Magic.compile` | دالة |
| `ماجيك_كومبات_ماجيك_ملف` | `magic.compat.Magic.file` | دالة |
| `ماجيك_كومبات_ماجيك_يرنو` | `magic.compat.Magic.errno` | دالة |
| `ماجيك_كومبات_ملف_ماجيك` | `magic.compat.FileMagic` | دالة |
| `ماجيك_كويرك_فيلينام` | `magic.coerce_filename` | دالة |
| `ماجيك_لودير_حمّل_ليب` | `magic.loader.load_lib` | دالة |
| `ماجيك_ماجيك` | `magic.Magic` | دالة |
| `ماجيك_ماجيك_استثناء` | `magic.MagicException` | دالة |
| `ماجيك_ماجيك_بوفير` | `magic.magic_buffer` | دالة |
| `ماجيك_ماجيك_جيتبارام` | `magic.Magic.getparam` | دالة |
| `ماجيك_ماجيك_جيتبارام_2` | `magic.magic_getparam` | دالة |
| `ماجيك_ماجيك_حمّل` | `magic.magic_load` | دالة |
| `ماجيك_ماجيك_ديسكريبتور` | `magic.magic_descriptor` | دالة |
| `ماجيك_ماجيك_سيتبارام` | `magic.Magic.setparam` | دالة |
| `ماجيك_ماجيك_سيتبارام_2` | `magic.magic_setparam` | دالة |
| `ماجيك_ماجيك_فروم_بوفير` | `magic.Magic.from_buffer` | دالة |
| `ماجيك_ماجيك_فروم_ديسكريبتور` | `magic.Magic.from_descriptor` | دالة |
| `ماجيك_ماجيك_فروم_ملف` | `magic.Magic.from_file` | دالة |
| `ماجيك_ماجيك_ملف` | `magic.magic_file` | دالة |
| `ماجيك_ميب_ديكود` | `magic.maybe_decode` | دالة |
| `ماجيك_ونباث` | `magic.unpath` | دالة |
| `ماجيك_يرورتشيك_نول` | `magic.errorcheck_null` | دالة |
| `ماجيك_يرورتشيك_نيجاتيف_واحد` | `magic.errorcheck_negative_one` | دالة |
| `ماجيك_APPLE` | `magic.APPLE` | ثابت |
| `ماجيك_CHECK` | `magic.CHECK` | ثابت |
| `ماجيك_DEBUG` | `magic.DEBUG` | ثابت |
| `ماجيك_ERROR` | `magic.ERROR` | ثابت |
| `ماجيك_MAGIC_APPLE` | `magic.MAGIC_APPLE` | ثابت |
| `ماجيك_MAGIC_CHECK` | `magic.MAGIC_CHECK` | ثابت |
| `ماجيك_MAGIC_DEBUG` | `magic.MAGIC_DEBUG` | ثابت |
| `ماجيك_MAGIC_ERROR` | `magic.MAGIC_ERROR` | ثابت |
| `ماجيك_MAGIC_MIME` | `magic.MAGIC_MIME` | ثابت |
| `ماجيك_MAGIC_MIME_TYPE` | `magic.MAGIC_MIME_TYPE` | ثابت |
| `ماجيك_MAGIC_MIME_ينكودينج` | `magic.MAGIC_MIME_ENCODING` | ثابت |
| `ماجيك_MAGIC_NONE` | `magic.MAGIC_NONE` | ثابت |
| `ماجيك_MAGIC_NO_CHECK_ASCII` | `magic.MAGIC_NO_CHECK_ASCII` | ثابت |
| `ماجيك_MAGIC_NO_CHECK_CDF` | `magic.MAGIC_NO_CHECK_CDF` | ثابت |
| `ماجيك_MAGIC_NO_CHECK_ELF` | `magic.MAGIC_NO_CHECK_ELF` | ثابت |
| `ماجيك_MAGIC_NO_CHECK_SOFT` | `magic.MAGIC_NO_CHECK_SOFT` | ثابت |
| `ماجيك_MAGIC_NO_CHECK_TAR` | `magic.MAGIC_NO_CHECK_TAR` | ثابت |
| `ماجيك_MAGIC_NO_CHECK_TEXT` | `magic.MAGIC_NO_CHECK_TEXT` | ثابت |
| `ماجيك_MAGIC_NO_CHECK_TROFF` | `magic.MAGIC_NO_CHECK_TROFF` | ثابت |
| `ماجيك_MAGIC_NO_CHECK_ابتيب` | `magic.MAGIC_NO_CHECK_APPTYPE` | ثابت |
| `ماجيك_MAGIC_NO_CHECK_بويلتين` | `magic.MAGIC_NO_CHECK_BUILTIN` | ثابت |
| `ماجيك_MAGIC_NO_CHECK_توكينس` | `magic.MAGIC_NO_CHECK_TOKENS` | ثابت |
| `ماجيك_MAGIC_NO_CHECK_فورتران` | `magic.MAGIC_NO_CHECK_FORTRAN` | ثابت |
| `ماجيك_MAGIC_NO_CHECK_كومبريس` | `magic.MAGIC_NO_CHECK_COMPRESS` | ثابت |
| `ماجيك_MAGIC_NO_CHECK_ينكودينج` | `magic.MAGIC_NO_CHECK_ENCODING` | ثابت |
| `ماجيك_MAGIC_PARAM_BYTES_MAX` | `magic.MAGIC_PARAM_BYTES_MAX` | ثابت |
| `ماجيك_MAGIC_PARAM_ELF_NOTES_MAX` | `magic.MAGIC_PARAM_ELF_NOTES_MAX` | ثابت |
| `ماجيك_MAGIC_PARAM_ELF_PHNUM_MAX` | `magic.MAGIC_PARAM_ELF_PHNUM_MAX` | ثابت |
| `ماجيك_MAGIC_PARAM_ELF_SHNUM_MAX` | `magic.MAGIC_PARAM_ELF_SHNUM_MAX` | ثابت |
| `ماجيك_MAGIC_PARAM_INDIR_MAX` | `magic.MAGIC_PARAM_INDIR_MAX` | ثابت |
| `ماجيك_MAGIC_PARAM_NAME_MAX` | `magic.MAGIC_PARAM_NAME_MAX` | ثابت |
| `ماجيك_MAGIC_PARAM_REGEX_MAX` | `magic.MAGIC_PARAM_REGEX_MAX` | ثابت |
| `ماجيك_MAGIC_RAW` | `magic.MAGIC_RAW` | ثابت |
| `ماجيك_MAGIC_بريسيرف_ATIME` | `magic.MAGIC_PRESERVE_ATIME` | ثابت |
| `ماجيك_MAGIC_ديفيسيس` | `magic.MAGIC_DEVICES` | ثابت |
| `ماجيك_MAGIC_سيملينك` | `magic.MAGIC_SYMLINK` | ثابت |
| `ماجيك_MAGIC_كومبريس` | `magic.MAGIC_COMPRESS` | ثابت |
| `ماجيك_MAGIC_كونتينوي` | `magic.MAGIC_CONTINUE` | ثابت |
| `ماجيك_MAGIC_يكستينسيون` | `magic.MAGIC_EXTENSION` | ثابت |
| `ماجيك_MIME` | `magic.MIME` | ثابت |
| `ماجيك_MIME_TYPE` | `magic.MIME_TYPE` | ثابت |
| `ماجيك_MIME_ينكودينج` | `magic.MIME_ENCODING` | ثابت |
| `ماجيك_NONE` | `magic.NONE` | ثابت |
| `ماجيك_NO_CHECK_CDF` | `magic.NO_CHECK_CDF` | ثابت |
| `ماجيك_NO_CHECK_ELF` | `magic.NO_CHECK_ELF` | ثابت |
| `ماجيك_NO_CHECK_SOFT` | `magic.NO_CHECK_SOFT` | ثابت |
| `ماجيك_NO_CHECK_TAR` | `magic.NO_CHECK_TAR` | ثابت |
| `ماجيك_NO_CHECK_TEXT` | `magic.NO_CHECK_TEXT` | ثابت |
| `ماجيك_NO_CHECK_ابتيب` | `magic.NO_CHECK_APPTYPE` | ثابت |
| `ماجيك_NO_CHECK_بويلتين` | `magic.NO_CHECK_BUILTIN` | ثابت |
| `ماجيك_NO_CHECK_توكينس` | `magic.NO_CHECK_TOKENS` | ثابت |
| `ماجيك_NO_CHECK_كومبريس` | `magic.NO_CHECK_COMPRESS` | ثابت |
| `ماجيك_NO_CHECK_ينكودينج` | `magic.NO_CHECK_ENCODING` | ثابت |
| `ماجيك_RAW` | `magic.RAW` | ثابت |
| `ماجيك_RTLD_LOCAL` | `magic.RTLD_LOCAL` | ثابت |
| `ماجيك_RTLD_جلوبال` | `magic.RTLD_GLOBAL` | ثابت |
| `ماجيك_افتراضي_MODE` | `magic.DEFAULT_MODE` | ثابت |
| `ماجيك_بريسيرف_ATIME` | `magic.PRESERVE_ATIME` | ثابت |
| `ماجيك_ديفيسيس` | `magic.DEVICES` | ثابت |
| `ماجيك_سيملينك` | `magic.SYMLINK` | ثابت |
| `ماجيك_كومبات_APPLE` | `magic.compat.APPLE` | ثابت |
| `ماجيك_كومبات_CHECK` | `magic.compat.CHECK` | ثابت |
| `ماجيك_كومبات_DEBUG` | `magic.compat.DEBUG` | ثابت |
| `ماجيك_كومبات_ERROR` | `magic.compat.ERROR` | ثابت |
| `ماجيك_كومبات_MAGIC_APPLE` | `magic.compat.MAGIC_APPLE` | ثابت |
| `ماجيك_كومبات_MAGIC_CHECK` | `magic.compat.MAGIC_CHECK` | ثابت |
| `ماجيك_كومبات_MAGIC_DEBUG` | `magic.compat.MAGIC_DEBUG` | ثابت |
| `ماجيك_كومبات_MAGIC_ERROR` | `magic.compat.MAGIC_ERROR` | ثابت |
| `ماجيك_كومبات_MAGIC_MIME` | `magic.compat.MAGIC_MIME` | ثابت |
| `ماجيك_كومبات_MAGIC_MIME_TYPE` | `magic.compat.MAGIC_MIME_TYPE` | ثابت |
| `ماجيك_كومبات_MAGIC_MIME_ينكودينج` | `magic.compat.MAGIC_MIME_ENCODING` | ثابت |
| `ماجيك_كومبات_MAGIC_NONE` | `magic.compat.MAGIC_NONE` | ثابت |
| `ماجيك_كومبات_MAGIC_NO_CHECK_CDF` | `magic.compat.MAGIC_NO_CHECK_CDF` | ثابت |
| `ماجيك_كومبات_MAGIC_NO_CHECK_ELF` | `magic.compat.MAGIC_NO_CHECK_ELF` | ثابت |
| `ماجيك_كومبات_MAGIC_NO_CHECK_SOFT` | `magic.compat.MAGIC_NO_CHECK_SOFT` | ثابت |
| `ماجيك_كومبات_MAGIC_NO_CHECK_TAR` | `magic.compat.MAGIC_NO_CHECK_TAR` | ثابت |
| `ماجيك_كومبات_MAGIC_NO_CHECK_TEXT` | `magic.compat.MAGIC_NO_CHECK_TEXT` | ثابت |
| `ماجيك_كومبات_MAGIC_NO_CHECK_ابتيب` | `magic.compat.MAGIC_NO_CHECK_APPTYPE` | ثابت |
| `ماجيك_كومبات_MAGIC_NO_CHECK_بويلتين` | `magic.compat.MAGIC_NO_CHECK_BUILTIN` | ثابت |
| `ماجيك_كومبات_MAGIC_NO_CHECK_توكينس` | `magic.compat.MAGIC_NO_CHECK_TOKENS` | ثابت |
| `ماجيك_كومبات_MAGIC_NO_CHECK_كومبريس` | `magic.compat.MAGIC_NO_CHECK_COMPRESS` | ثابت |
| `ماجيك_كومبات_MAGIC_NO_CHECK_ينكودينج` | `magic.compat.MAGIC_NO_CHECK_ENCODING` | ثابت |
| `ماجيك_كومبات_MAGIC_RAW` | `magic.compat.MAGIC_RAW` | ثابت |
| `ماجيك_كومبات_MAGIC_بريسيرف_ATIME` | `magic.compat.MAGIC_PRESERVE_ATIME` | ثابت |
| `ماجيك_كومبات_MAGIC_ديفيسيس` | `magic.compat.MAGIC_DEVICES` | ثابت |
| `ماجيك_كومبات_MAGIC_سيملينك` | `magic.compat.MAGIC_SYMLINK` | ثابت |
| `ماجيك_كومبات_MAGIC_كومبريس` | `magic.compat.MAGIC_COMPRESS` | ثابت |
| `ماجيك_كومبات_MAGIC_كونتينوي` | `magic.compat.MAGIC_CONTINUE` | ثابت |
| `ماجيك_كومبات_MIME` | `magic.compat.MIME` | ثابت |
| `ماجيك_كومبات_MIME_TYPE` | `magic.compat.MIME_TYPE` | ثابت |
| `ماجيك_كومبات_MIME_ينكودينج` | `magic.compat.MIME_ENCODING` | ثابت |
| `ماجيك_كومبات_NONE` | `magic.compat.NONE` | ثابت |
| `ماجيك_كومبات_NO_CHECK_CDF` | `magic.compat.NO_CHECK_CDF` | ثابت |
| `ماجيك_كومبات_NO_CHECK_ELF` | `magic.compat.NO_CHECK_ELF` | ثابت |
| `ماجيك_كومبات_NO_CHECK_SOFT` | `magic.compat.NO_CHECK_SOFT` | ثابت |
| `ماجيك_كومبات_NO_CHECK_TAR` | `magic.compat.NO_CHECK_TAR` | ثابت |
| `ماجيك_كومبات_NO_CHECK_TEXT` | `magic.compat.NO_CHECK_TEXT` | ثابت |
| `ماجيك_كومبات_NO_CHECK_ابتيب` | `magic.compat.NO_CHECK_APPTYPE` | ثابت |
| `ماجيك_كومبات_NO_CHECK_بويلتين` | `magic.compat.NO_CHECK_BUILTIN` | ثابت |
| `ماجيك_كومبات_NO_CHECK_توكينس` | `magic.compat.NO_CHECK_TOKENS` | ثابت |
| `ماجيك_كومبات_NO_CHECK_كومبريس` | `magic.compat.NO_CHECK_COMPRESS` | ثابت |
| `ماجيك_كومبات_NO_CHECK_ينكودينج` | `magic.compat.NO_CHECK_ENCODING` | ثابت |
| `ماجيك_كومبات_RAW` | `magic.compat.RAW` | ثابت |
| `ماجيك_كومبات_RTLD_LOCAL` | `magic.compat.RTLD_LOCAL` | ثابت |
| `ماجيك_كومبات_RTLD_جلوبال` | `magic.compat.RTLD_GLOBAL` | ثابت |
| `ماجيك_كومبات_افتراضي_MODE` | `magic.compat.DEFAULT_MODE` | ثابت |
| `ماجيك_كومبات_بريسيرف_ATIME` | `magic.compat.PRESERVE_ATIME` | ثابت |
| `ماجيك_كومبات_ديفيسيس` | `magic.compat.DEVICES` | ثابت |
| `ماجيك_كومبات_سيملينك` | `magic.compat.SYMLINK` | ثابت |
| `ماجيك_كومبات_كومبريس` | `magic.compat.COMPRESS` | ثابت |
| `ماجيك_كومبات_كونتينوي` | `magic.compat.CONTINUE` | ثابت |
| `ماجيك_كومبريس` | `magic.COMPRESS` | ثابت |
| `ماجيك_كونتينوي` | `magic.CONTINUE` | ثابت |
