Last updated: 2026-12-05

# مكتبة pyfcm للغة APL

مكتبة pyfcm للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyfcm`.

## التثبيت

```
عمار مكتبة تحميل pyfcm
```

أو من داخل مشروعك:

```apl
استورد pyfcm
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyfcm`، فلازم تكون متسطبة:

```
pip install pyfcm
```

## الكلمات اللي بتضيفها

**21 عنصراً عربياً** (الدوال: 20، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيفكم_اسينك_فكم_سيند_ريكويست` | `pyfcm.async_fcm.send_request` | دالة |
| `بيفكم_اسينك_فكم_فيتش_تاسكس` | `pyfcm.async_fcm.fetch_tasks` | دالة |
| `بيفكم_باسيبي_أساس_API` | `pyfcm.baseapi.BaseAPI` | دالة |
| `بيفكم_باسيبي_أساس_API_بارس_بيلود` | `pyfcm.baseapi.BaseAPI.parse_payload` | دالة |
| `بيفكم_باسيبي_أساس_API_بارس_ريسبونس` | `pyfcm.baseapi.BaseAPI.parse_response` | دالة |
| `بيفكم_باسيبي_أساس_API_جسون_دومبس` | `pyfcm.baseapi.BaseAPI.json_dumps` | دالة |
| `بيفكم_باسيبي_أساس_API_ريكويست_هيديرس` | `pyfcm.baseapi.BaseAPI.request_headers` | دالة |
| `بيفكم_باسيبي_أساس_API_سيند_اسينك_ريكويست` | `pyfcm.baseapi.BaseAPI.send_async_request` | دالة |
| `بيفكم_باسيبي_أساس_API_سيند_ريكويست` | `pyfcm.baseapi.BaseAPI.send_request` | دالة |
| `بيفكم_فكم_FCM_نوتيفيكاتيون` | `pyfcm.fcm.FCMNotification` | دالة |
| `بيفكم_فكم_FCM_نوتيفيكاتيون_اسينك_نوتيفي_مولتيبل_ديفيسيس` | `pyfcm.fcm.FCMNotification.async_notify_multiple_devices` | دالة |
| `بيفكم_فكم_FCM_نوتيفيكاتيون_نوتيفي` | `pyfcm.fcm.FCMNotification.notify` | دالة |
| `بيفكم_يرورس_FCM_خطأ` | `pyfcm.errors.FCMError` | دالة |
| `بيفكم_يرورس_FCM_سيرفير_خطأ` | `pyfcm.errors.FCMServerError` | دالة |
| `بيفكم_يرورس_FCM_سيندير_يد_ميسماتش_خطأ` | `pyfcm.errors.FCMSenderIdMismatchError` | دالة |
| `بيفكم_يرورس_FCM_نوت_ريجيستيريد_خطأ` | `pyfcm.errors.FCMNotRegisteredError` | دالة |
| `بيفكم_يرورس_إعادة_محاولة_بعد_استثناء` | `pyfcm.errors.RetryAfterException` | دالة |
| `بيفكم_يرورس_اوثينتيكاتيون_خطأ` | `pyfcm.errors.AuthenticationError` | دالة |
| `بيفكم_يرورس_ينتيرنال_باكاج_خطأ` | `pyfcm.errors.InternalPackageError` | دالة |
| `بيفكم_يرورس_ينفاليد_بيانات_خطأ` | `pyfcm.errors.InvalidDataError` | دالة |
| `بيفكم_باسيبي_أساس_API_FCM_END_POINT_BASE` | `pyfcm.baseapi.BaseAPI.FCM_END_POINT_BASE` | ثابت |
