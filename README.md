Last updated: 2026-12-05

# مكتبة minisbd للغة APL

مكتبة minisbd للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `minisbd`.

## التثبيت

```
عمار مكتبة تحميل minisbd
```

أو من داخل مشروعك:

```apl
استورد minisbd
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `minisbd`، فلازم تكون متسطبة:

```
pip install minisbd
```

## الكلمات اللي بتضيفها

**76 عنصراً عربياً** (الدوال: 41، الثوابت: 35).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مينيسبد_مودوليس_بيانات_توكينيزاتيون_داتاسيت` | `minisbd.modules.data.TokenizationDataset` | دالة |
| `مينيسبد_مودوليس_بيانات_توكينيزاتيون_داتاسيت_ادفانك_ولد_باتش` | `minisbd.modules.data.TokenizationDataset.advance_old_batch` | دالة |
| `مينيسبد_مودوليس_بيانات_توكينيزاتيون_داتاسيت_بارا_إلى_سينتينسيس` | `minisbd.modules.data.TokenizationDataset.para_to_sentences` | دالة |
| `مينيسبد_مودوليس_بيانات_توكينيزاتيون_داتاسيت_لابيلس` | `minisbd.modules.data.TokenizationDataset.labels` | دالة |
| `مينيسبد_مودوليس_بيانات_توكينيزاتيون_داتاسيت_يكستراكت_قاموس_فيت` | `minisbd.modules.data.TokenizationDataset.extract_dict_feat` | دالة |
| `مينيسبد_مودوليس_بيانات_رتّب_ويث_ينديسيس` | `minisbd.modules.data.sort_with_indices` | دالة |
| `مينيسبد_مودوليس_بيانات_صفّي_كونسيكوتيف_وهيتيسباسيس` | `minisbd.modules.data.filter_consecutive_whitespaces` | دالة |
| `مينيسبد_مودوليس_بيانات_مرتب_داتاسيت` | `minisbd.modules.data.SortedDataset` | دالة |
| `مينيسبد_مودوليس_بيانات_مرتب_داتاسيت_كولات` | `minisbd.modules.data.SortedDataset.collate` | دالة |
| `مينيسبد_مودوليس_بيانات_مرتب_داتاسيت_ونسورت` | `minisbd.modules.data.SortedDataset.unsort` | دالة |
| `مينيسبد_مودوليس_بيانات_ونسورت` | `minisbd.modules.data.unsort` | دالة |
| `مينيسبد_مودوليس_ديكتيوناري_إنشاء_ديكتيوناري` | `minisbd.modules.dictionary.create_dictionary` | دالة |
| `مينيسبد_مودوليس_فوكاب_أساس_فوكاب` | `minisbd.modules.vocab.BaseVocab` | دالة |
| `مينيسبد_مودوليس_فوكاب_أساس_فوكاب_بويلد_فوكاب` | `minisbd.modules.vocab.BaseVocab.build_vocab` | دالة |
| `مينيسبد_مودوليس_فوكاب_أساس_فوكاب_حالة_قاموس` | `minisbd.modules.vocab.BaseVocab.state_dict` | دالة |
| `مينيسبد_مودوليس_فوكاب_أساس_فوكاب_حمّل_حالة_قاموس` | `minisbd.modules.vocab.BaseVocab.load_state_dict` | دالة |
| `مينيسبد_مودوليس_فوكاب_أساس_فوكاب_طبّق` | `minisbd.modules.vocab.BaseVocab.map` | دالة |
| `مينيسبد_مودوليس_فوكاب_أساس_فوكاب_نورماليز_ونيت` | `minisbd.modules.vocab.BaseVocab.normalize_unit` | دالة |
| `مينيسبد_مودوليس_فوكاب_أساس_فوكاب_ونماب` | `minisbd.modules.vocab.BaseVocab.unmap` | دالة |
| `مينيسبد_مودوليس_فوكاب_أساس_فوكاب_ونيت_2_يد` | `minisbd.modules.vocab.BaseVocab.unit2id` | دالة |
| `مينيسبد_مودوليس_فوكاب_أساس_فوكاب_يد_2_ونيت` | `minisbd.modules.vocab.BaseVocab.id2unit` | دالة |
| `مينيسبد_مودوليس_فوكاب_فوكاب` | `minisbd.modules.vocab.Vocab` | دالة |
| `مينيسبد_مودوليس_فوكاب_فوكاب_بويلد_فوكاب` | `minisbd.modules.vocab.Vocab.build_vocab` | دالة |
| `مينيسبد_مودوليس_فوكاب_فوكاب_نورماليز_توكين` | `minisbd.modules.vocab.Vocab.normalize_token` | دالة |
| `مينيسبد_مودوليس_فوكاب_فوكاب_نورماليز_ونيت` | `minisbd.modules.vocab.Vocab.normalize_unit` | دالة |
| `مينيسبد_مودوليس_ينفيرينك_اوتبوت_بريديكتيونس` | `minisbd.modules.inference.output_predictions` | دالة |
| `مينيسبد_مودوليس_ينفيرينك_بروسيس_سينتينك` | `minisbd.modules.inference.process_sentence` | دالة |
| `مينيسبد_مودوليس_ينفيرينك_بريديكت` | `minisbd.modules.inference.predict` | دالة |
| `مينيسبد_مودوليس_ينفيرينك_جد_سبانس` | `minisbd.modules.inference.find_spans` | دالة |
| `مينيسبد_مودوليس_ينفيرينك_جلب_سينتينسيس` | `minisbd.modules.inference.get_sentences` | دالة |
| `مينيسبد_مودوليس_ينفيرينك_جلب_ونكس_باتشيس` | `minisbd.modules.inference.get_onnx_batches` | دالة |
| `مينيسبد_مودوليس_ينفيرينك_حدّث_بريد_ريجيكس` | `minisbd.modules.inference.update_pred_regex` | دالة |
| `مينيسبد_مودوليس_ينفيرينك_ديكود_بريديكتيونس` | `minisbd.modules.inference.decode_predictions` | دالة |
| `مينيسبد_مودوليس_ينفيرينك_ونكس_بريديكت` | `minisbd.modules.inference.onnx_predict` | دالة |
| `مينيسبد_موديلس_جلب_موديل_ملف` | `minisbd.models.get_model_file` | دالة |
| `مينيسبد_موديلس_جلب_وسير_ذاكرة_مؤقتة_دير` | `minisbd.models.get_user_cache_dir` | دالة |
| `مينيسبد_موديلس_دونلود_موديلس` | `minisbd.models.download_models` | دالة |
| `مينيسبد_موديلس_قائمة_موديلس` | `minisbd.models.list_models` | دالة |
| `مينيسبد_مينيسبد_SB_ديتيكت` | `minisbd.minisbd.SBDetect` | دالة |
| `مينيسبد_مينيسبد_SB_ديتيكت_سينتينسيس` | `minisbd.minisbd.SBDetect.sentences` | دالة |
| `مينيسبد_ينفيرينك_إنشاء_سيسيون` | `minisbd.inference.create_session` | دالة |
| `مينيسبد_مودوليس_EMAIL_RAW_RE` | `minisbd.modules.EMAIL_RAW_RE` | ثابت |
| `مينيسبد_مودوليس_EMPTY` | `minisbd.modules.EMPTY` | ثابت |
| `مينيسبد_مودوليس_EMPTY_ID` | `minisbd.modules.EMPTY_ID` | ثابت |
| `مينيسبد_مودوليس_END_CHAR` | `minisbd.modules.END_CHAR` | ثابت |
| `مينيسبد_مودوليس_ID` | `minisbd.modules.ID` | ثابت |
| `مينيسبد_مودوليس_MAX_SEQ_طول_افتراضي` | `minisbd.modules.MAX_SEQ_LENGTH_DEFAULT` | ثابت |
| `مينيسبد_مودوليس_MISC` | `minisbd.modules.MISC` | ثابت |
| `مينيسبد_مودوليس_PAD` | `minisbd.modules.PAD` | ثابت |
| `مينيسبد_مودوليس_PAD_ID` | `minisbd.modules.PAD_ID` | ثابت |
| `مينيسبد_مودوليس_ROOT` | `minisbd.modules.ROOT` | ثابت |
| `مينيسبد_مودوليس_ROOT_ID` | `minisbd.modules.ROOT_ID` | ثابت |
| `مينيسبد_مودوليس_START_CHAR` | `minisbd.modules.START_CHAR` | ثابت |
| `مينيسبد_مودوليس_TEXT` | `minisbd.modules.TEXT` | ثابت |
| `مينيسبد_مودوليس_UNK` | `minisbd.modules.UNK` | ثابت |
| `مينيسبد_مودوليس_UNK_ID` | `minisbd.modules.UNK_ID` | ثابت |
| `مينيسبد_مودوليس_URL_RAW_RE` | `minisbd.modules.URL_RAW_RE` | ثابت |
| `مينيسبد_مودوليس_VOCAB_بريفيكس_SIZE` | `minisbd.modules.VOCAB_PREFIX_SIZE` | ثابت |
| `مينيسبد_مودوليس_فوكاب_EMPTY` | `minisbd.modules.vocab.EMPTY` | ثابت |
| `مينيسبد_مودوليس_فوكاب_EMPTY_ID` | `minisbd.modules.vocab.EMPTY_ID` | ثابت |
| `مينيسبد_مودوليس_فوكاب_PAD` | `minisbd.modules.vocab.PAD` | ثابت |
| `مينيسبد_مودوليس_فوكاب_PAD_ID` | `minisbd.modules.vocab.PAD_ID` | ثابت |
| `مينيسبد_مودوليس_فوكاب_ROOT` | `minisbd.modules.vocab.ROOT` | ثابت |
| `مينيسبد_مودوليس_فوكاب_ROOT_ID` | `minisbd.modules.vocab.ROOT_ID` | ثابت |
| `مينيسبد_مودوليس_فوكاب_UNK` | `minisbd.modules.vocab.UNK` | ثابت |
| `مينيسبد_مودوليس_فوكاب_UNK_ID` | `minisbd.modules.vocab.UNK_ID` | ثابت |
| `مينيسبد_مودوليس_فوكاب_VOCAB_بريفيكس_SIZE` | `minisbd.modules.vocab.VOCAB_PREFIX_SIZE` | ثابت |
| `مينيسبد_مودوليس_ينفيرينك_EMAIL_RAW_RE` | `minisbd.modules.inference.EMAIL_RAW_RE` | ثابت |
| `مينيسبد_مودوليس_ينفيرينك_END_CHAR` | `minisbd.modules.inference.END_CHAR` | ثابت |
| `مينيسبد_مودوليس_ينفيرينك_ID` | `minisbd.modules.inference.ID` | ثابت |
| `مينيسبد_مودوليس_ينفيرينك_MAX_SEQ_طول_افتراضي` | `minisbd.modules.inference.MAX_SEQ_LENGTH_DEFAULT` | ثابت |
| `مينيسبد_مودوليس_ينفيرينك_MISC` | `minisbd.modules.inference.MISC` | ثابت |
| `مينيسبد_مودوليس_ينفيرينك_START_CHAR` | `minisbd.modules.inference.START_CHAR` | ثابت |
| `مينيسبد_مودوليس_ينفيرينك_TEXT` | `minisbd.modules.inference.TEXT` | ثابت |
| `مينيسبد_مودوليس_ينفيرينك_URL_RAW_RE` | `minisbd.modules.inference.URL_RAW_RE` | ثابت |
| `مينيسبد_موديلس_REPO_URL` | `minisbd.models.REPO_URL` | ثابت |
