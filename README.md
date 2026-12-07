# مكتبة iceoryx2 للغة APL

مكتبة iceoryx2 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `iceoryx2`.

## التثبيت

```
عمار مكتبة تحميل iceoryx2
```

أو من داخل مشروعك:

```apl
استورد iceoryx2
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `iceoryx2`، فلازم تكون متسطبة:

```
pip install iceoryx2
```

## الكلمات اللي بتضيفها

**73 عنصراً عربياً** (الدوال: 73، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يسيوريكس_2_بلاكبورد_يكستينسيونس_أضف` | `iceoryx2.blackboard_extensions.add` | دالة |
| `يسيوريكس_2_بلاكبورد_يكستينسيونس_اسوم_ينيت_اند_حدّث` | `iceoryx2.blackboard_extensions.assume_init_and_update` | دالة |
| `يسيوريكس_2_بلاكبورد_يكستينسيونس_بلاكبورد_قيمة` | `iceoryx2.blackboard_extensions.BlackboardValue` | دالة |
| `يسيوريكس_2_بلاكبورد_يكستينسيونس_بلاكبورد_قيمة_ديكود_اس` | `iceoryx2.blackboard_extensions.BlackboardValue.decode_as` | دالة |
| `يسيوريكس_2_بلاكبورد_يكستينسيونس_بلاكبورد_كريتور` | `iceoryx2.blackboard_extensions.blackboard_creator` | دالة |
| `يسيوريكس_2_بلاكبورد_يكستينسيونس_بلاكبورد_مفتاح` | `iceoryx2.blackboard_extensions.BlackboardKey` | دالة |
| `يسيوريكس_2_بلاكبورد_يكستينسيونس_بلاكبورد_مفتاح_ديكود_اس` | `iceoryx2.blackboard_extensions.BlackboardKey.decode_as` | دالة |
| `يسيوريكس_2_بلاكبورد_يكستينسيونس_بلاكبورد_وبينير` | `iceoryx2.blackboard_extensions.blackboard_opener` | دالة |
| `يسيوريكس_2_بلاكبورد_يكستينسيونس_جلب` | `iceoryx2.blackboard_extensions.get` | دالة |
| `يسيوريكس_2_بلاكبورد_يكستينسيونس_جلب_مفتاح_كمب_فونك` | `iceoryx2.blackboard_extensions.get_key_cmp_func` | دالة |
| `يسيوريكس_2_بلاكبورد_يكستينسيونس_حدّث_ويث_انسخ_عند_ينتري_قيمة` | `iceoryx2.blackboard_extensions.update_with_copy_on_entry_value` | دالة |
| `يسيوريكس_2_بلاكبورد_يكستينسيونس_حدّث_ويث_انسخ_عند_ينتري_هاندل` | `iceoryx2.blackboard_extensions.update_with_copy_on_entry_handle` | دالة |
| `يسيوريكس_2_بلاكبورد_يكستينسيونس_قائمة_مفاتيح` | `iceoryx2.blackboard_extensions.list_keys` | دالة |
| `يسيوريكس_2_بلاكبورد_يكستينسيونس_قيمة_موت` | `iceoryx2.blackboard_extensions.value_mut` | دالة |
| `يسيوريكس_2_بلاكبورد_يكستينسيونس_هل_وب_إلى_تاريخ` | `iceoryx2.blackboard_extensions.is_up_to_date` | دالة |
| `يسيوريكس_2_بلاكبورد_يكستينسيونس_ينتري_هاندل` | `iceoryx2.blackboard_extensions.entry_handle` | دالة |
| `يسيوريكس_2_بلاكبورد_يكستينسيونس_ينتري_هاندل_موت` | `iceoryx2.blackboard_extensions.entry_handle_mut` | دالة |
| `يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_اسوم_ينيت` | `iceoryx2.publish_subscribe_extensions.assume_init` | دالة |
| `يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_اكتب_بيلود` | `iceoryx2.publish_subscribe_extensions.write_payload` | دالة |
| `يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_الوكاتيون_ستراتيجي` | `iceoryx2.publish_subscribe_extensions.allocation_strategy` | دالة |
| `يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_بوبليش_سوبسكريب` | `iceoryx2.publish_subscribe_extensions.publish_subscribe` | دالة |
| `يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_بيلود` | `iceoryx2.publish_subscribe_extensions.payload` | دالة |
| `يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_بيلود_بايتات` | `iceoryx2.publish_subscribe_extensions.payload_bytes` | دالة |
| `يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_بيلود_روت` | `iceoryx2.publish_subscribe_extensions.payload_root` | دالة |
| `يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_سيند_انسخ` | `iceoryx2.publish_subscribe_extensions.send_copy` | دالة |
| `يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_ضبط_وسير_هيدير` | `iceoryx2.publish_subscribe_extensions.set_user_header` | دالة |
| `يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_فلاتبوفير_بويلدير` | `iceoryx2.publish_subscribe_extensions.flatbuffer_builder` | دالة |
| `يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_فلاتبوفير_ستشيما_مسار` | `iceoryx2.publish_subscribe_extensions.flatbuffer_schema_path` | دالة |
| `يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_لون_شريحة_ونينيت` | `iceoryx2.publish_subscribe_extensions.loan_slice_uninit` | دالة |
| `يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_لون_فلاتبوفير` | `iceoryx2.publish_subscribe_extensions.loan_flatbuffer` | دالة |
| `يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_لون_ونينيت` | `iceoryx2.publish_subscribe_extensions.loan_uninit` | دالة |
| `يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_وسير_هيدير` | `iceoryx2.publish_subscribe_extensions.user_header` | دالة |
| `يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_ينيتيال_أقصى_شريحة_طول` | `iceoryx2.publish_subscribe_extensions.initial_max_slice_len` | دالة |
| `يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_ينيتيال_ريسيرفيد_ميموري` | `iceoryx2.publish_subscribe_extensions.initial_reserved_memory` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_اسوم_ينيت_ريسبونس` | `iceoryx2.request_response_extensions.assume_init_response` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_اسوم_ينيت_ريكويست` | `iceoryx2.request_response_extensions.assume_init_request` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_اكتب_ريسبونس_بيلود` | `iceoryx2.request_response_extensions.write_response_payload` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_اكتب_ريكويست_بيلود` | `iceoryx2.request_response_extensions.write_request_payload` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_الوكاتيون_ستراتيجي_ريسبونس` | `iceoryx2.request_response_extensions.allocation_strategy_response` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_الوكاتيون_ستراتيجي_ريكويست` | `iceoryx2.request_response_extensions.allocation_strategy_request` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ريسبونس_بيلود` | `iceoryx2.request_response_extensions.response_payload` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ريسبونس_بيلود_بايتات` | `iceoryx2.request_response_extensions.response_payload_bytes` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ريسبونس_بيلود_روت` | `iceoryx2.request_response_extensions.response_payload_root` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ريسبونس_فلاتبوفير_ستشيما_مسار` | `iceoryx2.request_response_extensions.response_flatbuffer_schema_path` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ريسبونس_هيدير` | `iceoryx2.request_response_extensions.response_header` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ريكويست_بيلود` | `iceoryx2.request_response_extensions.request_payload` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ريكويست_بيلود_بايتات` | `iceoryx2.request_response_extensions.request_payload_bytes` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ريكويست_بيلود_روت` | `iceoryx2.request_response_extensions.request_payload_root` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ريكويست_ريسبونس` | `iceoryx2.request_response_extensions.request_response` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ريكويست_فلاتبوفير_ستشيما_مسار` | `iceoryx2.request_response_extensions.request_flatbuffer_schema_path` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ريكويست_هيدير` | `iceoryx2.request_response_extensions.request_header` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_سيند_ريسبونس_انسخ` | `iceoryx2.request_response_extensions.send_response_copy` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_سيند_ريكويست_انسخ` | `iceoryx2.request_response_extensions.send_request_copy` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ضبط_ريسبونس_هيدير` | `iceoryx2.request_response_extensions.set_response_header` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ضبط_ريكويست_هيدير` | `iceoryx2.request_response_extensions.set_request_header` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_فلاتبوفير_بويلدير_ريسبونس` | `iceoryx2.request_response_extensions.flatbuffer_builder_response` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_فلاتبوفير_بويلدير_ريكويست` | `iceoryx2.request_response_extensions.flatbuffer_builder_request` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_لون_شريحة_ونينيت_ريسبونس` | `iceoryx2.request_response_extensions.loan_slice_uninit_response` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_لون_شريحة_ونينيت_ريكويست` | `iceoryx2.request_response_extensions.loan_slice_uninit_request` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_لون_فلاتبوفير_ريسبونس` | `iceoryx2.request_response_extensions.loan_flatbuffer_response` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_لون_فلاتبوفير_ريكويست` | `iceoryx2.request_response_extensions.loan_flatbuffer_request` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_لون_ونينيت_ريسبونس` | `iceoryx2.request_response_extensions.loan_uninit_response` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_لون_ونينيت_ريكويست` | `iceoryx2.request_response_extensions.loan_uninit_request` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ينيتيال_أقصى_شريحة_طول_ريسبونس` | `iceoryx2.request_response_extensions.initial_max_slice_len_response` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ينيتيال_أقصى_شريحة_طول_ريكويست` | `iceoryx2.request_response_extensions.initial_max_slice_len_request` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ينيتيال_ريسيرفيد_ميموري_ريسبونس` | `iceoryx2.request_response_extensions.initial_reserved_memory_response` | دالة |
| `يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ينيتيال_ريسيرفيد_ميموري_ريكويست` | `iceoryx2.request_response_extensions.initial_reserved_memory_request` | دالة |
| `يسيوريكس_2_شريحة_شريحة` | `iceoryx2.slice.Slice` | دالة |
| `يسيوريكس_2_شريحة_شريحة_اس_بتر` | `iceoryx2.slice.Slice.as_ptr` | دالة |
| `يسيوريكس_2_شريحة_شريحة_اس_ميموري_عرض` | `iceoryx2.slice.Slice.as_memory_view` | دالة |
| `يسيوريكس_2_شريحة_شريحة_طول` | `iceoryx2.slice.Slice.len` | دالة |
| `يسيوريكس_2_فلاتبوفير_فلاتبوفير` | `iceoryx2.flatbuffer.Flatbuffer` | دالة |
| `يسيوريكس_2_نوع_اسم_جلب_نوع_اسم` | `iceoryx2.type_name.get_type_name` | دالة |
