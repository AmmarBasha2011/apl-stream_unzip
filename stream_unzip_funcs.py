"""مولّد تلقائياً — مكتبة stream_unzip لـ APL.

مكتبة stream_unzip للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية stream_unzip، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STREAM_UNZIP_FUNCS = {
    "تدفق_فك_الضم_AES_128_نوت_الويد": "stream_unzip.AES128NotAllowed",
    "تدفق_فك_الضم_AES_192_نوت_الويد": "stream_unzip.AES192NotAllowed",
    "تدفق_فك_الضم_AES_256_نوت_الويد": "stream_unzip.AES256NotAllowed",
    "تدفق_فك_الضم_AES_نوت_الويد": "stream_unzip.AESNotAllowed",
    "تدفق_فك_الضم_AE_1_نوت_الويد": "stream_unzip.AE1NotAllowed",
    "تدفق_فك_الضم_AE_2_نوت_الويد": "stream_unzip.AE2NotAllowed",
    "تدفق_فك_الضم_BZ_2_خطأ": "stream_unzip.BZ2Error",
    "تدفق_فك_الضم_CRC_32_ينتيجريتي_خطأ": "stream_unzip.CRC32IntegrityError",
    "تدفق_فك_الضم_HMAC_ينتيجريتي_خطأ": "stream_unzip.HMACIntegrityError",
    "تدفق_فك_الضم_اسينك_تدفق_فك_الضم": "stream_unzip.async_stream_unzip",
    "تدفق_فك_الضم_اضمم_كريبتو_نوت_الويد": "stream_unzip.ZipCryptoNotAllowed",
    "تدفق_فك_الضم_باسورد_خطأ": "stream_unzip.PasswordError",
    "تدفق_فك_الضم_بيانات_خطأ": "stream_unzip.DataError",
    "تدفق_فك_الضم_تدفق_فك_الضم": "stream_unzip.stream_unzip",
    "تدفق_فك_الضم_ترونكاتيد_AES_يكسترا_خطأ": "stream_unzip.TruncatedAESExtraError",
    "تدفق_فك_الضم_ترونكاتيد_اضمم_64_يكسترا_خطأ": "stream_unzip.TruncatedZip64ExtraError",
    "تدفق_فك_الضم_ترونكاتيد_بيانات_خطأ": "stream_unzip.TruncatedDataError",
    "تدفق_فك_الضم_ترونكاتيد_يكسترا_خطأ": "stream_unzip.TruncatedExtraError",
    "تدفق_فك_الضم_حجم_ينتيجريتي_خطأ": "stream_unzip.SizeIntegrityError",
    "تدفق_فك_الضم_ديفلات_خطأ": "stream_unzip.DeflateError",
    "تدفق_فك_الضم_فك_الضم_خطأ": "stream_unzip.UnzipError",
    "تدفق_فك_الضم_فك_الضم_قيمة_خطأ": "stream_unzip.UnzipValueError",
    "تدفق_فك_الضم_كومبريسيد_حجم_ينتيجريتي_خطأ": "stream_unzip.CompressedSizeIntegrityError",
    "تدفق_فك_الضم_ملف_هل_نوت_ينكريبتيد": "stream_unzip.FileIsNotEncrypted",
    "تدفق_فك_الضم_ميسينج_AES_باسورد_خطأ": "stream_unzip.MissingAESPasswordError",
    "تدفق_فك_الضم_ميسينج_AES_يكسترا_خطأ": "stream_unzip.MissingAESExtraError",
    "تدفق_فك_الضم_ميسينج_اضمم_كريبتو_باسورد_خطأ": "stream_unzip.MissingZipCryptoPasswordError",
    "تدفق_فك_الضم_ميسينج_باسورد_خطأ": "stream_unzip.MissingPasswordError",
    "تدفق_فك_الضم_ميسينج_يكسترا_خطأ": "stream_unzip.MissingExtraError",
    "تدفق_فك_الضم_نوت_تدفق_ونزيبابل": "stream_unzip.NotStreamUnzippable",
    "تدفق_فك_الضم_ونسوبورتيد_أعلام_خطأ": "stream_unzip.UnsupportedFlagsError",
    "تدفق_فك_الضم_ونسوبورتيد_اضمم_64_خطأ": "stream_unzip.UnsupportedZip64Error",
    "تدفق_فك_الضم_ونسوبورتيد_فيتور_خطأ": "stream_unzip.UnsupportedFeatureError",
    "تدفق_فك_الضم_ونسوبورتيد_كومبريسيون_نوع_خطأ": "stream_unzip.UnsupportedCompressionTypeError",
    "تدفق_فك_الضم_ونفينيشيد_يتيراتيون_خطأ": "stream_unzip.UnfinishedIterationError",
    "تدفق_فك_الضم_ونكومبريس_خطأ": "stream_unzip.UncompressError",
    "تدفق_فك_الضم_ونكومبريسيد_حجم_ينتيجريتي_خطأ": "stream_unzip.UncompressedSizeIntegrityError",
    "تدفق_فك_الضم_ونيكسبيكتيد_سيجناتور_خطأ": "stream_unzip.UnexpectedSignatureError",
    "تدفق_فك_الضم_ينتيجريتي_خطأ": "stream_unzip.IntegrityError",
    "تدفق_فك_الضم_ينفاليد_AES_مفتاح_طول_خطأ": "stream_unzip.InvalidAESKeyLengthError",
    "تدفق_فك_الضم_ينفاليد_وبيراتيون_خطأ": "stream_unzip.InvalidOperationError",
    "تدفق_فك_الضم_ينفاليد_يكسترا_خطأ": "stream_unzip.InvalidExtraError",
    "تدفق_فك_الضم_ينكريبتيون_ميتشانيسم_نوت_الويد": "stream_unzip.EncryptionMechanismNotAllowed",
    "تدفق_فك_الضم_ينكوريكت_AES_باسورد_خطأ": "stream_unzip.IncorrectAESPasswordError",
    "تدفق_فك_الضم_ينكوريكت_اضمم_كريبتو_باسورد_خطأ": "stream_unzip.IncorrectZipCryptoPasswordError",
    "تدفق_فك_الضم_ينكوريكت_باسورد_خطأ": "stream_unzip.IncorrectPasswordError",
}

STREAM_UNZIP_CONSTS = {
}

IMPORT_MODULES = ['stream_unzip']
IMPORT_CHECK = r"(?<![\w.])(?:stream_unzip)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STREAM_UNZIP_HELP = [
    "# stream_unzip - مكتبة stream_unzip للغة APL",
]

_STREAM_UNZIP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _stream_unzip_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STREAM_UNZIP_CONSTS:
        return STREAM_UNZIP_CONSTS[word]
    if word in STREAM_UNZIP_FUNCS:
        return STREAM_UNZIP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STREAM_UNZIP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STREAM_UNZIP_TOKEN.sub(_stream_unzip_replace, text)
