"""مولّد تلقائياً — مكتبة pyfcm لـ APL.

مكتبة pyfcm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyfcm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYFCM_FUNCS = {
    "بيفكم_اسينك_فكم_سيند_ريكويست": "pyfcm.async_fcm.send_request",
    "بيفكم_اسينك_فكم_فيتش_تاسكس": "pyfcm.async_fcm.fetch_tasks",
    "بيفكم_باسيبي_أساس_API": "pyfcm.baseapi.BaseAPI",
    "بيفكم_باسيبي_أساس_API_بارس_بيلود": "pyfcm.baseapi.BaseAPI.parse_payload",
    "بيفكم_باسيبي_أساس_API_بارس_ريسبونس": "pyfcm.baseapi.BaseAPI.parse_response",
    "بيفكم_باسيبي_أساس_API_جسون_دومبس": "pyfcm.baseapi.BaseAPI.json_dumps",
    "بيفكم_باسيبي_أساس_API_ريكويست_هيديرس": "pyfcm.baseapi.BaseAPI.request_headers",
    "بيفكم_باسيبي_أساس_API_سيند_اسينك_ريكويست": "pyfcm.baseapi.BaseAPI.send_async_request",
    "بيفكم_باسيبي_أساس_API_سيند_ريكويست": "pyfcm.baseapi.BaseAPI.send_request",
    "بيفكم_فكم_FCM_نوتيفيكاتيون": "pyfcm.fcm.FCMNotification",
    "بيفكم_فكم_FCM_نوتيفيكاتيون_اسينك_نوتيفي_مولتيبل_ديفيسيس": "pyfcm.fcm.FCMNotification.async_notify_multiple_devices",
    "بيفكم_فكم_FCM_نوتيفيكاتيون_نوتيفي": "pyfcm.fcm.FCMNotification.notify",
    "بيفكم_يرورس_FCM_خطأ": "pyfcm.errors.FCMError",
    "بيفكم_يرورس_FCM_سيرفير_خطأ": "pyfcm.errors.FCMServerError",
    "بيفكم_يرورس_FCM_سيندير_يد_ميسماتش_خطأ": "pyfcm.errors.FCMSenderIdMismatchError",
    "بيفكم_يرورس_FCM_نوت_ريجيستيريد_خطأ": "pyfcm.errors.FCMNotRegisteredError",
    "بيفكم_يرورس_إعادة_محاولة_بعد_استثناء": "pyfcm.errors.RetryAfterException",
    "بيفكم_يرورس_اوثينتيكاتيون_خطأ": "pyfcm.errors.AuthenticationError",
    "بيفكم_يرورس_ينتيرنال_باكاج_خطأ": "pyfcm.errors.InternalPackageError",
    "بيفكم_يرورس_ينفاليد_بيانات_خطأ": "pyfcm.errors.InvalidDataError",
}

PYFCM_CONSTS = {
    "بيفكم_باسيبي_أساس_API_FCM_END_POINT_BASE": "pyfcm.baseapi.BaseAPI.FCM_END_POINT_BASE",
}

IMPORT_MODULES = ['pyfcm', 'pyfcm.async_fcm', 'pyfcm.baseapi', 'pyfcm.errors', 'pyfcm.fcm']
IMPORT_CHECK = r"(?<![\w.])(?:pyfcm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYFCM_HELP = [
    "# pyfcm - مكتبة pyfcm للغة APL",
]

_PYFCM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyfcm_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYFCM_CONSTS:
        return PYFCM_CONSTS[word]
    if word in PYFCM_FUNCS:
        return PYFCM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYFCM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYFCM_TOKEN.sub(_pyfcm_replace, text)
