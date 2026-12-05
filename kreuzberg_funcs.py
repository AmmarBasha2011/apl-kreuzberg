"""مولّد تلقائياً — مكتبة kreuzberg لـ APL.

مكتبة kreuzberg للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kreuzberg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KREUZBERG_FUNCS = {
    "كريوزبيرج_اكسيليراتيون_إعداد": "kreuzberg.AccelerationConfig",
    "كريوزبيرج_اوتبوت_فورمات": "kreuzberg.OutputFormat",
    "كريوزبيرج_باتش_يكستراكت_بايتات": "kreuzberg.batch_extract_bytes",
    "كريوزبيرج_باتش_يكستراكت_بايتات_تزامن": "kreuzberg.batch_extract_bytes_sync",
    "كريوزبيرج_باتش_يكستراكت_فيليس": "kreuzberg.batch_extract_files",
    "كريوزبيرج_باتش_يكستراكت_فيليس_تزامن": "kreuzberg.batch_extract_files_sync",
    "كريوزبيرج_باج_إعداد": "kreuzberg.PageConfig",
    "كريوزبيرج_بادل_وكر_إعداد": "kreuzberg.PaddleOcrConfig",
    "كريوزبيرج_بدف_إعداد": "kreuzberg.PdfConfig",
    "كريوزبيرج_بدف_باج_مكرر": "kreuzberg.PdfPageIterator",
    "كريوزبيرج_بوست_بروسيسور_إعداد": "kreuzberg.PostProcessorConfig",
    "كريوزبيرج_بوستبروسيسورس_بروتوكول_بوست_بروسيسور_بروتوكول": "kreuzberg.postprocessors.protocol.PostProcessorProtocol",
    "كريوزبيرج_بوستبروسيسورس_بروتوكول_بوست_بروسيسور_بروتوكول_اسم": "kreuzberg.postprocessors.protocol.PostProcessorProtocol.name",
    "كريوزبيرج_بوستبروسيسورس_بروتوكول_بوست_بروسيسور_بروتوكول_بروسيس": "kreuzberg.postprocessors.protocol.PostProcessorProtocol.process",
    "كريوزبيرج_بوستبروسيسورس_بروتوكول_بوست_بروسيسور_بروتوكول_بروسيسينج_ستاج": "kreuzberg.postprocessors.protocol.PostProcessorProtocol.processing_stage",
    "كريوزبيرج_بوستبروسيسورس_بروتوكول_بوست_بروسيسور_بروتوكول_شوتدون": "kreuzberg.postprocessors.protocol.PostProcessorProtocol.shutdown",
    "كريوزبيرج_بوستبروسيسورس_بروتوكول_بوست_بروسيسور_بروتوكول_ينيتياليز": "kreuzberg.postprocessors.protocol.PostProcessorProtocol.initialize",
    "كريوزبيرج_تري_سيتير_إعداد": "kreuzberg.TreeSitterConfig",
    "كريوزبيرج_تري_سيتير_بروسيس_إعداد": "kreuzberg.TreeSitterProcessConfig",
    "كريوزبيرج_تشونكينج_إعداد": "kreuzberg.ChunkingConfig",
    "كريوزبيرج_توكين_ريدوكتيون_إعداد": "kreuzberg.TokenReductionConfig",
    "كريوزبيرج_تيسيراكت_إعداد": "kreuzberg.TesseractConfig",
    "كريوزبيرج_جلب_آخر_خطأ_كود": "kreuzberg.get_last_error_code",
    "كريوزبيرج_جلب_خطأ_ديتيلس": "kreuzberg.get_error_details",
    "كريوزبيرج_حمّل_يكستراكتيون_إعداد_فروم_ملف": "kreuzberg.load_extraction_config_from_file",
    "كريوزبيرج_خطأ_كود_اسم": "kreuzberg.error_code_name",
    "كريوزبيرج_ديتيكت_ميم_نوع": "kreuzberg.detect_mime_type",
    "كريوزبيرج_ديتيكت_ميم_نوع_فروم_مسار": "kreuzberg.detect_mime_type_from_path",
    "كريوزبيرج_ديسكوفير_يكستراكتيون_إعداد": "kreuzberg.discover_extraction_config",
    "كريوزبيرج_راك_بارامس": "kreuzberg.RakeParams",
    "كريوزبيرج_ريجيستير_بوست_بروسيسور": "kreuzberg.register_post_processor",
    "كريوزبيرج_ريجيستير_فاليداتور": "kreuzberg.register_validator",
    "كريوزبيرج_ريجيستير_وكر_باكيند": "kreuzberg.register_ocr_backend",
    "كريوزبيرج_ريندير_بدف_باج": "kreuzberg.render_pdf_page",
    "كريوزبيرج_ستروكتوريد_يكستراكتيون_إعداد": "kreuzberg.StructuredExtractionConfig",
    "كريوزبيرج_كانسيلاتيون_توكين": "kreuzberg.CancellationToken",
    "كريوزبيرج_كانسيلاتيون_توكين_كانسيل": "kreuzberg.CancellationToken.cancel",
    "كريوزبيرج_كانسيلاتيون_توكين_هل_كانسيليد": "kreuzberg.CancellationToken.is_cancelled",
    "كريوزبيرج_كلاسيفي_خطأ": "kreuzberg.classify_error",
    "كريوزبيرج_كونتينت_صفّي_إعداد": "kreuzberg.ContentFilterConfig",
    "كريوزبيرج_كونكورينسي_إعداد": "kreuzberg.ConcurrencyConfig",
    "كريوزبيرج_كيورد_إعداد": "kreuzberg.KeywordConfig",
    "كريوزبيرج_كيورد_الجوريثم": "kreuzberg.KeywordAlgorithm",
    "كريوزبيرج_لانجواج_ديتيكتيون_إعداد": "kreuzberg.LanguageDetectionConfig",
    "كريوزبيرج_لم_إعداد": "kreuzberg.LlmConfig",
    "كريوزبيرج_لياوت_ديتيكتيون_إعداد": "kreuzberg.LayoutDetectionConfig",
    "كريوزبيرج_مقطع": "kreuzberg.Chunk",
    "كريوزبيرج_ملف_يكستراكتيون_إعداد": "kreuzberg.FileExtractionConfig",
    "كريوزبيرج_ميتاداتا": "kreuzberg.Metadata",
    "كريوزبيرج_نتيجة_فورمات": "kreuzberg.ResultFormat",
    "كريوزبيرج_هتمل_اوتبوت_إعداد": "kreuzberg.HtmlOutputConfig",
    "كريوزبيرج_هيرارتشي_إعداد": "kreuzberg.HierarchyConfig",
    "كريوزبيرج_وكر_إعداد": "kreuzberg.OcrConfig",
    "كريوزبيرج_وكر_بروتوكول_وكر_باكيند_بروتوكول": "kreuzberg.ocr.protocol.OcrBackendProtocol",
    "كريوزبيرج_وكر_بروتوكول_وكر_باكيند_بروتوكول_اسم": "kreuzberg.ocr.protocol.OcrBackendProtocol.name",
    "كريوزبيرج_وكر_بروتوكول_وكر_باكيند_بروتوكول_بروسيس_دوكومينت": "kreuzberg.ocr.protocol.OcrBackendProtocol.process_document",
    "كريوزبيرج_وكر_بروتوكول_وكر_باكيند_بروتوكول_بروسيس_يماج": "kreuzberg.ocr.protocol.OcrBackendProtocol.process_image",
    "كريوزبيرج_وكر_بروتوكول_وكر_باكيند_بروتوكول_بروسيس_يماج_ملف": "kreuzberg.ocr.protocol.OcrBackendProtocol.process_image_file",
    "كريوزبيرج_وكر_بروتوكول_وكر_باكيند_بروتوكول_سوبورتس_دوكومينت_بروسيسينج": "kreuzberg.ocr.protocol.OcrBackendProtocol.supports_document_processing",
    "كريوزبيرج_وكر_بروتوكول_وكر_باكيند_بروتوكول_سوبورتيد_لانجواجيس": "kreuzberg.ocr.protocol.OcrBackendProtocol.supported_languages",
    "كريوزبيرج_وكر_بروتوكول_وكر_باكيند_بروتوكول_شوتدون": "kreuzberg.ocr.protocol.OcrBackendProtocol.shutdown",
    "كريوزبيرج_وكر_بروتوكول_وكر_باكيند_بروتوكول_ينيتياليز": "kreuzberg.ocr.protocol.OcrBackendProtocol.initialize",
    "كريوزبيرج_وكر_يسيوكر_يسي_OCR_باكيند": "kreuzberg.ocr.easyocr.EasyOCRBackend",
    "كريوزبيرج_وكر_يسيوكر_يسي_OCR_باكيند_اسم": "kreuzberg.ocr.easyocr.EasyOCRBackend.name",
    "كريوزبيرج_وكر_يسيوكر_يسي_OCR_باكيند_بروسيس_دوكومينت": "kreuzberg.ocr.easyocr.EasyOCRBackend.process_document",
    "كريوزبيرج_وكر_يسيوكر_يسي_OCR_باكيند_بروسيس_يماج": "kreuzberg.ocr.easyocr.EasyOCRBackend.process_image",
    "كريوزبيرج_وكر_يسيوكر_يسي_OCR_باكيند_بروسيس_يماج_ملف": "kreuzberg.ocr.easyocr.EasyOCRBackend.process_image_file",
    "كريوزبيرج_وكر_يسيوكر_يسي_OCR_باكيند_سوبورتس_دوكومينت_بروسيسينج": "kreuzberg.ocr.easyocr.EasyOCRBackend.supports_document_processing",
    "كريوزبيرج_وكر_يسيوكر_يسي_OCR_باكيند_سوبورتيد_لانجواجيس": "kreuzberg.ocr.easyocr.EasyOCRBackend.supported_languages",
    "كريوزبيرج_وكر_يسيوكر_يسي_OCR_باكيند_شوتدون": "kreuzberg.ocr.easyocr.EasyOCRBackend.shutdown",
    "كريوزبيرج_وكر_يسيوكر_يسي_OCR_باكيند_ينيتياليز": "kreuzberg.ocr.easyocr.EasyOCRBackend.initialize",
    "كريوزبيرج_ياك_بارامس": "kreuzberg.YakeParams",
    "كريوزبيرج_يكستراكت_بايتات": "kreuzberg.extract_bytes",
    "كريوزبيرج_يكستراكت_بايتات_تزامن": "kreuzberg.extract_bytes_sync",
    "كريوزبيرج_يكستراكت_ملف": "kreuzberg.extract_file",
    "كريوزبيرج_يكستراكت_ملف_تزامن": "kreuzberg.extract_file_sync",
    "كريوزبيرج_يكستراكتيد_تابل": "kreuzberg.ExtractedTable",
    "كريوزبيرج_يكستراكتيد_يماج": "kreuzberg.ExtractedImage",
    "كريوزبيرج_يكستراكتيون_إعداد": "kreuzberg.ExtractionConfig",
    "كريوزبيرج_يكستراكتيون_إعداد_ديسكوفير": "kreuzberg.ExtractionConfig.discover",
    "كريوزبيرج_يكستراكتيون_إعداد_فروم_ملف": "kreuzberg.ExtractionConfig.from_file",
    "كريوزبيرج_يكستراكتيون_نتيجة": "kreuzberg.ExtractionResult",
    "كريوزبيرج_يكستراكتيون_نتيجة_جلب_باج_عدد": "kreuzberg.ExtractionResult.get_page_count",
    "كريوزبيرج_يكستراكتيون_نتيجة_جلب_ديتيكتيد_لانجواج": "kreuzberg.ExtractionResult.get_detected_language",
    "كريوزبيرج_يكستراكتيون_نتيجة_جلب_مقطع_عدد": "kreuzberg.ExtractionResult.get_chunk_count",
    "كريوزبيرج_يكستراكتيون_نتيجة_جلب_ميتاداتا_فيلد": "kreuzberg.ExtractionResult.get_metadata_field",
    "كريوزبيرج_يكسيبتيونس_OCR_خطأ": "kreuzberg.exceptions.OCRError",
    "كريوزبيرج_يكسيبتيونس_بارسينج_خطأ": "kreuzberg.exceptions.ParsingError",
    "كريوزبيرج_يكسيبتيونس_بانيك_كونتيكست": "kreuzberg.exceptions.PanicContext",
    "كريوزبيرج_يكسيبتيونس_بانيك_كونتيكست_فروم_جسون": "kreuzberg.exceptions.PanicContext.from_json",
    "كريوزبيرج_يكسيبتيونس_بلوجين_خطأ": "kreuzberg.exceptions.PluginError",
    "كريوزبيرج_يكسيبتيونس_خطأ_كود": "kreuzberg.exceptions.ErrorCode",
    "كريوزبيرج_يكسيبتيونس_ذاكرة_مؤقتة_خطأ": "kreuzberg.exceptions.CacheError",
    "كريوزبيرج_يكسيبتيونس_فاليداتيون_خطأ": "kreuzberg.exceptions.ValidationError",
    "كريوزبيرج_يكسيبتيونس_كريوزبيرج_خطأ": "kreuzberg.exceptions.KreuzbergError",
    "كريوزبيرج_يكسيبتيونس_ميسينج_ديبيندينسي_خطأ": "kreuzberg.exceptions.MissingDependencyError",
    "كريوزبيرج_يكسيبتيونس_ميسينج_ديبيندينسي_خطأ_إنشاء_فور_باكاج": "kreuzberg.exceptions.MissingDependencyError.create_for_package",
    "كريوزبيرج_يكسيبتيونس_يكستراكتيون_كانسيليد_خطأ": "kreuzberg.exceptions.ExtractionCancelledError",
    "كريوزبيرج_يكسيبتيونس_يكستراكتيون_مهلة_خطأ": "kreuzberg.exceptions.ExtractionTimeoutError",
    "كريوزبيرج_يكسيبتيونس_يماج_بروسيسينج_خطأ": "kreuzberg.exceptions.ImageProcessingError",
    "كريوزبيرج_يماج_بريبروسيسينج_إعداد": "kreuzberg.ImagePreprocessingConfig",
    "كريوزبيرج_يماج_يكستراكتيون_إعداد": "kreuzberg.ImageExtractionConfig",
    "كريوزبيرج_يمبيد": "kreuzberg.embed",
    "كريوزبيرج_يمبيد_تزامن": "kreuzberg.embed_sync",
    "كريوزبيرج_يمبيدينج_إعداد": "kreuzberg.EmbeddingConfig",
    "كريوزبيرج_يمبيدينج_بريسيت": "kreuzberg.EmbeddingPreset",
    "كريوزبيرج_يمبيدينج_موديل_نوع": "kreuzberg.EmbeddingModelType",
    "كريوزبيرج_يمبيدينج_موديل_نوع_بريسيت": "kreuzberg.EmbeddingModelType.preset",
    "كريوزبيرج_يمبيدينج_موديل_نوع_كوستوم": "kreuzberg.EmbeddingModelType.custom",
    "كريوزبيرج_يمبيدينج_موديل_نوع_لم": "kreuzberg.EmbeddingModelType.llm",
    "كريوزبيرج_يميل_إعداد": "kreuzberg.EmailConfig",
}

KREUZBERG_CONSTS = {
    "كريوزبيرج_TYPE_تشيكينج": "kreuzberg.TYPE_CHECKING",
    "كريوزبيرج_اوتبوت_فورمات_DJOT": "kreuzberg.OutputFormat.DJOT",
    "كريوزبيرج_اوتبوت_فورمات_HTML": "kreuzberg.OutputFormat.HTML",
    "كريوزبيرج_اوتبوت_فورمات_PLAIN": "kreuzberg.OutputFormat.PLAIN",
    "كريوزبيرج_اوتبوت_فورمات_ستروكتوريد": "kreuzberg.OutputFormat.STRUCTURED",
    "كريوزبيرج_اوتبوت_فورمات_ماركدون": "kreuzberg.OutputFormat.MARKDOWN",
    "كريوزبيرج_بوستبروسيسورس_بروتوكول_TYPE_تشيكينج": "kreuzberg.postprocessors.protocol.TYPE_CHECKING",
    "كريوزبيرج_نتيجة_فورمات_ونيفيد": "kreuzberg.ResultFormat.UNIFIED",
    "كريوزبيرج_نتيجة_فورمات_يليمينت_BASED": "kreuzberg.ResultFormat.ELEMENT_BASED",
    "كريوزبيرج_يكسيبتيونس_خطأ_كود_IO_ERROR": "kreuzberg.exceptions.ErrorCode.IO_ERROR",
    "كريوزبيرج_يكسيبتيونس_خطأ_كود_OCR_ERROR": "kreuzberg.exceptions.ErrorCode.OCR_ERROR",
    "كريوزبيرج_يكسيبتيونس_خطأ_كود_PANIC": "kreuzberg.exceptions.ErrorCode.PANIC",
    "كريوزبيرج_يكسيبتيونس_خطأ_كود_بارسينج_ERROR": "kreuzberg.exceptions.ErrorCode.PARSING_ERROR",
    "كريوزبيرج_يكسيبتيونس_خطأ_كود_جينيريك_ERROR": "kreuzberg.exceptions.ErrorCode.GENERIC_ERROR",
    "كريوزبيرج_يكسيبتيونس_خطأ_كود_سوكسيس": "kreuzberg.exceptions.ErrorCode.SUCCESS",
    "كريوزبيرج_يكسيبتيونس_خطأ_كود_كانسيليد": "kreuzberg.exceptions.ErrorCode.CANCELLED",
    "كريوزبيرج_يكسيبتيونس_خطأ_كود_ميسينج_ديبيندينسي": "kreuzberg.exceptions.ErrorCode.MISSING_DEPENDENCY",
    "كريوزبيرج_يكسيبتيونس_خطأ_كود_يمبيدينج": "kreuzberg.exceptions.ErrorCode.EMBEDDING",
    "كريوزبيرج_يكسيبتيونس_خطأ_كود_ينفاليد_ارجومينت": "kreuzberg.exceptions.ErrorCode.INVALID_ARGUMENT",
}

IMPORT_MODULES = ['kreuzberg', 'kreuzberg.exceptions', 'kreuzberg.ocr.easyocr', 'kreuzberg.ocr.protocol', 'kreuzberg.postprocessors.protocol']
IMPORT_CHECK = r"(?<![\w.])(?:kreuzberg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KREUZBERG_HELP = [
    "# kreuzberg - مكتبة kreuzberg للغة APL",
]

_KREUZBERG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kreuzberg_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KREUZBERG_CONSTS:
        return KREUZBERG_CONSTS[word]
    if word in KREUZBERG_FUNCS:
        return KREUZBERG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KREUZBERG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KREUZBERG_TOKEN.sub(_kreuzberg_replace, text)
