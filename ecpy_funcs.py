"""مولّد تلقائياً — مكتبة ecpy لـ APL.

مكتبة ecpy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ecpy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ECPY_FUNCS = {
    "يكبي_بورومين_بورومين": "ecpy.borromean.Borromean",
    "يكبي_بورومين_بورومين_سيجن": "ecpy.borromean.Borromean.sign",
    "يكبي_بورومين_بورومين_فيريفي": "ecpy.borromean.Borromean.verify",
    "يكبي_فورماتيرس_ديكود_سيج": "ecpy.formatters.decode_sig",
    "يكبي_فورماتيرس_قائمة_فورماتس": "ecpy.formatters.list_formats",
    "يكبي_فورماتيرس_ينكود_سيج": "ecpy.formatters.encode_sig",
    "يكبي_كورفيس_EC_بي_استثناء": "ecpy.curves.ECPyException",
    "يكبي_كورفيس_بوينت": "ecpy.curves.Point",
    "يكبي_كورفيس_بوينت_أضف": "ecpy.curves.Point.add",
    "يكبي_كورفيس_بوينت_ريكوفير": "ecpy.curves.Point.recover",
    "يكبي_كورفيس_بوينت_سوب": "ecpy.curves.Point.sub",
    "يكبي_كورفيس_بوينت_مول": "ecpy.curves.Point.mul",
    "يكبي_كورفيس_بوينت_نيج": "ecpy.curves.Point.neg",
    "يكبي_كورفيس_بوينت_يق": "ecpy.curves.Point.eq",
    "يكبي_كورفيس_بوينت_ينفينيتي": "ecpy.curves.Point.infinity",
    "يكبي_كورفيس_تويستيد_يدوارد_كورف": "ecpy.curves.TwistedEdwardCurve",
    "يكبي_كورفيس_تويستيد_يدوارد_كورف_ديكود_بوينت": "ecpy.curves.TwistedEdwardCurve.decode_point",
    "يكبي_كورفيس_تويستيد_يدوارد_كورف_ديكود_سكالار_25519": "ecpy.curves.TwistedEdwardCurve.decode_scalar_25519",
    "يكبي_كورفيس_تويستيد_يدوارد_كورف_كس_ريكوفير": "ecpy.curves.TwistedEdwardCurve.x_recover",
    "يكبي_كورفيس_تويستيد_يدوارد_كورف_هل_عند_كورف": "ecpy.curves.TwistedEdwardCurve.is_on_curve",
    "يكبي_كورفيس_تويستيد_يدوارد_كورف_ينكود_بوينت": "ecpy.curves.TwistedEdwardCurve.encode_point",
    "يكبي_كورفيس_تويستيد_يدوارد_كورف_ينكود_سكالار_25519": "ecpy.curves.TwistedEdwardCurve.encode_scalar_25519",
    "يكبي_كورفيس_كورف": "ecpy.curves.Curve",
    "يكبي_كورفيس_كورف_أضف_بوينت": "ecpy.curves.Curve.add_point",
    "يكبي_كورفيس_كورف_جلب_كورف": "ecpy.curves.Curve.get_curve",
    "يكبي_كورفيس_كورف_جلب_كورف_ناميس": "ecpy.curves.Curve.get_curve_names",
    "يكبي_كورفيس_كورف_ديكود_بوينت": "ecpy.curves.Curve.decode_point",
    "يكبي_كورفيس_كورف_سوب_بوينت": "ecpy.curves.Curve.sub_point",
    "يكبي_كورفيس_كورف_كس_ريكوفير": "ecpy.curves.Curve.x_recover",
    "يكبي_كورفيس_كورف_مول_بوينت": "ecpy.curves.Curve.mul_point",
    "يكبي_كورفيس_كورف_نيج_بوينت": "ecpy.curves.Curve.neg_point",
    "يكبي_كورفيس_كورف_هل_عند_كورف": "ecpy.curves.Curve.is_on_curve",
    "يكبي_كورفيس_كورف_ي_ريكوفير": "ecpy.curves.Curve.y_recover",
    "يكبي_كورفيس_كورف_ينكود_بوينت": "ecpy.curves.Curve.encode_point",
    "يكبي_كورفيس_مونتجوميري_كورف": "ecpy.curves.MontgomeryCurve",
    "يكبي_كورفيس_مونتجوميري_كورف_ديكود_بوينت": "ecpy.curves.MontgomeryCurve.decode_point",
    "يكبي_كورفيس_مونتجوميري_كورف_هل_عند_كورف": "ecpy.curves.MontgomeryCurve.is_on_curve",
    "يكبي_كورفيس_مونتجوميري_كورف_ي_ريكوفير": "ecpy.curves.MontgomeryCurve.y_recover",
    "يكبي_كورفيس_مونتجوميري_كورف_ينكود_بوينت": "ecpy.curves.MontgomeryCurve.encode_point",
    "يكبي_كورفيس_ويرستراس_كورف": "ecpy.curves.WeierstrassCurve",
    "يكبي_كورفيس_ويرستراس_كورف_ديكود_بوينت": "ecpy.curves.WeierstrassCurve.decode_point",
    "يكبي_كورفيس_ويرستراس_كورف_هل_عند_كورف": "ecpy.curves.WeierstrassCurve.is_on_curve",
    "يكبي_كورفيس_ويرستراس_كورف_ي_ريكوفير": "ecpy.curves.WeierstrassCurve.y_recover",
    "يكبي_كورفيس_ويرستراس_كورف_ينكود_بوينت": "ecpy.curves.WeierstrassCurve.encode_point",
    "يكبي_مفاتيح_EC_بريفات_مفتاح": "ecpy.keys.ECPrivateKey",
    "يكبي_مفاتيح_EC_بريفات_مفتاح_جلب_بوبليك_مفتاح": "ecpy.keys.ECPrivateKey.get_public_key",
    "يكبي_مفاتيح_EC_بوبليك_مفتاح": "ecpy.keys.ECPublicKey",
    "يكبي_يدسا_EDDSA": "ecpy.eddsa.EDDSA",
    "يكبي_يدسا_EDDSA_جلب_بوبليك_مفتاح": "ecpy.eddsa.EDDSA.get_public_key",
    "يكبي_يدسا_EDDSA_سيجن": "ecpy.eddsa.EDDSA.sign",
    "يكبي_يدسا_EDDSA_فيريفي": "ecpy.eddsa.EDDSA.verify",
    "يكبي_يكدسا_ECDSA": "ecpy.ecdsa.ECDSA",
    "يكبي_يكدسا_ECDSA_سيجن": "ecpy.ecdsa.ECDSA.sign",
    "يكبي_يكدسا_ECDSA_سيجن_رفك_6979": "ecpy.ecdsa.ECDSA.sign_rfc6979",
    "يكبي_يكدسا_ECDSA_سيجن_ك": "ecpy.ecdsa.ECDSA.sign_k",
    "يكبي_يكدسا_ECDSA_فيريفي": "ecpy.ecdsa.ECDSA.verify",
    "يكبي_يكراند_رند": "ecpy.ecrand.rnd",
    "يكبي_يكراند_رند_رفك_6979": "ecpy.ecrand.rnd_rfc6979",
    "يكبي_يكستشنور_EC_ستشنور": "ecpy.ecschnorr.ECSchnorr",
    "يكبي_يكستشنور_EC_ستشنور_سيجن": "ecpy.ecschnorr.ECSchnorr.sign",
    "يكبي_يكستشنور_EC_ستشنور_سيجن_ك": "ecpy.ecschnorr.ECSchnorr.sign_k",
    "يكبي_يكستشنور_EC_ستشنور_فيريفي": "ecpy.ecschnorr.ECSchnorr.verify",
}

ECPY_CONSTS = {
    "يكبي_كورف_ديفس_تويستيديدوارد": "ecpy.curve_defs.TWISTEDEDWARD",
    "يكبي_كورف_ديفس_مونتجوميري": "ecpy.curve_defs.MONTGOMERY",
    "يكبي_كورف_ديفس_ويرستراس": "ecpy.curve_defs.WEIERSTRASS",
}

IMPORT_MODULES = ['ecpy', 'ecpy.borromean', 'ecpy.curve_defs', 'ecpy.curves', 'ecpy.ecdsa', 'ecpy.ecrand', 'ecpy.ecschnorr', 'ecpy.eddsa', 'ecpy.formatters', 'ecpy.keys']
IMPORT_CHECK = r"(?<![\w.])(?:ecpy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ECPY_HELP = [
    "# ecpy - مكتبة ecpy للغة APL",
]

_ECPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ecpy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ECPY_CONSTS:
        return ECPY_CONSTS[word]
    if word in ECPY_FUNCS:
        return ECPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ECPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ECPY_TOKEN.sub(_ecpy_replace, text)
