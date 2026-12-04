"""مولّد تلقائياً — مكتبة tree_sitter لـ APL.

مكتبة tree_sitter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tree_sitter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TREE_SITTER_FUNCS = {
    "تري_سيتير_بارسير": "tree_sitter.Parser",
    "تري_سيتير_بارسير_بارس": "tree_sitter.Parser.parse",
    "تري_سيتير_بارسير_برينت_دوت_جرافس": "tree_sitter.Parser.print_dot_graphs",
    "تري_سيتير_بارسير_ريسيت": "tree_sitter.Parser.reset",
    "تري_سيتير_بوينت": "tree_sitter.Point",
    "تري_سيتير_بوينت_يديت": "tree_sitter.Point.edit",
    "تري_سيتير_تري": "tree_sitter.Tree",
    "تري_سيتير_تري_انسخ": "tree_sitter.Tree.copy",
    "تري_سيتير_تري_برينت_دوت_جراف": "tree_sitter.Tree.print_dot_graph",
    "تري_سيتير_تري_تشانجيد_رانجيس": "tree_sitter.Tree.changed_ranges",
    "تري_سيتير_تري_روت_نود_ويث_وفسيت": "tree_sitter.Tree.root_node_with_offset",
    "تري_سيتير_تري_كورسور": "tree_sitter.TreeCursor",
    "تري_سيتير_تري_كورسور_انسخ": "tree_sitter.TreeCursor.copy",
    "تري_سيتير_تري_كورسور_جوتو_آخر_تشيلد": "tree_sitter.TreeCursor.goto_last_child",
    "تري_سيتير_تري_كورسور_جوتو_أول_تشيلد": "tree_sitter.TreeCursor.goto_first_child",
    "تري_سيتير_تري_كورسور_جوتو_أول_تشيلد_فور_بوينت": "tree_sitter.TreeCursor.goto_first_child_for_point",
    "تري_سيتير_تري_كورسور_جوتو_أول_تشيلد_فور_بيت": "tree_sitter.TreeCursor.goto_first_child_for_byte",
    "تري_سيتير_تري_كورسور_جوتو_التالي_سيبلينج": "tree_sitter.TreeCursor.goto_next_sibling",
    "تري_سيتير_تري_كورسور_جوتو_بارينت": "tree_sitter.TreeCursor.goto_parent",
    "تري_سيتير_تري_كورسور_جوتو_بريفياوس_سيبلينج": "tree_sitter.TreeCursor.goto_previous_sibling",
    "تري_سيتير_تري_كورسور_جوتو_ديسيندانت": "tree_sitter.TreeCursor.goto_descendant",
    "تري_سيتير_تري_كورسور_ريسيت": "tree_sitter.TreeCursor.reset",
    "تري_سيتير_تري_كورسور_ريسيت_إلى": "tree_sitter.TreeCursor.reset_to",
    "تري_سيتير_تري_والك": "tree_sitter.Tree.walk",
    "تري_سيتير_تري_يديت": "tree_sitter.Tree.edit",
    "تري_سيتير_كويري": "tree_sitter.Query",
    "تري_سيتير_كويري_انسخ": "tree_sitter.Query.copy",
    "تري_سيتير_كويري_باتيرن_اسيرتيونس": "tree_sitter.Query.pattern_assertions",
    "تري_سيتير_كويري_باتيرن_سيتينجس": "tree_sitter.Query.pattern_settings",
    "تري_سيتير_كويري_بدء_بيت_فور_باتيرن": "tree_sitter.Query.start_byte_for_pattern",
    "تري_سيتير_كويري_خطأ": "tree_sitter.QueryError",
    "تري_سيتير_كويري_ديسابل_باتيرن": "tree_sitter.Query.disable_pattern",
    "تري_سيتير_كويري_ديسابل_كابتور": "tree_sitter.Query.disable_capture",
    "تري_سيتير_كويري_كابتور_اسم": "tree_sitter.Query.capture_name",
    "تري_سيتير_كويري_كابتور_كوانتيفير": "tree_sitter.Query.capture_quantifier",
    "تري_سيتير_كويري_كورسور": "tree_sitter.QueryCursor",
    "تري_سيتير_كويري_كورسور_ضبط_أقصى_بدء_ديبث": "tree_sitter.QueryCursor.set_max_start_depth",
    "تري_سيتير_كويري_كورسور_ضبط_بوينت_مدى": "tree_sitter.QueryCursor.set_point_range",
    "تري_سيتير_كويري_كورسور_ضبط_بيت_مدى": "tree_sitter.QueryCursor.set_byte_range",
    "تري_سيتير_كويري_كورسور_ضبط_كونتينينج_بوينت_مدى": "tree_sitter.QueryCursor.set_containing_point_range",
    "تري_سيتير_كويري_كورسور_ضبط_كونتينينج_بيت_مدى": "tree_sitter.QueryCursor.set_containing_byte_range",
    "تري_سيتير_كويري_كورسور_كابتوريس": "tree_sitter.QueryCursor.captures",
    "تري_سيتير_كويري_كورسور_مطابقات": "tree_sitter.QueryCursor.matches",
    "تري_سيتير_كويري_محمول": "tree_sitter.QueryPredicate",
    "تري_سيتير_كويري_نص_قيمة": "tree_sitter.Query.string_value",
    "تري_سيتير_كويري_نهاية_بيت_فور_باتيرن": "tree_sitter.Query.end_byte_for_pattern",
    "تري_سيتير_كويري_هل_باتيرن_جوارانتيد_عند_ستيب": "tree_sitter.Query.is_pattern_guaranteed_at_step",
    "تري_سيتير_كويري_هل_باتيرن_روتيد": "tree_sitter.Query.is_pattern_rooted",
    "تري_سيتير_كويري_هل_باتيرن_نون_لوكال": "tree_sitter.Query.is_pattern_non_local",
    "تري_سيتير_لانجواج": "tree_sitter.Language",
    "تري_سيتير_لانجواج_التالي_حالة": "tree_sitter.Language.next_state",
    "تري_سيتير_لانجواج_انسخ": "tree_sitter.Language.copy",
    "تري_سيتير_لانجواج_سوبتيبيس": "tree_sitter.Language.subtypes",
    "تري_سيتير_لانجواج_فيلد_اسم_فور_يد": "tree_sitter.Language.field_name_for_id",
    "تري_سيتير_لانجواج_فيلد_يد_فور_اسم": "tree_sitter.Language.field_id_for_name",
    "تري_سيتير_لانجواج_لوكاهيد_مكرر": "tree_sitter.Language.lookahead_iterator",
    "تري_سيتير_لانجواج_نود_كيند_فور_يد": "tree_sitter.Language.node_kind_for_id",
    "تري_سيتير_لانجواج_نود_كيند_هل_سوبيرتيب": "tree_sitter.Language.node_kind_is_supertype",
    "تري_سيتير_لانجواج_نود_كيند_هل_فيسيبل": "tree_sitter.Language.node_kind_is_visible",
    "تري_سيتير_لانجواج_نود_كيند_هل_ناميد": "tree_sitter.Language.node_kind_is_named",
    "تري_سيتير_لانجواج_يد_فور_نود_كيند": "tree_sitter.Language.id_for_node_kind",
    "تري_سيتير_لوكاهيد_مكرر": "tree_sitter.LookaheadIterator",
    "تري_سيتير_لوكاهيد_مكرر_ريسيت": "tree_sitter.LookaheadIterator.reset",
    "تري_سيتير_لوكاهيد_مكرر_سيمبولس": "tree_sitter.LookaheadIterator.symbols",
    "تري_سيتير_لوكاهيد_مكرر_ناميس": "tree_sitter.LookaheadIterator.names",
    "تري_سيتير_مدى": "tree_sitter.Range",
    "تري_سيتير_مدى_يديت": "tree_sitter.Range.edit",
    "تري_سيتير_نود": "tree_sitter.Node",
    "تري_سيتير_نود_أول_تشيلد_فور_بيت": "tree_sitter.Node.first_child_for_byte",
    "تري_سيتير_نود_أول_ناميد_تشيلد_فور_بيت": "tree_sitter.Node.first_named_child_for_byte",
    "تري_سيتير_نود_تشيلد": "tree_sitter.Node.child",
    "تري_سيتير_نود_تشيلد_حسب_فيلد_اسم": "tree_sitter.Node.child_by_field_name",
    "تري_سيتير_نود_تشيلد_حسب_فيلد_يد": "tree_sitter.Node.child_by_field_id",
    "تري_سيتير_نود_تشيلد_ويث_ديسيندانت": "tree_sitter.Node.child_with_descendant",
    "تري_سيتير_نود_تشيلدرين_حسب_فيلد_اسم": "tree_sitter.Node.children_by_field_name",
    "تري_سيتير_نود_تشيلدرين_حسب_فيلد_يد": "tree_sitter.Node.children_by_field_id",
    "تري_سيتير_نود_ديسيندانت_فور_بوينت_مدى": "tree_sitter.Node.descendant_for_point_range",
    "تري_سيتير_نود_ديسيندانت_فور_بيت_مدى": "tree_sitter.Node.descendant_for_byte_range",
    "تري_سيتير_نود_فيلد_اسم_فور_تشيلد": "tree_sitter.Node.field_name_for_child",
    "تري_سيتير_نود_فيلد_اسم_فور_ناميد_تشيلد": "tree_sitter.Node.field_name_for_named_child",
    "تري_سيتير_نود_ناميد_تشيلد": "tree_sitter.Node.named_child",
    "تري_سيتير_نود_ناميد_ديسيندانت_فور_بوينت_مدى": "tree_sitter.Node.named_descendant_for_point_range",
    "تري_سيتير_نود_ناميد_ديسيندانت_فور_بيت_مدى": "tree_sitter.Node.named_descendant_for_byte_range",
    "تري_سيتير_نود_والك": "tree_sitter.Node.walk",
    "تري_سيتير_نود_يديت": "tree_sitter.Node.edit",
}

TREE_SITTER_CONSTS = {
    "تري_سيتير_MIN_كومباتيبل_لانجواج_فيرسيون": "tree_sitter.MIN_COMPATIBLE_LANGUAGE_VERSION",
    "تري_سيتير_لانجواج_فيرسيون": "tree_sitter.LANGUAGE_VERSION",
}

IMPORT_MODULES = ['tree_sitter']
IMPORT_CHECK = r"(?<![\w.])(?:tree_sitter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TREE_SITTER_HELP = [
    "# tree_sitter - مكتبة tree_sitter للغة APL",
]

_TREE_SITTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tree_sitter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TREE_SITTER_CONSTS:
        return TREE_SITTER_CONSTS[word]
    if word in TREE_SITTER_FUNCS:
        return TREE_SITTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TREE_SITTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TREE_SITTER_TOKEN.sub(_tree_sitter_replace, text)
