# مكتبة apimatic_core_interfaces للغة APL

مكتبة apimatic_core_interfaces للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `apimatic_core_interfaces`.

## التثبيت

```
عمار مكتبة تحميل apimatic_core_interfaces
```

أو من داخل مشروعك:

```apl
استورد apimatic_core_interfaces
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `apimatic_core_interfaces`، فلازم تكون متسطبة:

```
pip install apimatic-core-interfaces
```

## الكلمات اللي بتضيفها

**33 عنصراً عربياً** (الدوال: 27، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ابيماتيك_كور_ينتيرفاسيس_أنواع_اتحاد_نوع_اتحاد_نوع` | `apimatic_core_interfaces.types.union_type.UnionType` | دالة |
| `ابيماتيك_كور_ينتيرفاسيس_أنواع_اتحاد_نوع_اتحاد_نوع_جلب_كونتيكست` | `apimatic_core_interfaces.types.union_type.UnionType.get_context` | دالة |
| `ابيماتيك_كور_ينتيرفاسيس_أنواع_اتحاد_نوع_اتحاد_نوع_ديسيرياليز` | `apimatic_core_interfaces.types.union_type.UnionType.deserialize` | دالة |
| `ابيماتيك_كور_ينتيرفاسيس_أنواع_اتحاد_نوع_اتحاد_نوع_فاليدات` | `apimatic_core_interfaces.types.union_type.UnionType.validate` | دالة |
| `ابيماتيك_كور_ينتيرفاسيس_أنواع_اوثينتيكاتيون_اوثينتيكاتيون` | `apimatic_core_interfaces.types.authentication.Authentication` | دالة |
| `ابيماتيك_كور_ينتيرفاسيس_أنواع_اوثينتيكاتيون_اوثينتيكاتيون_ابلي` | `apimatic_core_interfaces.types.authentication.Authentication.apply` | دالة |
| `ابيماتيك_كور_ينتيرفاسيس_أنواع_اوثينتيكاتيون_اوثينتيكاتيون_هل_فاليد` | `apimatic_core_interfaces.types.authentication.Authentication.is_valid` | دالة |
| `ابيماتيك_كور_ينتيرفاسيس_أنواع_سيجناتور_فيريفيكاتيون_نتيجة_سيجناتور_فيريفيكاتيون_نتيجة` | `apimatic_core_interfaces.types.signature_verification_result.SignatureVerificationResult` | دالة |
| `ابيماتيك_كور_ينتيرفاسيس_أنواع_سيجناتور_فيريفيكاتيون_نتيجة_سيجناتور_فيريفيكاتيون_نتيجة_باسيد` | `apimatic_core_interfaces.types.signature_verification_result.SignatureVerificationResult.passed` | دالة |
| `ابيماتيك_كور_ينتيرفاسيس_أنواع_سيجناتور_فيريفيكاتيون_نتيجة_سيجناتور_فيريفيكاتيون_نتيجة_فيليد` | `apimatic_core_interfaces.types.signature_verification_result.SignatureVerificationResult.failed` | دالة |
| `ابيماتيك_كور_ينتيرفاسيس_أنواع_هتب_ميثود_ينوم_هتب_ميثود_ينوم` | `apimatic_core_interfaces.types.http_method_enum.HttpMethodEnum` | دالة |
| `ابيماتيك_كور_ينتيرفاسيس_أنواع_هتب_ميثود_ينوم_هتب_ميثود_ينوم_إلى_نص` | `apimatic_core_interfaces.types.http_method_enum.HttpMethodEnum.to_string` | دالة |
| `ابيماتيك_كور_ينتيرفاسيس_أنواع_هتب_ميثود_ينوم_هتب_ميثود_ينوم_فروم_نص` | `apimatic_core_interfaces.types.http_method_enum.HttpMethodEnum.from_string` | دالة |
| `ابيماتيك_كور_ينتيرفاسيس_سيكوريتي_سيجناتور_فيريفير_سيجناتور_فيريفير` | `apimatic_core_interfaces.security.signature_verifier.SignatureVerifier` | دالة |
| `ابيماتيك_كور_ينتيرفاسيس_سيكوريتي_سيجناتور_فيريفير_سيجناتور_فيريفير_فيريفي` | `apimatic_core_interfaces.security.signature_verifier.SignatureVerifier.verify` | دالة |
| `ابيماتيك_كور_ينتيرفاسيس_فاكتوريس_ريسبونس_فاكتوري_ريسبونس_فاكتوري` | `apimatic_core_interfaces.factories.response_factory.ResponseFactory` | دالة |
| `ابيماتيك_كور_ينتيرفاسيس_فاكتوريس_ريسبونس_فاكتوري_ريسبونس_فاكتوري_إنشاء` | `apimatic_core_interfaces.factories.response_factory.ResponseFactory.create` | دالة |
| `ابيماتيك_كور_ينتيرفاسيس_كلينت_هتب_كلينت_بروفيدير_هتب_كلينت_بروفيدير` | `apimatic_core_interfaces.client.http_client_provider.HttpClientProvider` | دالة |
| `ابيماتيك_كور_ينتيرفاسيس_كلينت_هتب_كلينت_هتب_كلينت` | `apimatic_core_interfaces.client.http_client.HttpClient` | دالة |
| `ابيماتيك_كور_ينتيرفاسيس_كلينت_هتب_كلينت_هتب_كلينت_كونفيرت_ريسبونس` | `apimatic_core_interfaces.client.http_client.HttpClient.convert_response` | دالة |
| `ابيماتيك_كور_ينتيرفاسيس_كلينت_هتب_كلينت_هتب_كلينت_يكسيكوت` | `apimatic_core_interfaces.client.http_client.HttpClient.execute` | دالة |
| `ابيماتيك_كور_ينتيرفاسيس_لوجير_ابي_لوجير_ابي_لوجير` | `apimatic_core_interfaces.logger.api_logger.ApiLogger` | دالة |
| `ابيماتيك_كور_ينتيرفاسيس_لوجير_ابي_لوجير_ابي_لوجير_سجل_ريسبونس` | `apimatic_core_interfaces.logger.api_logger.ApiLogger.log_response` | دالة |
| `ابيماتيك_كور_ينتيرفاسيس_لوجير_ابي_لوجير_ابي_لوجير_سجل_ريكويست` | `apimatic_core_interfaces.logger.api_logger.ApiLogger.log_request` | دالة |
| `ابيماتيك_كور_ينتيرفاسيس_لوجير_لوجير_لوجير` | `apimatic_core_interfaces.logger.logger.Logger` | دالة |
| `ابيماتيك_كور_ينتيرفاسيس_لوجير_لوجير_لوجير_سجل` | `apimatic_core_interfaces.logger.logger.Logger.log` | دالة |
| `ابيماتيك_كور_ينتيرفاسيس_هتب_ريكويست_ريكويست` | `apimatic_core_interfaces.http.request.Request` | دالة |
| `ابيماتيك_كور_ينتيرفاسيس_أنواع_هتب_ميثود_ينوم_هتب_ميثود_ينوم_GET` | `apimatic_core_interfaces.types.http_method_enum.HttpMethodEnum.GET` | ثابت |
| `ابيماتيك_كور_ينتيرفاسيس_أنواع_هتب_ميثود_ينوم_هتب_ميثود_ينوم_HEAD` | `apimatic_core_interfaces.types.http_method_enum.HttpMethodEnum.HEAD` | ثابت |
| `ابيماتيك_كور_ينتيرفاسيس_أنواع_هتب_ميثود_ينوم_هتب_ميثود_ينوم_PATCH` | `apimatic_core_interfaces.types.http_method_enum.HttpMethodEnum.PATCH` | ثابت |
| `ابيماتيك_كور_ينتيرفاسيس_أنواع_هتب_ميثود_ينوم_هتب_ميثود_ينوم_POST` | `apimatic_core_interfaces.types.http_method_enum.HttpMethodEnum.POST` | ثابت |
| `ابيماتيك_كور_ينتيرفاسيس_أنواع_هتب_ميثود_ينوم_هتب_ميثود_ينوم_PUT` | `apimatic_core_interfaces.types.http_method_enum.HttpMethodEnum.PUT` | ثابت |
| `ابيماتيك_كور_ينتيرفاسيس_أنواع_هتب_ميثود_ينوم_هتب_ميثود_ينوم_احذف` | `apimatic_core_interfaces.types.http_method_enum.HttpMethodEnum.DELETE` | ثابت |
