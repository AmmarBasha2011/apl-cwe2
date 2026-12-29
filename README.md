Last updated: 2026-12-06

# مكتبة cwe2 للغة APL

مكتبة cwe2 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cwe2`.

## التثبيت

```
عمار مكتبة تحميل cwe2
```

أو من داخل مشروعك:

```apl
استورد cwe2
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cwe2`، فلازم تكون متسطبة:

```
pip install cwe2
```

## الكلمات اللي بتضيفها

**15 عنصراً عربياً** (الدوال: 15، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كو_2_داتاباس_جلب_حسب_كاتيجوري` | `cwe2.database.get_by_category` | دالة |
| `كو_2_داتاباس_داتاباس` | `cwe2.database.Database` | دالة |
| `كو_2_داتاباس_داتاباس_جلب` | `cwe2.database.Database.get` | دالة |
| `كو_2_داتاباس_داتاباس_جلب_توب_25_كو` | `cwe2.database.Database.get_top_25_cwe` | دالة |
| `كو_2_داتاباس_داتاباس_جلب_حسب_تاج` | `cwe2.database.Database.get_by_tag` | دالة |
| `كو_2_داتاباس_داتاباس_جلب_واسب_توب_تين_2021` | `cwe2.database.Database.get_owasp_top_ten_2021` | دالة |
| `كو_2_داتاباس_داتاباس_جلب_ويكنيسيس_وسيد_حسب_نفد` | `cwe2.database.Database.get_weaknesses_used_by_nvd` | دالة |
| `كو_2_داتاباس_داتاباس_هل_كو_توب_25` | `cwe2.database.Database.is_cwe_top_25` | دالة |
| `كو_2_داتاباس_داتاباس_هل_واسب_توب_تين_2021` | `cwe2.database.Database.is_owasp_top_ten_2021` | دالة |
| `كو_2_داتاباس_داتاباس_هل_ويكنيسيس_وسيد_حسب_نفد` | `cwe2.database.Database.is_weaknesses_used_by_nvd` | دالة |
| `كو_2_داتاباس_هل_ين_كاتيجوري` | `cwe2.database.is_in_category` | دالة |
| `كو_2_داتاباس_ينفاليد_CWE_خطأ` | `cwe2.database.InvalidCWEError` | دالة |
| `كو_2_مابينجس_جلب_بيانات_ملف_مسار` | `cwe2.mappings.get_data_file_path` | دالة |
| `كو_2_ويكنيس_ويكنيس` | `cwe2.weakness.Weakness` | دالة |
| `كو_2_ويكنيس_ويكنيس_جلب` | `cwe2.weakness.Weakness.get` | دالة |
