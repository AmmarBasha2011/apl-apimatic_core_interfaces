"""مولّد تلقائياً — مكتبة apimatic_core_interfaces لـ APL.

مكتبة apimatic_core_interfaces للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية apimatic_core_interfaces، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

APIMATIC_CORE_INTERFACES_FUNCS = {
    "ابيماتيك_كور_ينتيرفاسيس_أنواع_اتحاد_نوع_اتحاد_نوع": "apimatic_core_interfaces.types.union_type.UnionType",
    "ابيماتيك_كور_ينتيرفاسيس_أنواع_اتحاد_نوع_اتحاد_نوع_جلب_كونتيكست": "apimatic_core_interfaces.types.union_type.UnionType.get_context",
    "ابيماتيك_كور_ينتيرفاسيس_أنواع_اتحاد_نوع_اتحاد_نوع_ديسيرياليز": "apimatic_core_interfaces.types.union_type.UnionType.deserialize",
    "ابيماتيك_كور_ينتيرفاسيس_أنواع_اتحاد_نوع_اتحاد_نوع_فاليدات": "apimatic_core_interfaces.types.union_type.UnionType.validate",
    "ابيماتيك_كور_ينتيرفاسيس_أنواع_اوثينتيكاتيون_اوثينتيكاتيون": "apimatic_core_interfaces.types.authentication.Authentication",
    "ابيماتيك_كور_ينتيرفاسيس_أنواع_اوثينتيكاتيون_اوثينتيكاتيون_ابلي": "apimatic_core_interfaces.types.authentication.Authentication.apply",
    "ابيماتيك_كور_ينتيرفاسيس_أنواع_اوثينتيكاتيون_اوثينتيكاتيون_هل_فاليد": "apimatic_core_interfaces.types.authentication.Authentication.is_valid",
    "ابيماتيك_كور_ينتيرفاسيس_أنواع_سيجناتور_فيريفيكاتيون_نتيجة_سيجناتور_فيريفيكاتيون_نتيجة": "apimatic_core_interfaces.types.signature_verification_result.SignatureVerificationResult",
    "ابيماتيك_كور_ينتيرفاسيس_أنواع_سيجناتور_فيريفيكاتيون_نتيجة_سيجناتور_فيريفيكاتيون_نتيجة_باسيد": "apimatic_core_interfaces.types.signature_verification_result.SignatureVerificationResult.passed",
    "ابيماتيك_كور_ينتيرفاسيس_أنواع_سيجناتور_فيريفيكاتيون_نتيجة_سيجناتور_فيريفيكاتيون_نتيجة_فيليد": "apimatic_core_interfaces.types.signature_verification_result.SignatureVerificationResult.failed",
    "ابيماتيك_كور_ينتيرفاسيس_أنواع_هتب_ميثود_ينوم_هتب_ميثود_ينوم": "apimatic_core_interfaces.types.http_method_enum.HttpMethodEnum",
    "ابيماتيك_كور_ينتيرفاسيس_أنواع_هتب_ميثود_ينوم_هتب_ميثود_ينوم_إلى_نص": "apimatic_core_interfaces.types.http_method_enum.HttpMethodEnum.to_string",
    "ابيماتيك_كور_ينتيرفاسيس_أنواع_هتب_ميثود_ينوم_هتب_ميثود_ينوم_فروم_نص": "apimatic_core_interfaces.types.http_method_enum.HttpMethodEnum.from_string",
    "ابيماتيك_كور_ينتيرفاسيس_سيكوريتي_سيجناتور_فيريفير_سيجناتور_فيريفير": "apimatic_core_interfaces.security.signature_verifier.SignatureVerifier",
    "ابيماتيك_كور_ينتيرفاسيس_سيكوريتي_سيجناتور_فيريفير_سيجناتور_فيريفير_فيريفي": "apimatic_core_interfaces.security.signature_verifier.SignatureVerifier.verify",
    "ابيماتيك_كور_ينتيرفاسيس_فاكتوريس_ريسبونس_فاكتوري_ريسبونس_فاكتوري": "apimatic_core_interfaces.factories.response_factory.ResponseFactory",
    "ابيماتيك_كور_ينتيرفاسيس_فاكتوريس_ريسبونس_فاكتوري_ريسبونس_فاكتوري_إنشاء": "apimatic_core_interfaces.factories.response_factory.ResponseFactory.create",
    "ابيماتيك_كور_ينتيرفاسيس_كلينت_هتب_كلينت_بروفيدير_هتب_كلينت_بروفيدير": "apimatic_core_interfaces.client.http_client_provider.HttpClientProvider",
    "ابيماتيك_كور_ينتيرفاسيس_كلينت_هتب_كلينت_هتب_كلينت": "apimatic_core_interfaces.client.http_client.HttpClient",
    "ابيماتيك_كور_ينتيرفاسيس_كلينت_هتب_كلينت_هتب_كلينت_كونفيرت_ريسبونس": "apimatic_core_interfaces.client.http_client.HttpClient.convert_response",
    "ابيماتيك_كور_ينتيرفاسيس_كلينت_هتب_كلينت_هتب_كلينت_يكسيكوت": "apimatic_core_interfaces.client.http_client.HttpClient.execute",
    "ابيماتيك_كور_ينتيرفاسيس_لوجير_ابي_لوجير_ابي_لوجير": "apimatic_core_interfaces.logger.api_logger.ApiLogger",
    "ابيماتيك_كور_ينتيرفاسيس_لوجير_ابي_لوجير_ابي_لوجير_سجل_ريسبونس": "apimatic_core_interfaces.logger.api_logger.ApiLogger.log_response",
    "ابيماتيك_كور_ينتيرفاسيس_لوجير_ابي_لوجير_ابي_لوجير_سجل_ريكويست": "apimatic_core_interfaces.logger.api_logger.ApiLogger.log_request",
    "ابيماتيك_كور_ينتيرفاسيس_لوجير_لوجير_لوجير": "apimatic_core_interfaces.logger.logger.Logger",
    "ابيماتيك_كور_ينتيرفاسيس_لوجير_لوجير_لوجير_سجل": "apimatic_core_interfaces.logger.logger.Logger.log",
    "ابيماتيك_كور_ينتيرفاسيس_هتب_ريكويست_ريكويست": "apimatic_core_interfaces.http.request.Request",
}

APIMATIC_CORE_INTERFACES_CONSTS = {
    "ابيماتيك_كور_ينتيرفاسيس_أنواع_هتب_ميثود_ينوم_هتب_ميثود_ينوم_GET": "apimatic_core_interfaces.types.http_method_enum.HttpMethodEnum.GET",
    "ابيماتيك_كور_ينتيرفاسيس_أنواع_هتب_ميثود_ينوم_هتب_ميثود_ينوم_HEAD": "apimatic_core_interfaces.types.http_method_enum.HttpMethodEnum.HEAD",
    "ابيماتيك_كور_ينتيرفاسيس_أنواع_هتب_ميثود_ينوم_هتب_ميثود_ينوم_PATCH": "apimatic_core_interfaces.types.http_method_enum.HttpMethodEnum.PATCH",
    "ابيماتيك_كور_ينتيرفاسيس_أنواع_هتب_ميثود_ينوم_هتب_ميثود_ينوم_POST": "apimatic_core_interfaces.types.http_method_enum.HttpMethodEnum.POST",
    "ابيماتيك_كور_ينتيرفاسيس_أنواع_هتب_ميثود_ينوم_هتب_ميثود_ينوم_PUT": "apimatic_core_interfaces.types.http_method_enum.HttpMethodEnum.PUT",
    "ابيماتيك_كور_ينتيرفاسيس_أنواع_هتب_ميثود_ينوم_هتب_ميثود_ينوم_احذف": "apimatic_core_interfaces.types.http_method_enum.HttpMethodEnum.DELETE",
}

IMPORT_MODULES = ['apimatic_core_interfaces', 'apimatic_core_interfaces.client.http_client', 'apimatic_core_interfaces.client.http_client_provider', 'apimatic_core_interfaces.factories.response_factory', 'apimatic_core_interfaces.http.request', 'apimatic_core_interfaces.logger.api_logger', 'apimatic_core_interfaces.logger.logger', 'apimatic_core_interfaces.security.signature_verifier', 'apimatic_core_interfaces.types.authentication', 'apimatic_core_interfaces.types.http_method_enum', 'apimatic_core_interfaces.types.signature_verification_result', 'apimatic_core_interfaces.types.union_type']
IMPORT_CHECK = r"(?<![\w.])(?:apimatic_core_interfaces)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

APIMATIC_CORE_INTERFACES_HELP = [
    "# apimatic_core_interfaces - مكتبة apimatic_core_interfaces للغة APL",
]

_APIMATIC_CORE_INTERFACES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _apimatic_core_interfaces_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in APIMATIC_CORE_INTERFACES_CONSTS:
        return APIMATIC_CORE_INTERFACES_CONSTS[word]
    if word in APIMATIC_CORE_INTERFACES_FUNCS:
        return APIMATIC_CORE_INTERFACES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def APIMATIC_CORE_INTERFACES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _APIMATIC_CORE_INTERFACES_TOKEN.sub(_apimatic_core_interfaces_replace, text)
