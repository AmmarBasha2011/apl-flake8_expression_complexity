"""مولّد تلقائياً — مكتبة flake8_expression_complexity لـ APL.

مكتبة flake8_expression_complexity للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flake8_expression_complexity، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLAKE8_EXPRESSION_COMPLEXITY_FUNCS = {
    "فلاك_8_يكسبريسيون_كومبليكسيتي_تشيكير_يكسبريسيون_كومبليكسيتي_تشيكير": "flake8_expression_complexity.checker.ExpressionComplexityChecker",
    "فلاك_8_يكسبريسيون_كومبليكسيتي_تشيكير_يكسبريسيون_كومبليكسيتي_تشيكير_أضف_خيارات": "flake8_expression_complexity.checker.ExpressionComplexityChecker.add_options",
    "فلاك_8_يكسبريسيون_كومبليكسيتي_تشيكير_يكسبريسيون_كومبليكسيتي_تشيكير_بارس_خيارات": "flake8_expression_complexity.checker.ExpressionComplexityChecker.parse_options",
    "فلاك_8_يكسبريسيون_كومبليكسيتي_تشيكير_يكسبريسيون_كومبليكسيتي_تشيكير_شغّل": "flake8_expression_complexity.checker.ExpressionComplexityChecker.run",
    "فلاك_8_يكسبريسيون_كومبليكسيتي_وتيلس_است_كرر_وفير_يكسبريسيونس": "flake8_expression_complexity.utils.ast.iterate_over_expressions",
    "فلاك_8_يكسبريسيون_كومبليكسيتي_وتيلس_دجانجو_هل_دجانجو_ورم_كويري": "flake8_expression_complexity.utils.django.is_django_orm_query",
    "فلاك_8_يكسبريسيون_كومبليكسيتي_وتيلس_كومبليكسيتي_جلب_كومبليكسيتي_ينكريس_فور_نود_نوع": "flake8_expression_complexity.utils.complexity.get_complexity_increase_for_node_type",
    "فلاك_8_يكسبريسيون_كومبليكسيتي_وتيلس_كومبليكسيتي_جلب_يكسبريسيون_جزء_معلومات": "flake8_expression_complexity.utils.complexity.get_expression_part_info",
    "فلاك_8_يكسبريسيون_كومبليكسيتي_وتيلس_كومبليكسيتي_جلب_يكسبريسيون_كومبليكسيتي": "flake8_expression_complexity.utils.complexity.get_expression_complexity",
    "فلاك_8_يكسبريسيون_كومبليكسيتي_وتيلس_يتيرابليس_أقصى_ويث_افتراضي": "flake8_expression_complexity.utils.iterables.max_with_default",
}

FLAKE8_EXPRESSION_COMPLEXITY_CONSTS = {
    "فلاك_8_يكسبريسيون_كومبليكسيتي_تشيكير_يكسبريسيون_كومبليكسيتي_تشيكير_افتراضي_MAX_يكسبريسيون_كومبليكسيتي": "flake8_expression_complexity.checker.ExpressionComplexityChecker.DEFAULT_MAX_EXPRESSION_COMPLEXITY",
}

IMPORT_MODULES = ['flake8_expression_complexity', 'flake8_expression_complexity.checker', 'flake8_expression_complexity.utils.ast', 'flake8_expression_complexity.utils.complexity', 'flake8_expression_complexity.utils.django', 'flake8_expression_complexity.utils.iterables']
IMPORT_CHECK = r"(?<![\w.])(?:flake8_expression_complexity)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLAKE8_EXPRESSION_COMPLEXITY_HELP = [
    "# flake8_expression_complexity - مكتبة flake8_expression_complexity للغة APL",
]

_FLAKE8_EXPRESSION_COMPLEXITY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flake8_expression_complexity_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLAKE8_EXPRESSION_COMPLEXITY_CONSTS:
        return FLAKE8_EXPRESSION_COMPLEXITY_CONSTS[word]
    if word in FLAKE8_EXPRESSION_COMPLEXITY_FUNCS:
        return FLAKE8_EXPRESSION_COMPLEXITY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLAKE8_EXPRESSION_COMPLEXITY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLAKE8_EXPRESSION_COMPLEXITY_TOKEN.sub(_flake8_expression_complexity_replace, text)
