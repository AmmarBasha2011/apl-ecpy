# مكتبة ecpy للغة APL

مكتبة ecpy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ecpy`.

## التثبيت

```
عمار مكتبة تحميل ecpy
```

أو من داخل مشروعك:

```apl
استورد ecpy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ecpy`، فلازم تكون متسطبة:

```
pip install ECPy
```

## الكلمات اللي بتضيفها

**65 عنصراً عربياً** (الدوال: 62، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يكبي_بورومين_بورومين` | `ecpy.borromean.Borromean` | دالة |
| `يكبي_بورومين_بورومين_سيجن` | `ecpy.borromean.Borromean.sign` | دالة |
| `يكبي_بورومين_بورومين_فيريفي` | `ecpy.borromean.Borromean.verify` | دالة |
| `يكبي_فورماتيرس_ديكود_سيج` | `ecpy.formatters.decode_sig` | دالة |
| `يكبي_فورماتيرس_قائمة_فورماتس` | `ecpy.formatters.list_formats` | دالة |
| `يكبي_فورماتيرس_ينكود_سيج` | `ecpy.formatters.encode_sig` | دالة |
| `يكبي_كورفيس_EC_بي_استثناء` | `ecpy.curves.ECPyException` | دالة |
| `يكبي_كورفيس_بوينت` | `ecpy.curves.Point` | دالة |
| `يكبي_كورفيس_بوينت_أضف` | `ecpy.curves.Point.add` | دالة |
| `يكبي_كورفيس_بوينت_ريكوفير` | `ecpy.curves.Point.recover` | دالة |
| `يكبي_كورفيس_بوينت_سوب` | `ecpy.curves.Point.sub` | دالة |
| `يكبي_كورفيس_بوينت_مول` | `ecpy.curves.Point.mul` | دالة |
| `يكبي_كورفيس_بوينت_نيج` | `ecpy.curves.Point.neg` | دالة |
| `يكبي_كورفيس_بوينت_يق` | `ecpy.curves.Point.eq` | دالة |
| `يكبي_كورفيس_بوينت_ينفينيتي` | `ecpy.curves.Point.infinity` | دالة |
| `يكبي_كورفيس_تويستيد_يدوارد_كورف` | `ecpy.curves.TwistedEdwardCurve` | دالة |
| `يكبي_كورفيس_تويستيد_يدوارد_كورف_ديكود_بوينت` | `ecpy.curves.TwistedEdwardCurve.decode_point` | دالة |
| `يكبي_كورفيس_تويستيد_يدوارد_كورف_ديكود_سكالار_25519` | `ecpy.curves.TwistedEdwardCurve.decode_scalar_25519` | دالة |
| `يكبي_كورفيس_تويستيد_يدوارد_كورف_كس_ريكوفير` | `ecpy.curves.TwistedEdwardCurve.x_recover` | دالة |
| `يكبي_كورفيس_تويستيد_يدوارد_كورف_هل_عند_كورف` | `ecpy.curves.TwistedEdwardCurve.is_on_curve` | دالة |
| `يكبي_كورفيس_تويستيد_يدوارد_كورف_ينكود_بوينت` | `ecpy.curves.TwistedEdwardCurve.encode_point` | دالة |
| `يكبي_كورفيس_تويستيد_يدوارد_كورف_ينكود_سكالار_25519` | `ecpy.curves.TwistedEdwardCurve.encode_scalar_25519` | دالة |
| `يكبي_كورفيس_كورف` | `ecpy.curves.Curve` | دالة |
| `يكبي_كورفيس_كورف_أضف_بوينت` | `ecpy.curves.Curve.add_point` | دالة |
| `يكبي_كورفيس_كورف_جلب_كورف` | `ecpy.curves.Curve.get_curve` | دالة |
| `يكبي_كورفيس_كورف_جلب_كورف_ناميس` | `ecpy.curves.Curve.get_curve_names` | دالة |
| `يكبي_كورفيس_كورف_ديكود_بوينت` | `ecpy.curves.Curve.decode_point` | دالة |
| `يكبي_كورفيس_كورف_سوب_بوينت` | `ecpy.curves.Curve.sub_point` | دالة |
| `يكبي_كورفيس_كورف_كس_ريكوفير` | `ecpy.curves.Curve.x_recover` | دالة |
| `يكبي_كورفيس_كورف_مول_بوينت` | `ecpy.curves.Curve.mul_point` | دالة |
| `يكبي_كورفيس_كورف_نيج_بوينت` | `ecpy.curves.Curve.neg_point` | دالة |
| `يكبي_كورفيس_كورف_هل_عند_كورف` | `ecpy.curves.Curve.is_on_curve` | دالة |
| `يكبي_كورفيس_كورف_ي_ريكوفير` | `ecpy.curves.Curve.y_recover` | دالة |
| `يكبي_كورفيس_كورف_ينكود_بوينت` | `ecpy.curves.Curve.encode_point` | دالة |
| `يكبي_كورفيس_مونتجوميري_كورف` | `ecpy.curves.MontgomeryCurve` | دالة |
| `يكبي_كورفيس_مونتجوميري_كورف_ديكود_بوينت` | `ecpy.curves.MontgomeryCurve.decode_point` | دالة |
| `يكبي_كورفيس_مونتجوميري_كورف_هل_عند_كورف` | `ecpy.curves.MontgomeryCurve.is_on_curve` | دالة |
| `يكبي_كورفيس_مونتجوميري_كورف_ي_ريكوفير` | `ecpy.curves.MontgomeryCurve.y_recover` | دالة |
| `يكبي_كورفيس_مونتجوميري_كورف_ينكود_بوينت` | `ecpy.curves.MontgomeryCurve.encode_point` | دالة |
| `يكبي_كورفيس_ويرستراس_كورف` | `ecpy.curves.WeierstrassCurve` | دالة |
| `يكبي_كورفيس_ويرستراس_كورف_ديكود_بوينت` | `ecpy.curves.WeierstrassCurve.decode_point` | دالة |
| `يكبي_كورفيس_ويرستراس_كورف_هل_عند_كورف` | `ecpy.curves.WeierstrassCurve.is_on_curve` | دالة |
| `يكبي_كورفيس_ويرستراس_كورف_ي_ريكوفير` | `ecpy.curves.WeierstrassCurve.y_recover` | دالة |
| `يكبي_كورفيس_ويرستراس_كورف_ينكود_بوينت` | `ecpy.curves.WeierstrassCurve.encode_point` | دالة |
| `يكبي_مفاتيح_EC_بريفات_مفتاح` | `ecpy.keys.ECPrivateKey` | دالة |
| `يكبي_مفاتيح_EC_بريفات_مفتاح_جلب_بوبليك_مفتاح` | `ecpy.keys.ECPrivateKey.get_public_key` | دالة |
| `يكبي_مفاتيح_EC_بوبليك_مفتاح` | `ecpy.keys.ECPublicKey` | دالة |
| `يكبي_يدسا_EDDSA` | `ecpy.eddsa.EDDSA` | دالة |
| `يكبي_يدسا_EDDSA_جلب_بوبليك_مفتاح` | `ecpy.eddsa.EDDSA.get_public_key` | دالة |
| `يكبي_يدسا_EDDSA_سيجن` | `ecpy.eddsa.EDDSA.sign` | دالة |
| `يكبي_يدسا_EDDSA_فيريفي` | `ecpy.eddsa.EDDSA.verify` | دالة |
| `يكبي_يكدسا_ECDSA` | `ecpy.ecdsa.ECDSA` | دالة |
| `يكبي_يكدسا_ECDSA_سيجن` | `ecpy.ecdsa.ECDSA.sign` | دالة |
| `يكبي_يكدسا_ECDSA_سيجن_رفك_6979` | `ecpy.ecdsa.ECDSA.sign_rfc6979` | دالة |
| `يكبي_يكدسا_ECDSA_سيجن_ك` | `ecpy.ecdsa.ECDSA.sign_k` | دالة |
| `يكبي_يكدسا_ECDSA_فيريفي` | `ecpy.ecdsa.ECDSA.verify` | دالة |
| `يكبي_يكراند_رند` | `ecpy.ecrand.rnd` | دالة |
| `يكبي_يكراند_رند_رفك_6979` | `ecpy.ecrand.rnd_rfc6979` | دالة |
| `يكبي_يكستشنور_EC_ستشنور` | `ecpy.ecschnorr.ECSchnorr` | دالة |
| `يكبي_يكستشنور_EC_ستشنور_سيجن` | `ecpy.ecschnorr.ECSchnorr.sign` | دالة |
| `يكبي_يكستشنور_EC_ستشنور_سيجن_ك` | `ecpy.ecschnorr.ECSchnorr.sign_k` | دالة |
| `يكبي_يكستشنور_EC_ستشنور_فيريفي` | `ecpy.ecschnorr.ECSchnorr.verify` | دالة |
| `يكبي_كورف_ديفس_تويستيديدوارد` | `ecpy.curve_defs.TWISTEDEDWARD` | ثابت |
| `يكبي_كورف_ديفس_مونتجوميري` | `ecpy.curve_defs.MONTGOMERY` | ثابت |
| `يكبي_كورف_ديفس_ويرستراس` | `ecpy.curve_defs.WEIERSTRASS` | ثابت |
