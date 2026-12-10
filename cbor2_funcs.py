"""مولّد تلقائياً — مكتبة cbor2 لـ APL.

مكتبة cbor2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cbor2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CBOR2_FUNCS = {
    "كبور_2_CBOR_تاج": "cbor2.CBORTag",
    "كبور_2_CBOR_خطأ": "cbor2.CBORError",
    "كبور_2_CBOR_ديكود_EOF": "cbor2.CBORDecodeEOF",
    "كبور_2_CBOR_ديكود_خطأ": "cbor2.CBORDecodeError",
    "كبور_2_CBOR_ديكودير": "cbor2.CBORDecoder",
    "كبور_2_CBOR_ديكودير_اقرأ": "cbor2.CBORDecoder.read",
    "كبور_2_CBOR_ديكودير_ديكود": "cbor2.CBORDecoder.decode",
    "كبور_2_CBOR_سيمبل_قيمة": "cbor2.CBORSimpleValue",
    "كبور_2_CBOR_ينكود_خطأ": "cbor2.CBOREncodeError",
    "كبور_2_CBOR_ينكود_قيمة_خطأ": "cbor2.CBOREncodeValueError",
    "كبور_2_CBOR_ينكود_نوع_خطأ": "cbor2.CBOREncodeTypeError",
    "كبور_2_CBOR_ينكودير": "cbor2.CBOREncoder",
    "كبور_2_CBOR_ينكودير_اكتب": "cbor2.CBOREncoder.write",
    "كبور_2_CBOR_ينكودير_ينكود": "cbor2.CBOREncoder.encode",
    "كبور_2_CBOR_ينكودير_ينكود_إلى_بايتات": "cbor2.CBOREncoder.encode_to_bytes",
    "كبور_2_CBOR_ينكودير_ينكود_اري": "cbor2.CBOREncoder.encode_array",
    "كبور_2_CBOR_ينكودير_ينكود_بايتات": "cbor2.CBOREncoder.encode_bytes",
    "كبور_2_CBOR_ينكودير_ينكود_بريك": "cbor2.CBOREncoder.encode_break",
    "كبور_2_CBOR_ينكودير_ينكود_بيتيري": "cbor2.CBOREncoder.encode_bytearray",
    "كبور_2_CBOR_ينكودير_ينكود_تاريخ": "cbor2.CBOREncoder.encode_date",
    "كبور_2_CBOR_ينكودير_ينكود_تاريخ_ووقت": "cbor2.CBOREncoder.encode_datetime",
    "كبور_2_CBOR_ينكودير_ينكود_ديسيمال": "cbor2.CBOREncoder.encode_decimal",
    "كبور_2_CBOR_ينكودير_ينكود_راتيونال": "cbor2.CBOREncoder.encode_rational",
    "كبور_2_CBOR_ينكودير_ينكود_ريجيكسب": "cbor2.CBOREncoder.encode_regexp",
    "كبور_2_CBOR_ينكودير_ينكود_سورتابل_عنصر": "cbor2.CBOREncoder.encode_sortable_item",
    "كبور_2_CBOR_ينكودير_ينكود_سورتابل_مفتاح": "cbor2.CBOREncoder.encode_sortable_key",
    "كبور_2_CBOR_ينكودير_ينكود_سيمانتيك": "cbor2.CBOREncoder.encode_semantic",
    "كبور_2_CBOR_ينكودير_ينكود_سيمبل_قيمة": "cbor2.CBOREncoder.encode_simple_value",
    "كبور_2_CBOR_ينكودير_ينكود_صحيح": "cbor2.CBOREncoder.encode_int",
    "كبور_2_CBOR_ينكودير_ينكود_ضبط": "cbor2.CBOREncoder.encode_set",
    "كبور_2_CBOR_ينكودير_ينكود_طبّق": "cbor2.CBOREncoder.encode_map",
    "كبور_2_CBOR_ينكودير_ينكود_طول": "cbor2.CBOREncoder.encode_length",
    "كبور_2_CBOR_ينكودير_ينكود_عشري": "cbor2.CBOREncoder.encode_float",
    "كبور_2_CBOR_ينكودير_ينكود_فروزينسيت": "cbor2.CBOREncoder.encode_frozenset",
    "كبور_2_CBOR_ينكودير_ينكود_قيمة": "cbor2.CBOREncoder.encode_value",
    "كبور_2_CBOR_ينكودير_ينكود_كومبليكس": "cbor2.CBOREncoder.encode_complex",
    "كبور_2_CBOR_ينكودير_ينكود_لاشيء": "cbor2.CBOREncoder.encode_none",
    "كبور_2_CBOR_ينكودير_ينكود_منطقي": "cbor2.CBOREncoder.encode_bool",
    "كبور_2_CBOR_ينكودير_ينكود_ميم": "cbor2.CBOREncoder.encode_mime",
    "كبور_2_CBOR_ينكودير_ينكود_نص": "cbor2.CBOREncoder.encode_string",
    "كبور_2_CBOR_ينكودير_ينكود_ونديفينيد": "cbor2.CBOREncoder.encode_undefined",
    "كبور_2_CBOR_ينكودير_ينكود_ويد": "cbor2.CBOREncoder.encode_uuid",
    "كبور_2_CBOR_ينكودير_ينكود_يبف_4_ادريس": "cbor2.CBOREncoder.encode_ipv4_address",
    "كبور_2_CBOR_ينكودير_ينكود_يبف_4_نيتورك": "cbor2.CBOREncoder.encode_ipv4_network",
    "كبور_2_CBOR_ينكودير_ينكود_يبف_4_ينتيرفاك": "cbor2.CBOREncoder.encode_ipv4_interface",
    "كبور_2_CBOR_ينكودير_ينكود_يبف_6_ادريس": "cbor2.CBOREncoder.encode_ipv6_address",
    "كبور_2_CBOR_ينكودير_ينكود_يبف_6_نيتورك": "cbor2.CBOREncoder.encode_ipv6_network",
    "كبور_2_CBOR_ينكودير_ينكود_يبف_6_ينتيرفاك": "cbor2.CBOREncoder.encode_ipv6_interface",
    "كبور_2_تول_افتراضي_ينكودير": "cbor2.tool.DefaultEncoder",
    "كبور_2_تول_افتراضي_ينكودير_افتراضي": "cbor2.tool.DefaultEncoder.default",
    "كبور_2_تول_تاج_هوك": "cbor2.tool.tag_hook",
    "كبور_2_تول_مفتاح_إلى_نص": "cbor2.tool.key_to_str",
    "كبور_2_تول_مين": "cbor2.tool.main",
    "كبور_2_تول_يتيرديكود": "cbor2.tool.iterdecode",
    "كبور_2_فروزينديكت": "cbor2.frozendict",
    "كبور_2_فروزينديكت_جلب": "cbor2.frozendict.get",
    "كبور_2_فروزينديكت_عناصر": "cbor2.frozendict.items",
    "كبور_2_فروزينديكت_قيم": "cbor2.frozendict.values",
    "كبور_2_فروزينديكت_مفاتيح": "cbor2.frozendict.keys",
}

CBOR2_CONSTS = {
    "كبور_2_تول_TYPE_تشيكينج": "cbor2.tool.TYPE_CHECKING",
}

IMPORT_MODULES = ['cbor2', 'cbor2.tool']
IMPORT_CHECK = r"(?<![\w.])(?:cbor2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CBOR2_HELP = [
    "# cbor2 - مكتبة cbor2 للغة APL",
]

_CBOR2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cbor2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CBOR2_CONSTS:
        return CBOR2_CONSTS[word]
    if word in CBOR2_FUNCS:
        return CBOR2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CBOR2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CBOR2_TOKEN.sub(_cbor2_replace, text)
