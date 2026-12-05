"""مولّد تلقائياً — مكتبة graphql_query لـ APL.

مكتبة graphql_query للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية graphql_query، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GRAPHQL_QUERY_FUNCS = {
    "جرافقل_كويري_أساس_موديل_جراف_QL_كويري_أساس_موديل": "graphql_query.base_model.GraphQLQueryBaseModel",
    "جرافقل_كويري_أساس_موديل_جراف_QL_كويري_أساس_موديل_جرافقل_فيلدس": "graphql_query.base_model.GraphQLQueryBaseModel.graphql_fields",
    "جرافقل_كويري_أنواع_ارجومينت": "graphql_query.types.Argument",
    "جرافقل_كويري_أنواع_ارجومينت_ريندير": "graphql_query.types.Argument.render",
    "جرافقل_كويري_أنواع_ديريكتيف": "graphql_query.types.Directive",
    "جرافقل_كويري_أنواع_ديريكتيف_ريندير": "graphql_query.types.Directive.render",
    "جرافقل_كويري_أنواع_فاريابل": "graphql_query.types.Variable",
    "جرافقل_كويري_أنواع_فاريابل_ريندير": "graphql_query.types.Variable.render",
    "جرافقل_كويري_أنواع_فراجمينت": "graphql_query.types.Fragment",
    "جرافقل_كويري_أنواع_فراجمينت_ريندير": "graphql_query.types.Fragment.render",
    "جرافقل_كويري_أنواع_فيلد": "graphql_query.types.Field",
    "جرافقل_كويري_أنواع_فيلد_ريندير": "graphql_query.types.Field.render",
    "جرافقل_كويري_أنواع_كويري": "graphql_query.types.Query",
    "جرافقل_كويري_أنواع_كويري_ريندير": "graphql_query.types.Query.render",
    "جرافقل_كويري_أنواع_وبيراتيون": "graphql_query.types.Operation",
    "جرافقل_كويري_أنواع_وبيراتيون_ريندير": "graphql_query.types.Operation.render",
    "جرافقل_كويري_أنواع_ينلين_فراجمينت": "graphql_query.types.InlineFragment",
    "جرافقل_كويري_أنواع_ينلين_فراجمينت_ريندير": "graphql_query.types.InlineFragment.render",
}

GRAPHQL_QUERY_CONSTS = {
}

IMPORT_MODULES = ['graphql_query', 'graphql_query.base_model', 'graphql_query.types']
IMPORT_CHECK = r"(?<![\w.])(?:graphql_query)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GRAPHQL_QUERY_HELP = [
    "# graphql_query - مكتبة graphql_query للغة APL",
]

_GRAPHQL_QUERY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _graphql_query_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GRAPHQL_QUERY_CONSTS:
        return GRAPHQL_QUERY_CONSTS[word]
    if word in GRAPHQL_QUERY_FUNCS:
        return GRAPHQL_QUERY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GRAPHQL_QUERY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GRAPHQL_QUERY_TOKEN.sub(_graphql_query_replace, text)
