"""مولّد تلقائياً — مكتبة minisbd لـ APL.

مكتبة minisbd للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية minisbd، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MINISBD_FUNCS = {
    "مينيسبد_مودوليس_بيانات_توكينيزاتيون_داتاسيت": "minisbd.modules.data.TokenizationDataset",
    "مينيسبد_مودوليس_بيانات_توكينيزاتيون_داتاسيت_ادفانك_ولد_باتش": "minisbd.modules.data.TokenizationDataset.advance_old_batch",
    "مينيسبد_مودوليس_بيانات_توكينيزاتيون_داتاسيت_بارا_إلى_سينتينسيس": "minisbd.modules.data.TokenizationDataset.para_to_sentences",
    "مينيسبد_مودوليس_بيانات_توكينيزاتيون_داتاسيت_لابيلس": "minisbd.modules.data.TokenizationDataset.labels",
    "مينيسبد_مودوليس_بيانات_توكينيزاتيون_داتاسيت_يكستراكت_قاموس_فيت": "minisbd.modules.data.TokenizationDataset.extract_dict_feat",
    "مينيسبد_مودوليس_بيانات_رتّب_ويث_ينديسيس": "minisbd.modules.data.sort_with_indices",
    "مينيسبد_مودوليس_بيانات_صفّي_كونسيكوتيف_وهيتيسباسيس": "minisbd.modules.data.filter_consecutive_whitespaces",
    "مينيسبد_مودوليس_بيانات_مرتب_داتاسيت": "minisbd.modules.data.SortedDataset",
    "مينيسبد_مودوليس_بيانات_مرتب_داتاسيت_كولات": "minisbd.modules.data.SortedDataset.collate",
    "مينيسبد_مودوليس_بيانات_مرتب_داتاسيت_ونسورت": "minisbd.modules.data.SortedDataset.unsort",
    "مينيسبد_مودوليس_بيانات_ونسورت": "minisbd.modules.data.unsort",
    "مينيسبد_مودوليس_ديكتيوناري_إنشاء_ديكتيوناري": "minisbd.modules.dictionary.create_dictionary",
    "مينيسبد_مودوليس_فوكاب_أساس_فوكاب": "minisbd.modules.vocab.BaseVocab",
    "مينيسبد_مودوليس_فوكاب_أساس_فوكاب_بويلد_فوكاب": "minisbd.modules.vocab.BaseVocab.build_vocab",
    "مينيسبد_مودوليس_فوكاب_أساس_فوكاب_حالة_قاموس": "minisbd.modules.vocab.BaseVocab.state_dict",
    "مينيسبد_مودوليس_فوكاب_أساس_فوكاب_حمّل_حالة_قاموس": "minisbd.modules.vocab.BaseVocab.load_state_dict",
    "مينيسبد_مودوليس_فوكاب_أساس_فوكاب_طبّق": "minisbd.modules.vocab.BaseVocab.map",
    "مينيسبد_مودوليس_فوكاب_أساس_فوكاب_نورماليز_ونيت": "minisbd.modules.vocab.BaseVocab.normalize_unit",
    "مينيسبد_مودوليس_فوكاب_أساس_فوكاب_ونماب": "minisbd.modules.vocab.BaseVocab.unmap",
    "مينيسبد_مودوليس_فوكاب_أساس_فوكاب_ونيت_2_يد": "minisbd.modules.vocab.BaseVocab.unit2id",
    "مينيسبد_مودوليس_فوكاب_أساس_فوكاب_يد_2_ونيت": "minisbd.modules.vocab.BaseVocab.id2unit",
    "مينيسبد_مودوليس_فوكاب_فوكاب": "minisbd.modules.vocab.Vocab",
    "مينيسبد_مودوليس_فوكاب_فوكاب_بويلد_فوكاب": "minisbd.modules.vocab.Vocab.build_vocab",
    "مينيسبد_مودوليس_فوكاب_فوكاب_نورماليز_توكين": "minisbd.modules.vocab.Vocab.normalize_token",
    "مينيسبد_مودوليس_فوكاب_فوكاب_نورماليز_ونيت": "minisbd.modules.vocab.Vocab.normalize_unit",
    "مينيسبد_مودوليس_ينفيرينك_اوتبوت_بريديكتيونس": "minisbd.modules.inference.output_predictions",
    "مينيسبد_مودوليس_ينفيرينك_بروسيس_سينتينك": "minisbd.modules.inference.process_sentence",
    "مينيسبد_مودوليس_ينفيرينك_بريديكت": "minisbd.modules.inference.predict",
    "مينيسبد_مودوليس_ينفيرينك_جد_سبانس": "minisbd.modules.inference.find_spans",
    "مينيسبد_مودوليس_ينفيرينك_جلب_سينتينسيس": "minisbd.modules.inference.get_sentences",
    "مينيسبد_مودوليس_ينفيرينك_جلب_ونكس_باتشيس": "minisbd.modules.inference.get_onnx_batches",
    "مينيسبد_مودوليس_ينفيرينك_حدّث_بريد_ريجيكس": "minisbd.modules.inference.update_pred_regex",
    "مينيسبد_مودوليس_ينفيرينك_ديكود_بريديكتيونس": "minisbd.modules.inference.decode_predictions",
    "مينيسبد_مودوليس_ينفيرينك_ونكس_بريديكت": "minisbd.modules.inference.onnx_predict",
    "مينيسبد_موديلس_جلب_موديل_ملف": "minisbd.models.get_model_file",
    "مينيسبد_موديلس_جلب_وسير_ذاكرة_مؤقتة_دير": "minisbd.models.get_user_cache_dir",
    "مينيسبد_موديلس_دونلود_موديلس": "minisbd.models.download_models",
    "مينيسبد_موديلس_قائمة_موديلس": "minisbd.models.list_models",
    "مينيسبد_مينيسبد_SB_ديتيكت": "minisbd.minisbd.SBDetect",
    "مينيسبد_مينيسبد_SB_ديتيكت_سينتينسيس": "minisbd.minisbd.SBDetect.sentences",
    "مينيسبد_ينفيرينك_إنشاء_سيسيون": "minisbd.inference.create_session",
}

MINISBD_CONSTS = {
    "مينيسبد_مودوليس_EMAIL_RAW_RE": "minisbd.modules.EMAIL_RAW_RE",
    "مينيسبد_مودوليس_EMPTY": "minisbd.modules.EMPTY",
    "مينيسبد_مودوليس_EMPTY_ID": "minisbd.modules.EMPTY_ID",
    "مينيسبد_مودوليس_END_CHAR": "minisbd.modules.END_CHAR",
    "مينيسبد_مودوليس_ID": "minisbd.modules.ID",
    "مينيسبد_مودوليس_MAX_SEQ_طول_افتراضي": "minisbd.modules.MAX_SEQ_LENGTH_DEFAULT",
    "مينيسبد_مودوليس_MISC": "minisbd.modules.MISC",
    "مينيسبد_مودوليس_PAD": "minisbd.modules.PAD",
    "مينيسبد_مودوليس_PAD_ID": "minisbd.modules.PAD_ID",
    "مينيسبد_مودوليس_ROOT": "minisbd.modules.ROOT",
    "مينيسبد_مودوليس_ROOT_ID": "minisbd.modules.ROOT_ID",
    "مينيسبد_مودوليس_START_CHAR": "minisbd.modules.START_CHAR",
    "مينيسبد_مودوليس_TEXT": "minisbd.modules.TEXT",
    "مينيسبد_مودوليس_UNK": "minisbd.modules.UNK",
    "مينيسبد_مودوليس_UNK_ID": "minisbd.modules.UNK_ID",
    "مينيسبد_مودوليس_URL_RAW_RE": "minisbd.modules.URL_RAW_RE",
    "مينيسبد_مودوليس_VOCAB_بريفيكس_SIZE": "minisbd.modules.VOCAB_PREFIX_SIZE",
    "مينيسبد_مودوليس_فوكاب_EMPTY": "minisbd.modules.vocab.EMPTY",
    "مينيسبد_مودوليس_فوكاب_EMPTY_ID": "minisbd.modules.vocab.EMPTY_ID",
    "مينيسبد_مودوليس_فوكاب_PAD": "minisbd.modules.vocab.PAD",
    "مينيسبد_مودوليس_فوكاب_PAD_ID": "minisbd.modules.vocab.PAD_ID",
    "مينيسبد_مودوليس_فوكاب_ROOT": "minisbd.modules.vocab.ROOT",
    "مينيسبد_مودوليس_فوكاب_ROOT_ID": "minisbd.modules.vocab.ROOT_ID",
    "مينيسبد_مودوليس_فوكاب_UNK": "minisbd.modules.vocab.UNK",
    "مينيسبد_مودوليس_فوكاب_UNK_ID": "minisbd.modules.vocab.UNK_ID",
    "مينيسبد_مودوليس_فوكاب_VOCAB_بريفيكس_SIZE": "minisbd.modules.vocab.VOCAB_PREFIX_SIZE",
    "مينيسبد_مودوليس_ينفيرينك_EMAIL_RAW_RE": "minisbd.modules.inference.EMAIL_RAW_RE",
    "مينيسبد_مودوليس_ينفيرينك_END_CHAR": "minisbd.modules.inference.END_CHAR",
    "مينيسبد_مودوليس_ينفيرينك_ID": "minisbd.modules.inference.ID",
    "مينيسبد_مودوليس_ينفيرينك_MAX_SEQ_طول_افتراضي": "minisbd.modules.inference.MAX_SEQ_LENGTH_DEFAULT",
    "مينيسبد_مودوليس_ينفيرينك_MISC": "minisbd.modules.inference.MISC",
    "مينيسبد_مودوليس_ينفيرينك_START_CHAR": "minisbd.modules.inference.START_CHAR",
    "مينيسبد_مودوليس_ينفيرينك_TEXT": "minisbd.modules.inference.TEXT",
    "مينيسبد_مودوليس_ينفيرينك_URL_RAW_RE": "minisbd.modules.inference.URL_RAW_RE",
    "مينيسبد_موديلس_REPO_URL": "minisbd.models.REPO_URL",
}

IMPORT_MODULES = ['minisbd', 'minisbd.inference', 'minisbd.minisbd', 'minisbd.models', 'minisbd.modules', 'minisbd.modules.data', 'minisbd.modules.dictionary', 'minisbd.modules.inference', 'minisbd.modules.vocab']
IMPORT_CHECK = r"(?<![\w.])(?:minisbd)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MINISBD_HELP = [
    "# minisbd - مكتبة minisbd للغة APL",
]

_MINISBD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _minisbd_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MINISBD_CONSTS:
        return MINISBD_CONSTS[word]
    if word in MINISBD_FUNCS:
        return MINISBD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MINISBD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MINISBD_TOKEN.sub(_minisbd_replace, text)
