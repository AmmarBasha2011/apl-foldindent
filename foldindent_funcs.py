"""مولّد تلقائياً — مكتبة foldindent لـ APL.

مكتبة foldindent للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية foldindent، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FOLDINDENT_FUNCS = {
    "فولديندينت_بارس_يندينتيد": "foldindent.parse_indented",
    "فولديندينت_تري": "foldindent.Tree",
    "فولديندينت_تري_اكتيون_التالي_سيبلينج": "foldindent.Tree.action_next_sibling",
    "فولديندينت_تري_اكتيون_بريف_سيبلينج": "foldindent.Tree.action_prev_sibling",
    "فولديندينت_تري_اكتيون_جو_إلى_بارينت": "foldindent.Tree.action_go_to_parent",
    "فولديندينت_تري_اكتيون_ريكورس_اطوِ": "foldindent.Tree.action_recurse_collapse",
    "فولديندينت_تري_اكتيون_ريكورس_يكسباند": "foldindent.Tree.action_recurse_expand",
    "فولديندينت_تري_اكتيون_فولد_كورينت": "foldindent.Tree.action_fold_current",
    "فولديندينت_تري_اكتيون_يكسباند_كورينت": "foldindent.Tree.action_expand_current",
    "فولديندينت_سيرتشير": "foldindent.Searcher",
    "فولديندينت_سيرتشير_التالي": "foldindent.Searcher.next",
    "فولديندينت_سيرتشير_بريفياوس": "foldindent.Searcher.previous",
    "فولديندينت_فولد_اب": "foldindent.FoldApp",
    "فولديندينت_فولد_اب_اكتيون_توجل_دارك": "foldindent.FoldApp.action_toggle_dark",
    "فولديندينت_فولد_اب_اكتيون_سيرتش": "foldindent.FoldApp.action_search",
    "فولديندينت_فولد_اب_اكتيون_سيرتش_التالي": "foldindent.FoldApp.action_search_next",
    "فولديندينت_فولد_اب_اكتيون_سيرتش_بريفياوس": "foldindent.FoldApp.action_search_previous",
    "فولديندينت_فولد_اب_اكتيون_كويت": "foldindent.FoldApp.action_quit",
    "فولديندينت_فولد_اب_عند_ماونت": "foldindent.FoldApp.on_mount",
    "فولديندينت_فولد_اب_فيد": "foldindent.FoldApp.feed",
    "فولديندينت_فولد_اب_كومبوس": "foldindent.FoldApp.compose",
    "فولديندينت_مين": "foldindent.main",
    "فولديندينت_نود": "foldindent.Node",
    "فولديندينت_ينبوت_سكرين": "foldindent.InputScreen",
    "فولديندينت_ينبوت_سكرين_اكتيون_كانسيل": "foldindent.InputScreen.action_cancel",
    "فولديندينت_ينبوت_سكرين_عند_ينبوت_سوبميتيد": "foldindent.InputScreen.on_input_submitted",
    "فولديندينت_ينبوت_سكرين_كومبوس": "foldindent.InputScreen.compose",
}

FOLDINDENT_CONSTS = {
}

IMPORT_MODULES = ['foldindent']
IMPORT_CHECK = r"(?<![\w.])(?:foldindent)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FOLDINDENT_HELP = [
    "# foldindent - مكتبة foldindent للغة APL",
]

_FOLDINDENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _foldindent_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FOLDINDENT_CONSTS:
        return FOLDINDENT_CONSTS[word]
    if word in FOLDINDENT_FUNCS:
        return FOLDINDENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FOLDINDENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FOLDINDENT_TOKEN.sub(_foldindent_replace, text)
