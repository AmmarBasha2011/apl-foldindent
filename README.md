# مكتبة foldindent للغة APL

مكتبة foldindent للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `foldindent`.

## التثبيت

```
عمار مكتبة تحميل foldindent
```

أو من داخل مشروعك:

```apl
استورد foldindent
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `foldindent`، فلازم تكون متسطبة:

```
pip install foldindent
```

## الكلمات اللي بتضيفها

**27 عنصراً عربياً** (الدوال: 27، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فولديندينت_بارس_يندينتيد` | `foldindent.parse_indented` | دالة |
| `فولديندينت_تري` | `foldindent.Tree` | دالة |
| `فولديندينت_تري_اكتيون_التالي_سيبلينج` | `foldindent.Tree.action_next_sibling` | دالة |
| `فولديندينت_تري_اكتيون_بريف_سيبلينج` | `foldindent.Tree.action_prev_sibling` | دالة |
| `فولديندينت_تري_اكتيون_جو_إلى_بارينت` | `foldindent.Tree.action_go_to_parent` | دالة |
| `فولديندينت_تري_اكتيون_ريكورس_اطوِ` | `foldindent.Tree.action_recurse_collapse` | دالة |
| `فولديندينت_تري_اكتيون_ريكورس_يكسباند` | `foldindent.Tree.action_recurse_expand` | دالة |
| `فولديندينت_تري_اكتيون_فولد_كورينت` | `foldindent.Tree.action_fold_current` | دالة |
| `فولديندينت_تري_اكتيون_يكسباند_كورينت` | `foldindent.Tree.action_expand_current` | دالة |
| `فولديندينت_سيرتشير` | `foldindent.Searcher` | دالة |
| `فولديندينت_سيرتشير_التالي` | `foldindent.Searcher.next` | دالة |
| `فولديندينت_سيرتشير_بريفياوس` | `foldindent.Searcher.previous` | دالة |
| `فولديندينت_فولد_اب` | `foldindent.FoldApp` | دالة |
| `فولديندينت_فولد_اب_اكتيون_توجل_دارك` | `foldindent.FoldApp.action_toggle_dark` | دالة |
| `فولديندينت_فولد_اب_اكتيون_سيرتش` | `foldindent.FoldApp.action_search` | دالة |
| `فولديندينت_فولد_اب_اكتيون_سيرتش_التالي` | `foldindent.FoldApp.action_search_next` | دالة |
| `فولديندينت_فولد_اب_اكتيون_سيرتش_بريفياوس` | `foldindent.FoldApp.action_search_previous` | دالة |
| `فولديندينت_فولد_اب_اكتيون_كويت` | `foldindent.FoldApp.action_quit` | دالة |
| `فولديندينت_فولد_اب_عند_ماونت` | `foldindent.FoldApp.on_mount` | دالة |
| `فولديندينت_فولد_اب_فيد` | `foldindent.FoldApp.feed` | دالة |
| `فولديندينت_فولد_اب_كومبوس` | `foldindent.FoldApp.compose` | دالة |
| `فولديندينت_مين` | `foldindent.main` | دالة |
| `فولديندينت_نود` | `foldindent.Node` | دالة |
| `فولديندينت_ينبوت_سكرين` | `foldindent.InputScreen` | دالة |
| `فولديندينت_ينبوت_سكرين_اكتيون_كانسيل` | `foldindent.InputScreen.action_cancel` | دالة |
| `فولديندينت_ينبوت_سكرين_عند_ينبوت_سوبميتيد` | `foldindent.InputScreen.on_input_submitted` | دالة |
| `فولديندينت_ينبوت_سكرين_كومبوس` | `foldindent.InputScreen.compose` | دالة |
