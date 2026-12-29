Last updated: 2026-12-10

# مكتبة cbor2 للغة APL

مكتبة cbor2 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cbor2`.

## التثبيت

```
عمار مكتبة تحميل cbor2
```

أو من داخل مشروعك:

```apl
استورد cbor2
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cbor2`، فلازم تكون متسطبة:

```
pip install cbor2
```

## الكلمات اللي بتضيفها

**60 عنصراً عربياً** (الدوال: 59، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كبور_2_CBOR_تاج` | `cbor2.CBORTag` | دالة |
| `كبور_2_CBOR_خطأ` | `cbor2.CBORError` | دالة |
| `كبور_2_CBOR_ديكود_EOF` | `cbor2.CBORDecodeEOF` | دالة |
| `كبور_2_CBOR_ديكود_خطأ` | `cbor2.CBORDecodeError` | دالة |
| `كبور_2_CBOR_ديكودير` | `cbor2.CBORDecoder` | دالة |
| `كبور_2_CBOR_ديكودير_اقرأ` | `cbor2.CBORDecoder.read` | دالة |
| `كبور_2_CBOR_ديكودير_ديكود` | `cbor2.CBORDecoder.decode` | دالة |
| `كبور_2_CBOR_سيمبل_قيمة` | `cbor2.CBORSimpleValue` | دالة |
| `كبور_2_CBOR_ينكود_خطأ` | `cbor2.CBOREncodeError` | دالة |
| `كبور_2_CBOR_ينكود_قيمة_خطأ` | `cbor2.CBOREncodeValueError` | دالة |
| `كبور_2_CBOR_ينكود_نوع_خطأ` | `cbor2.CBOREncodeTypeError` | دالة |
| `كبور_2_CBOR_ينكودير` | `cbor2.CBOREncoder` | دالة |
| `كبور_2_CBOR_ينكودير_اكتب` | `cbor2.CBOREncoder.write` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود` | `cbor2.CBOREncoder.encode` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_إلى_بايتات` | `cbor2.CBOREncoder.encode_to_bytes` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_اري` | `cbor2.CBOREncoder.encode_array` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_بايتات` | `cbor2.CBOREncoder.encode_bytes` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_بريك` | `cbor2.CBOREncoder.encode_break` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_بيتيري` | `cbor2.CBOREncoder.encode_bytearray` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_تاريخ` | `cbor2.CBOREncoder.encode_date` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_تاريخ_ووقت` | `cbor2.CBOREncoder.encode_datetime` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_ديسيمال` | `cbor2.CBOREncoder.encode_decimal` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_راتيونال` | `cbor2.CBOREncoder.encode_rational` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_ريجيكسب` | `cbor2.CBOREncoder.encode_regexp` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_سورتابل_عنصر` | `cbor2.CBOREncoder.encode_sortable_item` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_سورتابل_مفتاح` | `cbor2.CBOREncoder.encode_sortable_key` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_سيمانتيك` | `cbor2.CBOREncoder.encode_semantic` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_سيمبل_قيمة` | `cbor2.CBOREncoder.encode_simple_value` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_صحيح` | `cbor2.CBOREncoder.encode_int` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_ضبط` | `cbor2.CBOREncoder.encode_set` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_طبّق` | `cbor2.CBOREncoder.encode_map` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_طول` | `cbor2.CBOREncoder.encode_length` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_عشري` | `cbor2.CBOREncoder.encode_float` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_فروزينسيت` | `cbor2.CBOREncoder.encode_frozenset` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_قيمة` | `cbor2.CBOREncoder.encode_value` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_كومبليكس` | `cbor2.CBOREncoder.encode_complex` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_لاشيء` | `cbor2.CBOREncoder.encode_none` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_منطقي` | `cbor2.CBOREncoder.encode_bool` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_ميم` | `cbor2.CBOREncoder.encode_mime` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_نص` | `cbor2.CBOREncoder.encode_string` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_ونديفينيد` | `cbor2.CBOREncoder.encode_undefined` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_ويد` | `cbor2.CBOREncoder.encode_uuid` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_يبف_4_ادريس` | `cbor2.CBOREncoder.encode_ipv4_address` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_يبف_4_نيتورك` | `cbor2.CBOREncoder.encode_ipv4_network` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_يبف_4_ينتيرفاك` | `cbor2.CBOREncoder.encode_ipv4_interface` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_يبف_6_ادريس` | `cbor2.CBOREncoder.encode_ipv6_address` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_يبف_6_نيتورك` | `cbor2.CBOREncoder.encode_ipv6_network` | دالة |
| `كبور_2_CBOR_ينكودير_ينكود_يبف_6_ينتيرفاك` | `cbor2.CBOREncoder.encode_ipv6_interface` | دالة |
| `كبور_2_تول_افتراضي_ينكودير` | `cbor2.tool.DefaultEncoder` | دالة |
| `كبور_2_تول_افتراضي_ينكودير_افتراضي` | `cbor2.tool.DefaultEncoder.default` | دالة |
| `كبور_2_تول_تاج_هوك` | `cbor2.tool.tag_hook` | دالة |
| `كبور_2_تول_مفتاح_إلى_نص` | `cbor2.tool.key_to_str` | دالة |
| `كبور_2_تول_مين` | `cbor2.tool.main` | دالة |
| `كبور_2_تول_يتيرديكود` | `cbor2.tool.iterdecode` | دالة |
| `كبور_2_فروزينديكت` | `cbor2.frozendict` | دالة |
| `كبور_2_فروزينديكت_جلب` | `cbor2.frozendict.get` | دالة |
| `كبور_2_فروزينديكت_عناصر` | `cbor2.frozendict.items` | دالة |
| `كبور_2_فروزينديكت_قيم` | `cbor2.frozendict.values` | دالة |
| `كبور_2_فروزينديكت_مفاتيح` | `cbor2.frozendict.keys` | دالة |
| `كبور_2_تول_TYPE_تشيكينج` | `cbor2.tool.TYPE_CHECKING` | ثابت |
