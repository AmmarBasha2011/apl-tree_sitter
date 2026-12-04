# مكتبة tree_sitter للغة APL

مكتبة tree_sitter للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tree_sitter`.

## التثبيت

```
عمار مكتبة تحميل tree_sitter
```

أو من داخل مشروعك:

```apl
استورد tree_sitter
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tree_sitter`، فلازم تكون متسطبة:

```
pip install tree-sitter
```

## الكلمات اللي بتضيفها

**87 عنصراً عربياً** (الدوال: 85، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تري_سيتير_بارسير` | `tree_sitter.Parser` | دالة |
| `تري_سيتير_بارسير_بارس` | `tree_sitter.Parser.parse` | دالة |
| `تري_سيتير_بارسير_برينت_دوت_جرافس` | `tree_sitter.Parser.print_dot_graphs` | دالة |
| `تري_سيتير_بارسير_ريسيت` | `tree_sitter.Parser.reset` | دالة |
| `تري_سيتير_بوينت` | `tree_sitter.Point` | دالة |
| `تري_سيتير_بوينت_يديت` | `tree_sitter.Point.edit` | دالة |
| `تري_سيتير_تري` | `tree_sitter.Tree` | دالة |
| `تري_سيتير_تري_انسخ` | `tree_sitter.Tree.copy` | دالة |
| `تري_سيتير_تري_برينت_دوت_جراف` | `tree_sitter.Tree.print_dot_graph` | دالة |
| `تري_سيتير_تري_تشانجيد_رانجيس` | `tree_sitter.Tree.changed_ranges` | دالة |
| `تري_سيتير_تري_روت_نود_ويث_وفسيت` | `tree_sitter.Tree.root_node_with_offset` | دالة |
| `تري_سيتير_تري_كورسور` | `tree_sitter.TreeCursor` | دالة |
| `تري_سيتير_تري_كورسور_انسخ` | `tree_sitter.TreeCursor.copy` | دالة |
| `تري_سيتير_تري_كورسور_جوتو_آخر_تشيلد` | `tree_sitter.TreeCursor.goto_last_child` | دالة |
| `تري_سيتير_تري_كورسور_جوتو_أول_تشيلد` | `tree_sitter.TreeCursor.goto_first_child` | دالة |
| `تري_سيتير_تري_كورسور_جوتو_أول_تشيلد_فور_بوينت` | `tree_sitter.TreeCursor.goto_first_child_for_point` | دالة |
| `تري_سيتير_تري_كورسور_جوتو_أول_تشيلد_فور_بيت` | `tree_sitter.TreeCursor.goto_first_child_for_byte` | دالة |
| `تري_سيتير_تري_كورسور_جوتو_التالي_سيبلينج` | `tree_sitter.TreeCursor.goto_next_sibling` | دالة |
| `تري_سيتير_تري_كورسور_جوتو_بارينت` | `tree_sitter.TreeCursor.goto_parent` | دالة |
| `تري_سيتير_تري_كورسور_جوتو_بريفياوس_سيبلينج` | `tree_sitter.TreeCursor.goto_previous_sibling` | دالة |
| `تري_سيتير_تري_كورسور_جوتو_ديسيندانت` | `tree_sitter.TreeCursor.goto_descendant` | دالة |
| `تري_سيتير_تري_كورسور_ريسيت` | `tree_sitter.TreeCursor.reset` | دالة |
| `تري_سيتير_تري_كورسور_ريسيت_إلى` | `tree_sitter.TreeCursor.reset_to` | دالة |
| `تري_سيتير_تري_والك` | `tree_sitter.Tree.walk` | دالة |
| `تري_سيتير_تري_يديت` | `tree_sitter.Tree.edit` | دالة |
| `تري_سيتير_كويري` | `tree_sitter.Query` | دالة |
| `تري_سيتير_كويري_انسخ` | `tree_sitter.Query.copy` | دالة |
| `تري_سيتير_كويري_باتيرن_اسيرتيونس` | `tree_sitter.Query.pattern_assertions` | دالة |
| `تري_سيتير_كويري_باتيرن_سيتينجس` | `tree_sitter.Query.pattern_settings` | دالة |
| `تري_سيتير_كويري_بدء_بيت_فور_باتيرن` | `tree_sitter.Query.start_byte_for_pattern` | دالة |
| `تري_سيتير_كويري_خطأ` | `tree_sitter.QueryError` | دالة |
| `تري_سيتير_كويري_ديسابل_باتيرن` | `tree_sitter.Query.disable_pattern` | دالة |
| `تري_سيتير_كويري_ديسابل_كابتور` | `tree_sitter.Query.disable_capture` | دالة |
| `تري_سيتير_كويري_كابتور_اسم` | `tree_sitter.Query.capture_name` | دالة |
| `تري_سيتير_كويري_كابتور_كوانتيفير` | `tree_sitter.Query.capture_quantifier` | دالة |
| `تري_سيتير_كويري_كورسور` | `tree_sitter.QueryCursor` | دالة |
| `تري_سيتير_كويري_كورسور_ضبط_أقصى_بدء_ديبث` | `tree_sitter.QueryCursor.set_max_start_depth` | دالة |
| `تري_سيتير_كويري_كورسور_ضبط_بوينت_مدى` | `tree_sitter.QueryCursor.set_point_range` | دالة |
| `تري_سيتير_كويري_كورسور_ضبط_بيت_مدى` | `tree_sitter.QueryCursor.set_byte_range` | دالة |
| `تري_سيتير_كويري_كورسور_ضبط_كونتينينج_بوينت_مدى` | `tree_sitter.QueryCursor.set_containing_point_range` | دالة |
| `تري_سيتير_كويري_كورسور_ضبط_كونتينينج_بيت_مدى` | `tree_sitter.QueryCursor.set_containing_byte_range` | دالة |
| `تري_سيتير_كويري_كورسور_كابتوريس` | `tree_sitter.QueryCursor.captures` | دالة |
| `تري_سيتير_كويري_كورسور_مطابقات` | `tree_sitter.QueryCursor.matches` | دالة |
| `تري_سيتير_كويري_محمول` | `tree_sitter.QueryPredicate` | دالة |
| `تري_سيتير_كويري_نص_قيمة` | `tree_sitter.Query.string_value` | دالة |
| `تري_سيتير_كويري_نهاية_بيت_فور_باتيرن` | `tree_sitter.Query.end_byte_for_pattern` | دالة |
| `تري_سيتير_كويري_هل_باتيرن_جوارانتيد_عند_ستيب` | `tree_sitter.Query.is_pattern_guaranteed_at_step` | دالة |
| `تري_سيتير_كويري_هل_باتيرن_روتيد` | `tree_sitter.Query.is_pattern_rooted` | دالة |
| `تري_سيتير_كويري_هل_باتيرن_نون_لوكال` | `tree_sitter.Query.is_pattern_non_local` | دالة |
| `تري_سيتير_لانجواج` | `tree_sitter.Language` | دالة |
| `تري_سيتير_لانجواج_التالي_حالة` | `tree_sitter.Language.next_state` | دالة |
| `تري_سيتير_لانجواج_انسخ` | `tree_sitter.Language.copy` | دالة |
| `تري_سيتير_لانجواج_سوبتيبيس` | `tree_sitter.Language.subtypes` | دالة |
| `تري_سيتير_لانجواج_فيلد_اسم_فور_يد` | `tree_sitter.Language.field_name_for_id` | دالة |
| `تري_سيتير_لانجواج_فيلد_يد_فور_اسم` | `tree_sitter.Language.field_id_for_name` | دالة |
| `تري_سيتير_لانجواج_لوكاهيد_مكرر` | `tree_sitter.Language.lookahead_iterator` | دالة |
| `تري_سيتير_لانجواج_نود_كيند_فور_يد` | `tree_sitter.Language.node_kind_for_id` | دالة |
| `تري_سيتير_لانجواج_نود_كيند_هل_سوبيرتيب` | `tree_sitter.Language.node_kind_is_supertype` | دالة |
| `تري_سيتير_لانجواج_نود_كيند_هل_فيسيبل` | `tree_sitter.Language.node_kind_is_visible` | دالة |
| `تري_سيتير_لانجواج_نود_كيند_هل_ناميد` | `tree_sitter.Language.node_kind_is_named` | دالة |
| `تري_سيتير_لانجواج_يد_فور_نود_كيند` | `tree_sitter.Language.id_for_node_kind` | دالة |
| `تري_سيتير_لوكاهيد_مكرر` | `tree_sitter.LookaheadIterator` | دالة |
| `تري_سيتير_لوكاهيد_مكرر_ريسيت` | `tree_sitter.LookaheadIterator.reset` | دالة |
| `تري_سيتير_لوكاهيد_مكرر_سيمبولس` | `tree_sitter.LookaheadIterator.symbols` | دالة |
| `تري_سيتير_لوكاهيد_مكرر_ناميس` | `tree_sitter.LookaheadIterator.names` | دالة |
| `تري_سيتير_مدى` | `tree_sitter.Range` | دالة |
| `تري_سيتير_مدى_يديت` | `tree_sitter.Range.edit` | دالة |
| `تري_سيتير_نود` | `tree_sitter.Node` | دالة |
| `تري_سيتير_نود_أول_تشيلد_فور_بيت` | `tree_sitter.Node.first_child_for_byte` | دالة |
| `تري_سيتير_نود_أول_ناميد_تشيلد_فور_بيت` | `tree_sitter.Node.first_named_child_for_byte` | دالة |
| `تري_سيتير_نود_تشيلد` | `tree_sitter.Node.child` | دالة |
| `تري_سيتير_نود_تشيلد_حسب_فيلد_اسم` | `tree_sitter.Node.child_by_field_name` | دالة |
| `تري_سيتير_نود_تشيلد_حسب_فيلد_يد` | `tree_sitter.Node.child_by_field_id` | دالة |
| `تري_سيتير_نود_تشيلد_ويث_ديسيندانت` | `tree_sitter.Node.child_with_descendant` | دالة |
| `تري_سيتير_نود_تشيلدرين_حسب_فيلد_اسم` | `tree_sitter.Node.children_by_field_name` | دالة |
| `تري_سيتير_نود_تشيلدرين_حسب_فيلد_يد` | `tree_sitter.Node.children_by_field_id` | دالة |
| `تري_سيتير_نود_ديسيندانت_فور_بوينت_مدى` | `tree_sitter.Node.descendant_for_point_range` | دالة |
| `تري_سيتير_نود_ديسيندانت_فور_بيت_مدى` | `tree_sitter.Node.descendant_for_byte_range` | دالة |
| `تري_سيتير_نود_فيلد_اسم_فور_تشيلد` | `tree_sitter.Node.field_name_for_child` | دالة |
| `تري_سيتير_نود_فيلد_اسم_فور_ناميد_تشيلد` | `tree_sitter.Node.field_name_for_named_child` | دالة |
| `تري_سيتير_نود_ناميد_تشيلد` | `tree_sitter.Node.named_child` | دالة |
| `تري_سيتير_نود_ناميد_ديسيندانت_فور_بوينت_مدى` | `tree_sitter.Node.named_descendant_for_point_range` | دالة |
| `تري_سيتير_نود_ناميد_ديسيندانت_فور_بيت_مدى` | `tree_sitter.Node.named_descendant_for_byte_range` | دالة |
| `تري_سيتير_نود_والك` | `tree_sitter.Node.walk` | دالة |
| `تري_سيتير_نود_يديت` | `tree_sitter.Node.edit` | دالة |
| `تري_سيتير_MIN_كومباتيبل_لانجواج_فيرسيون` | `tree_sitter.MIN_COMPATIBLE_LANGUAGE_VERSION` | ثابت |
| `تري_سيتير_لانجواج_فيرسيون` | `tree_sitter.LANGUAGE_VERSION` | ثابت |
