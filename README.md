# مكتبة kreuzberg للغة APL

مكتبة kreuzberg للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `kreuzberg`.

## التثبيت

```
عمار مكتبة تحميل kreuzberg
```

أو من داخل مشروعك:

```apl
استورد kreuzberg
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `kreuzberg`، فلازم تكون متسطبة:

```
pip install kreuzberg
```

## الكلمات اللي بتضيفها

**130 عنصراً عربياً** (الدوال: 111، الثوابت: 19).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كريوزبيرج_اكسيليراتيون_إعداد` | `kreuzberg.AccelerationConfig` | دالة |
| `كريوزبيرج_اوتبوت_فورمات` | `kreuzberg.OutputFormat` | دالة |
| `كريوزبيرج_باتش_يكستراكت_بايتات` | `kreuzberg.batch_extract_bytes` | دالة |
| `كريوزبيرج_باتش_يكستراكت_بايتات_تزامن` | `kreuzberg.batch_extract_bytes_sync` | دالة |
| `كريوزبيرج_باتش_يكستراكت_فيليس` | `kreuzberg.batch_extract_files` | دالة |
| `كريوزبيرج_باتش_يكستراكت_فيليس_تزامن` | `kreuzberg.batch_extract_files_sync` | دالة |
| `كريوزبيرج_باج_إعداد` | `kreuzberg.PageConfig` | دالة |
| `كريوزبيرج_بادل_وكر_إعداد` | `kreuzberg.PaddleOcrConfig` | دالة |
| `كريوزبيرج_بدف_إعداد` | `kreuzberg.PdfConfig` | دالة |
| `كريوزبيرج_بدف_باج_مكرر` | `kreuzberg.PdfPageIterator` | دالة |
| `كريوزبيرج_بوست_بروسيسور_إعداد` | `kreuzberg.PostProcessorConfig` | دالة |
| `كريوزبيرج_بوستبروسيسورس_بروتوكول_بوست_بروسيسور_بروتوكول` | `kreuzberg.postprocessors.protocol.PostProcessorProtocol` | دالة |
| `كريوزبيرج_بوستبروسيسورس_بروتوكول_بوست_بروسيسور_بروتوكول_اسم` | `kreuzberg.postprocessors.protocol.PostProcessorProtocol.name` | دالة |
| `كريوزبيرج_بوستبروسيسورس_بروتوكول_بوست_بروسيسور_بروتوكول_بروسيس` | `kreuzberg.postprocessors.protocol.PostProcessorProtocol.process` | دالة |
| `كريوزبيرج_بوستبروسيسورس_بروتوكول_بوست_بروسيسور_بروتوكول_بروسيسينج_ستاج` | `kreuzberg.postprocessors.protocol.PostProcessorProtocol.processing_stage` | دالة |
| `كريوزبيرج_بوستبروسيسورس_بروتوكول_بوست_بروسيسور_بروتوكول_شوتدون` | `kreuzberg.postprocessors.protocol.PostProcessorProtocol.shutdown` | دالة |
| `كريوزبيرج_بوستبروسيسورس_بروتوكول_بوست_بروسيسور_بروتوكول_ينيتياليز` | `kreuzberg.postprocessors.protocol.PostProcessorProtocol.initialize` | دالة |
| `كريوزبيرج_تري_سيتير_إعداد` | `kreuzberg.TreeSitterConfig` | دالة |
| `كريوزبيرج_تري_سيتير_بروسيس_إعداد` | `kreuzberg.TreeSitterProcessConfig` | دالة |
| `كريوزبيرج_تشونكينج_إعداد` | `kreuzberg.ChunkingConfig` | دالة |
| `كريوزبيرج_توكين_ريدوكتيون_إعداد` | `kreuzberg.TokenReductionConfig` | دالة |
| `كريوزبيرج_تيسيراكت_إعداد` | `kreuzberg.TesseractConfig` | دالة |
| `كريوزبيرج_جلب_آخر_خطأ_كود` | `kreuzberg.get_last_error_code` | دالة |
| `كريوزبيرج_جلب_خطأ_ديتيلس` | `kreuzberg.get_error_details` | دالة |
| `كريوزبيرج_حمّل_يكستراكتيون_إعداد_فروم_ملف` | `kreuzberg.load_extraction_config_from_file` | دالة |
| `كريوزبيرج_خطأ_كود_اسم` | `kreuzberg.error_code_name` | دالة |
| `كريوزبيرج_ديتيكت_ميم_نوع` | `kreuzberg.detect_mime_type` | دالة |
| `كريوزبيرج_ديتيكت_ميم_نوع_فروم_مسار` | `kreuzberg.detect_mime_type_from_path` | دالة |
| `كريوزبيرج_ديسكوفير_يكستراكتيون_إعداد` | `kreuzberg.discover_extraction_config` | دالة |
| `كريوزبيرج_راك_بارامس` | `kreuzberg.RakeParams` | دالة |
| `كريوزبيرج_ريجيستير_بوست_بروسيسور` | `kreuzberg.register_post_processor` | دالة |
| `كريوزبيرج_ريجيستير_فاليداتور` | `kreuzberg.register_validator` | دالة |
| `كريوزبيرج_ريجيستير_وكر_باكيند` | `kreuzberg.register_ocr_backend` | دالة |
| `كريوزبيرج_ريندير_بدف_باج` | `kreuzberg.render_pdf_page` | دالة |
| `كريوزبيرج_ستروكتوريد_يكستراكتيون_إعداد` | `kreuzberg.StructuredExtractionConfig` | دالة |
| `كريوزبيرج_كانسيلاتيون_توكين` | `kreuzberg.CancellationToken` | دالة |
| `كريوزبيرج_كانسيلاتيون_توكين_كانسيل` | `kreuzberg.CancellationToken.cancel` | دالة |
| `كريوزبيرج_كانسيلاتيون_توكين_هل_كانسيليد` | `kreuzberg.CancellationToken.is_cancelled` | دالة |
| `كريوزبيرج_كلاسيفي_خطأ` | `kreuzberg.classify_error` | دالة |
| `كريوزبيرج_كونتينت_صفّي_إعداد` | `kreuzberg.ContentFilterConfig` | دالة |
| `كريوزبيرج_كونكورينسي_إعداد` | `kreuzberg.ConcurrencyConfig` | دالة |
| `كريوزبيرج_كيورد_إعداد` | `kreuzberg.KeywordConfig` | دالة |
| `كريوزبيرج_كيورد_الجوريثم` | `kreuzberg.KeywordAlgorithm` | دالة |
| `كريوزبيرج_لانجواج_ديتيكتيون_إعداد` | `kreuzberg.LanguageDetectionConfig` | دالة |
| `كريوزبيرج_لم_إعداد` | `kreuzberg.LlmConfig` | دالة |
| `كريوزبيرج_لياوت_ديتيكتيون_إعداد` | `kreuzberg.LayoutDetectionConfig` | دالة |
| `كريوزبيرج_مقطع` | `kreuzberg.Chunk` | دالة |
| `كريوزبيرج_ملف_يكستراكتيون_إعداد` | `kreuzberg.FileExtractionConfig` | دالة |
| `كريوزبيرج_ميتاداتا` | `kreuzberg.Metadata` | دالة |
| `كريوزبيرج_نتيجة_فورمات` | `kreuzberg.ResultFormat` | دالة |
| `كريوزبيرج_هتمل_اوتبوت_إعداد` | `kreuzberg.HtmlOutputConfig` | دالة |
| `كريوزبيرج_هيرارتشي_إعداد` | `kreuzberg.HierarchyConfig` | دالة |
| `كريوزبيرج_وكر_إعداد` | `kreuzberg.OcrConfig` | دالة |
| `كريوزبيرج_وكر_بروتوكول_وكر_باكيند_بروتوكول` | `kreuzberg.ocr.protocol.OcrBackendProtocol` | دالة |
| `كريوزبيرج_وكر_بروتوكول_وكر_باكيند_بروتوكول_اسم` | `kreuzberg.ocr.protocol.OcrBackendProtocol.name` | دالة |
| `كريوزبيرج_وكر_بروتوكول_وكر_باكيند_بروتوكول_بروسيس_دوكومينت` | `kreuzberg.ocr.protocol.OcrBackendProtocol.process_document` | دالة |
| `كريوزبيرج_وكر_بروتوكول_وكر_باكيند_بروتوكول_بروسيس_يماج` | `kreuzberg.ocr.protocol.OcrBackendProtocol.process_image` | دالة |
| `كريوزبيرج_وكر_بروتوكول_وكر_باكيند_بروتوكول_بروسيس_يماج_ملف` | `kreuzberg.ocr.protocol.OcrBackendProtocol.process_image_file` | دالة |
| `كريوزبيرج_وكر_بروتوكول_وكر_باكيند_بروتوكول_سوبورتس_دوكومينت_بروسيسينج` | `kreuzberg.ocr.protocol.OcrBackendProtocol.supports_document_processing` | دالة |
| `كريوزبيرج_وكر_بروتوكول_وكر_باكيند_بروتوكول_سوبورتيد_لانجواجيس` | `kreuzberg.ocr.protocol.OcrBackendProtocol.supported_languages` | دالة |
| `كريوزبيرج_وكر_بروتوكول_وكر_باكيند_بروتوكول_شوتدون` | `kreuzberg.ocr.protocol.OcrBackendProtocol.shutdown` | دالة |
| `كريوزبيرج_وكر_بروتوكول_وكر_باكيند_بروتوكول_ينيتياليز` | `kreuzberg.ocr.protocol.OcrBackendProtocol.initialize` | دالة |
| `كريوزبيرج_وكر_يسيوكر_يسي_OCR_باكيند` | `kreuzberg.ocr.easyocr.EasyOCRBackend` | دالة |
| `كريوزبيرج_وكر_يسيوكر_يسي_OCR_باكيند_اسم` | `kreuzberg.ocr.easyocr.EasyOCRBackend.name` | دالة |
| `كريوزبيرج_وكر_يسيوكر_يسي_OCR_باكيند_بروسيس_دوكومينت` | `kreuzberg.ocr.easyocr.EasyOCRBackend.process_document` | دالة |
| `كريوزبيرج_وكر_يسيوكر_يسي_OCR_باكيند_بروسيس_يماج` | `kreuzberg.ocr.easyocr.EasyOCRBackend.process_image` | دالة |
| `كريوزبيرج_وكر_يسيوكر_يسي_OCR_باكيند_بروسيس_يماج_ملف` | `kreuzberg.ocr.easyocr.EasyOCRBackend.process_image_file` | دالة |
| `كريوزبيرج_وكر_يسيوكر_يسي_OCR_باكيند_سوبورتس_دوكومينت_بروسيسينج` | `kreuzberg.ocr.easyocr.EasyOCRBackend.supports_document_processing` | دالة |
| `كريوزبيرج_وكر_يسيوكر_يسي_OCR_باكيند_سوبورتيد_لانجواجيس` | `kreuzberg.ocr.easyocr.EasyOCRBackend.supported_languages` | دالة |
| `كريوزبيرج_وكر_يسيوكر_يسي_OCR_باكيند_شوتدون` | `kreuzberg.ocr.easyocr.EasyOCRBackend.shutdown` | دالة |
| `كريوزبيرج_وكر_يسيوكر_يسي_OCR_باكيند_ينيتياليز` | `kreuzberg.ocr.easyocr.EasyOCRBackend.initialize` | دالة |
| `كريوزبيرج_ياك_بارامس` | `kreuzberg.YakeParams` | دالة |
| `كريوزبيرج_يكستراكت_بايتات` | `kreuzberg.extract_bytes` | دالة |
| `كريوزبيرج_يكستراكت_بايتات_تزامن` | `kreuzberg.extract_bytes_sync` | دالة |
| `كريوزبيرج_يكستراكت_ملف` | `kreuzberg.extract_file` | دالة |
| `كريوزبيرج_يكستراكت_ملف_تزامن` | `kreuzberg.extract_file_sync` | دالة |
| `كريوزبيرج_يكستراكتيد_تابل` | `kreuzberg.ExtractedTable` | دالة |
| `كريوزبيرج_يكستراكتيد_يماج` | `kreuzberg.ExtractedImage` | دالة |
| `كريوزبيرج_يكستراكتيون_إعداد` | `kreuzberg.ExtractionConfig` | دالة |
| `كريوزبيرج_يكستراكتيون_إعداد_ديسكوفير` | `kreuzberg.ExtractionConfig.discover` | دالة |
| `كريوزبيرج_يكستراكتيون_إعداد_فروم_ملف` | `kreuzberg.ExtractionConfig.from_file` | دالة |
| `كريوزبيرج_يكستراكتيون_نتيجة` | `kreuzberg.ExtractionResult` | دالة |
| `كريوزبيرج_يكستراكتيون_نتيجة_جلب_باج_عدد` | `kreuzberg.ExtractionResult.get_page_count` | دالة |
| `كريوزبيرج_يكستراكتيون_نتيجة_جلب_ديتيكتيد_لانجواج` | `kreuzberg.ExtractionResult.get_detected_language` | دالة |
| `كريوزبيرج_يكستراكتيون_نتيجة_جلب_مقطع_عدد` | `kreuzberg.ExtractionResult.get_chunk_count` | دالة |
| `كريوزبيرج_يكستراكتيون_نتيجة_جلب_ميتاداتا_فيلد` | `kreuzberg.ExtractionResult.get_metadata_field` | دالة |
| `كريوزبيرج_يكسيبتيونس_OCR_خطأ` | `kreuzberg.exceptions.OCRError` | دالة |
| `كريوزبيرج_يكسيبتيونس_بارسينج_خطأ` | `kreuzberg.exceptions.ParsingError` | دالة |
| `كريوزبيرج_يكسيبتيونس_بانيك_كونتيكست` | `kreuzberg.exceptions.PanicContext` | دالة |
| `كريوزبيرج_يكسيبتيونس_بانيك_كونتيكست_فروم_جسون` | `kreuzberg.exceptions.PanicContext.from_json` | دالة |
| `كريوزبيرج_يكسيبتيونس_بلوجين_خطأ` | `kreuzberg.exceptions.PluginError` | دالة |
| `كريوزبيرج_يكسيبتيونس_خطأ_كود` | `kreuzberg.exceptions.ErrorCode` | دالة |
| `كريوزبيرج_يكسيبتيونس_ذاكرة_مؤقتة_خطأ` | `kreuzberg.exceptions.CacheError` | دالة |
| `كريوزبيرج_يكسيبتيونس_فاليداتيون_خطأ` | `kreuzberg.exceptions.ValidationError` | دالة |
| `كريوزبيرج_يكسيبتيونس_كريوزبيرج_خطأ` | `kreuzberg.exceptions.KreuzbergError` | دالة |
| `كريوزبيرج_يكسيبتيونس_ميسينج_ديبيندينسي_خطأ` | `kreuzberg.exceptions.MissingDependencyError` | دالة |
| `كريوزبيرج_يكسيبتيونس_ميسينج_ديبيندينسي_خطأ_إنشاء_فور_باكاج` | `kreuzberg.exceptions.MissingDependencyError.create_for_package` | دالة |
| `كريوزبيرج_يكسيبتيونس_يكستراكتيون_كانسيليد_خطأ` | `kreuzberg.exceptions.ExtractionCancelledError` | دالة |
| `كريوزبيرج_يكسيبتيونس_يكستراكتيون_مهلة_خطأ` | `kreuzberg.exceptions.ExtractionTimeoutError` | دالة |
| `كريوزبيرج_يكسيبتيونس_يماج_بروسيسينج_خطأ` | `kreuzberg.exceptions.ImageProcessingError` | دالة |
| `كريوزبيرج_يماج_بريبروسيسينج_إعداد` | `kreuzberg.ImagePreprocessingConfig` | دالة |
| `كريوزبيرج_يماج_يكستراكتيون_إعداد` | `kreuzberg.ImageExtractionConfig` | دالة |
| `كريوزبيرج_يمبيد` | `kreuzberg.embed` | دالة |
| `كريوزبيرج_يمبيد_تزامن` | `kreuzberg.embed_sync` | دالة |
| `كريوزبيرج_يمبيدينج_إعداد` | `kreuzberg.EmbeddingConfig` | دالة |
| `كريوزبيرج_يمبيدينج_بريسيت` | `kreuzberg.EmbeddingPreset` | دالة |
| `كريوزبيرج_يمبيدينج_موديل_نوع` | `kreuzberg.EmbeddingModelType` | دالة |
| `كريوزبيرج_يمبيدينج_موديل_نوع_بريسيت` | `kreuzberg.EmbeddingModelType.preset` | دالة |
| `كريوزبيرج_يمبيدينج_موديل_نوع_كوستوم` | `kreuzberg.EmbeddingModelType.custom` | دالة |
| `كريوزبيرج_يمبيدينج_موديل_نوع_لم` | `kreuzberg.EmbeddingModelType.llm` | دالة |
| `كريوزبيرج_يميل_إعداد` | `kreuzberg.EmailConfig` | دالة |
| `كريوزبيرج_TYPE_تشيكينج` | `kreuzberg.TYPE_CHECKING` | ثابت |
| `كريوزبيرج_اوتبوت_فورمات_DJOT` | `kreuzberg.OutputFormat.DJOT` | ثابت |
| `كريوزبيرج_اوتبوت_فورمات_HTML` | `kreuzberg.OutputFormat.HTML` | ثابت |
| `كريوزبيرج_اوتبوت_فورمات_PLAIN` | `kreuzberg.OutputFormat.PLAIN` | ثابت |
| `كريوزبيرج_اوتبوت_فورمات_ستروكتوريد` | `kreuzberg.OutputFormat.STRUCTURED` | ثابت |
| `كريوزبيرج_اوتبوت_فورمات_ماركدون` | `kreuzberg.OutputFormat.MARKDOWN` | ثابت |
| `كريوزبيرج_بوستبروسيسورس_بروتوكول_TYPE_تشيكينج` | `kreuzberg.postprocessors.protocol.TYPE_CHECKING` | ثابت |
| `كريوزبيرج_نتيجة_فورمات_ونيفيد` | `kreuzberg.ResultFormat.UNIFIED` | ثابت |
| `كريوزبيرج_نتيجة_فورمات_يليمينت_BASED` | `kreuzberg.ResultFormat.ELEMENT_BASED` | ثابت |
| `كريوزبيرج_يكسيبتيونس_خطأ_كود_IO_ERROR` | `kreuzberg.exceptions.ErrorCode.IO_ERROR` | ثابت |
| `كريوزبيرج_يكسيبتيونس_خطأ_كود_OCR_ERROR` | `kreuzberg.exceptions.ErrorCode.OCR_ERROR` | ثابت |
| `كريوزبيرج_يكسيبتيونس_خطأ_كود_PANIC` | `kreuzberg.exceptions.ErrorCode.PANIC` | ثابت |
| `كريوزبيرج_يكسيبتيونس_خطأ_كود_بارسينج_ERROR` | `kreuzberg.exceptions.ErrorCode.PARSING_ERROR` | ثابت |
| `كريوزبيرج_يكسيبتيونس_خطأ_كود_جينيريك_ERROR` | `kreuzberg.exceptions.ErrorCode.GENERIC_ERROR` | ثابت |
| `كريوزبيرج_يكسيبتيونس_خطأ_كود_سوكسيس` | `kreuzberg.exceptions.ErrorCode.SUCCESS` | ثابت |
| `كريوزبيرج_يكسيبتيونس_خطأ_كود_كانسيليد` | `kreuzberg.exceptions.ErrorCode.CANCELLED` | ثابت |
| `كريوزبيرج_يكسيبتيونس_خطأ_كود_ميسينج_ديبيندينسي` | `kreuzberg.exceptions.ErrorCode.MISSING_DEPENDENCY` | ثابت |
| `كريوزبيرج_يكسيبتيونس_خطأ_كود_يمبيدينج` | `kreuzberg.exceptions.ErrorCode.EMBEDDING` | ثابت |
| `كريوزبيرج_يكسيبتيونس_خطأ_كود_ينفاليد_ارجومينت` | `kreuzberg.exceptions.ErrorCode.INVALID_ARGUMENT` | ثابت |
