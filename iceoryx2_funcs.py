"""مولّد تلقائياً — مكتبة iceoryx2 لـ APL.

مكتبة iceoryx2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية iceoryx2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ICEORYX2_FUNCS = {
    "يسيوريكس_2_بلاكبورد_يكستينسيونس_أضف": "iceoryx2.blackboard_extensions.add",
    "يسيوريكس_2_بلاكبورد_يكستينسيونس_اسوم_ينيت_اند_حدّث": "iceoryx2.blackboard_extensions.assume_init_and_update",
    "يسيوريكس_2_بلاكبورد_يكستينسيونس_بلاكبورد_قيمة": "iceoryx2.blackboard_extensions.BlackboardValue",
    "يسيوريكس_2_بلاكبورد_يكستينسيونس_بلاكبورد_قيمة_ديكود_اس": "iceoryx2.blackboard_extensions.BlackboardValue.decode_as",
    "يسيوريكس_2_بلاكبورد_يكستينسيونس_بلاكبورد_كريتور": "iceoryx2.blackboard_extensions.blackboard_creator",
    "يسيوريكس_2_بلاكبورد_يكستينسيونس_بلاكبورد_مفتاح": "iceoryx2.blackboard_extensions.BlackboardKey",
    "يسيوريكس_2_بلاكبورد_يكستينسيونس_بلاكبورد_مفتاح_ديكود_اس": "iceoryx2.blackboard_extensions.BlackboardKey.decode_as",
    "يسيوريكس_2_بلاكبورد_يكستينسيونس_بلاكبورد_وبينير": "iceoryx2.blackboard_extensions.blackboard_opener",
    "يسيوريكس_2_بلاكبورد_يكستينسيونس_جلب": "iceoryx2.blackboard_extensions.get",
    "يسيوريكس_2_بلاكبورد_يكستينسيونس_جلب_مفتاح_كمب_فونك": "iceoryx2.blackboard_extensions.get_key_cmp_func",
    "يسيوريكس_2_بلاكبورد_يكستينسيونس_حدّث_ويث_انسخ_عند_ينتري_قيمة": "iceoryx2.blackboard_extensions.update_with_copy_on_entry_value",
    "يسيوريكس_2_بلاكبورد_يكستينسيونس_حدّث_ويث_انسخ_عند_ينتري_هاندل": "iceoryx2.blackboard_extensions.update_with_copy_on_entry_handle",
    "يسيوريكس_2_بلاكبورد_يكستينسيونس_قائمة_مفاتيح": "iceoryx2.blackboard_extensions.list_keys",
    "يسيوريكس_2_بلاكبورد_يكستينسيونس_قيمة_موت": "iceoryx2.blackboard_extensions.value_mut",
    "يسيوريكس_2_بلاكبورد_يكستينسيونس_هل_وب_إلى_تاريخ": "iceoryx2.blackboard_extensions.is_up_to_date",
    "يسيوريكس_2_بلاكبورد_يكستينسيونس_ينتري_هاندل": "iceoryx2.blackboard_extensions.entry_handle",
    "يسيوريكس_2_بلاكبورد_يكستينسيونس_ينتري_هاندل_موت": "iceoryx2.blackboard_extensions.entry_handle_mut",
    "يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_اسوم_ينيت": "iceoryx2.publish_subscribe_extensions.assume_init",
    "يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_اكتب_بيلود": "iceoryx2.publish_subscribe_extensions.write_payload",
    "يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_الوكاتيون_ستراتيجي": "iceoryx2.publish_subscribe_extensions.allocation_strategy",
    "يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_بوبليش_سوبسكريب": "iceoryx2.publish_subscribe_extensions.publish_subscribe",
    "يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_بيلود": "iceoryx2.publish_subscribe_extensions.payload",
    "يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_بيلود_بايتات": "iceoryx2.publish_subscribe_extensions.payload_bytes",
    "يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_بيلود_روت": "iceoryx2.publish_subscribe_extensions.payload_root",
    "يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_سيند_انسخ": "iceoryx2.publish_subscribe_extensions.send_copy",
    "يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_ضبط_وسير_هيدير": "iceoryx2.publish_subscribe_extensions.set_user_header",
    "يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_فلاتبوفير_بويلدير": "iceoryx2.publish_subscribe_extensions.flatbuffer_builder",
    "يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_فلاتبوفير_ستشيما_مسار": "iceoryx2.publish_subscribe_extensions.flatbuffer_schema_path",
    "يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_لون_شريحة_ونينيت": "iceoryx2.publish_subscribe_extensions.loan_slice_uninit",
    "يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_لون_فلاتبوفير": "iceoryx2.publish_subscribe_extensions.loan_flatbuffer",
    "يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_لون_ونينيت": "iceoryx2.publish_subscribe_extensions.loan_uninit",
    "يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_وسير_هيدير": "iceoryx2.publish_subscribe_extensions.user_header",
    "يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_ينيتيال_أقصى_شريحة_طول": "iceoryx2.publish_subscribe_extensions.initial_max_slice_len",
    "يسيوريكس_2_بوبليش_سوبسكريب_يكستينسيونس_ينيتيال_ريسيرفيد_ميموري": "iceoryx2.publish_subscribe_extensions.initial_reserved_memory",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_اسوم_ينيت_ريسبونس": "iceoryx2.request_response_extensions.assume_init_response",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_اسوم_ينيت_ريكويست": "iceoryx2.request_response_extensions.assume_init_request",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_اكتب_ريسبونس_بيلود": "iceoryx2.request_response_extensions.write_response_payload",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_اكتب_ريكويست_بيلود": "iceoryx2.request_response_extensions.write_request_payload",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_الوكاتيون_ستراتيجي_ريسبونس": "iceoryx2.request_response_extensions.allocation_strategy_response",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_الوكاتيون_ستراتيجي_ريكويست": "iceoryx2.request_response_extensions.allocation_strategy_request",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ريسبونس_بيلود": "iceoryx2.request_response_extensions.response_payload",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ريسبونس_بيلود_بايتات": "iceoryx2.request_response_extensions.response_payload_bytes",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ريسبونس_بيلود_روت": "iceoryx2.request_response_extensions.response_payload_root",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ريسبونس_فلاتبوفير_ستشيما_مسار": "iceoryx2.request_response_extensions.response_flatbuffer_schema_path",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ريسبونس_هيدير": "iceoryx2.request_response_extensions.response_header",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ريكويست_بيلود": "iceoryx2.request_response_extensions.request_payload",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ريكويست_بيلود_بايتات": "iceoryx2.request_response_extensions.request_payload_bytes",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ريكويست_بيلود_روت": "iceoryx2.request_response_extensions.request_payload_root",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ريكويست_ريسبونس": "iceoryx2.request_response_extensions.request_response",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ريكويست_فلاتبوفير_ستشيما_مسار": "iceoryx2.request_response_extensions.request_flatbuffer_schema_path",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ريكويست_هيدير": "iceoryx2.request_response_extensions.request_header",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_سيند_ريسبونس_انسخ": "iceoryx2.request_response_extensions.send_response_copy",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_سيند_ريكويست_انسخ": "iceoryx2.request_response_extensions.send_request_copy",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ضبط_ريسبونس_هيدير": "iceoryx2.request_response_extensions.set_response_header",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ضبط_ريكويست_هيدير": "iceoryx2.request_response_extensions.set_request_header",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_فلاتبوفير_بويلدير_ريسبونس": "iceoryx2.request_response_extensions.flatbuffer_builder_response",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_فلاتبوفير_بويلدير_ريكويست": "iceoryx2.request_response_extensions.flatbuffer_builder_request",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_لون_شريحة_ونينيت_ريسبونس": "iceoryx2.request_response_extensions.loan_slice_uninit_response",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_لون_شريحة_ونينيت_ريكويست": "iceoryx2.request_response_extensions.loan_slice_uninit_request",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_لون_فلاتبوفير_ريسبونس": "iceoryx2.request_response_extensions.loan_flatbuffer_response",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_لون_فلاتبوفير_ريكويست": "iceoryx2.request_response_extensions.loan_flatbuffer_request",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_لون_ونينيت_ريسبونس": "iceoryx2.request_response_extensions.loan_uninit_response",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_لون_ونينيت_ريكويست": "iceoryx2.request_response_extensions.loan_uninit_request",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ينيتيال_أقصى_شريحة_طول_ريسبونس": "iceoryx2.request_response_extensions.initial_max_slice_len_response",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ينيتيال_أقصى_شريحة_طول_ريكويست": "iceoryx2.request_response_extensions.initial_max_slice_len_request",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ينيتيال_ريسيرفيد_ميموري_ريسبونس": "iceoryx2.request_response_extensions.initial_reserved_memory_response",
    "يسيوريكس_2_ريكويست_ريسبونس_يكستينسيونس_ينيتيال_ريسيرفيد_ميموري_ريكويست": "iceoryx2.request_response_extensions.initial_reserved_memory_request",
    "يسيوريكس_2_شريحة_شريحة": "iceoryx2.slice.Slice",
    "يسيوريكس_2_شريحة_شريحة_اس_بتر": "iceoryx2.slice.Slice.as_ptr",
    "يسيوريكس_2_شريحة_شريحة_اس_ميموري_عرض": "iceoryx2.slice.Slice.as_memory_view",
    "يسيوريكس_2_شريحة_شريحة_طول": "iceoryx2.slice.Slice.len",
    "يسيوريكس_2_فلاتبوفير_فلاتبوفير": "iceoryx2.flatbuffer.Flatbuffer",
    "يسيوريكس_2_نوع_اسم_جلب_نوع_اسم": "iceoryx2.type_name.get_type_name",
}

ICEORYX2_CONSTS = {
}

IMPORT_MODULES = ['iceoryx2', 'iceoryx2.blackboard_extensions', 'iceoryx2.flatbuffer', 'iceoryx2.publish_subscribe_extensions', 'iceoryx2.request_response_extensions', 'iceoryx2.slice', 'iceoryx2.type_name']
IMPORT_CHECK = r"(?<![\w.])(?:iceoryx2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ICEORYX2_HELP = [
    "# iceoryx2 - مكتبة iceoryx2 للغة APL",
]

_ICEORYX2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _iceoryx2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ICEORYX2_CONSTS:
        return ICEORYX2_CONSTS[word]
    if word in ICEORYX2_FUNCS:
        return ICEORYX2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ICEORYX2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ICEORYX2_TOKEN.sub(_iceoryx2_replace, text)
