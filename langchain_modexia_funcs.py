"""مولّد تلقائياً — مكتبة langchain_modexia لـ APL.

مكتبة langchain_modexia للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langchain_modexia، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGCHAIN_MODEXIA_FUNCS = {
    "لانجتشين_موديكسيا_تولس_استهلك_تشانيل_تول": "langchain_modexia.tools.ConsumeChannelTool",
    "لانجتشين_موديكسيا_تولس_استهلك_تشانيل_تول_موديل_بوست_ينيت": "langchain_modexia.tools.ConsumeChannelTool.model_post_init",
    "لانجتشين_موديكسيا_تولس_استهلك_تشانيل_ينبوت": "langchain_modexia.tools.ConsumeChannelInput",
    "لانجتشين_موديكسيا_تولس_افتح_تشانيل_تول": "langchain_modexia.tools.OpenChannelTool",
    "لانجتشين_موديكسيا_تولس_افتح_تشانيل_تول_موديل_بوست_ينيت": "langchain_modexia.tools.OpenChannelTool.model_post_init",
    "لانجتشين_موديكسيا_تولس_افتح_تشانيل_ينبوت": "langchain_modexia.tools.OpenChannelInput",
    "لانجتشين_موديكسيا_تولس_ترانسفير_تول": "langchain_modexia.tools.TransferTool",
    "لانجتشين_موديكسيا_تولس_ترانسفير_تول_موديل_بوست_ينيت": "langchain_modexia.tools.TransferTool.model_post_init",
    "لانجتشين_موديكسيا_تولس_ترانسفير_ينبوت": "langchain_modexia.tools.TransferInput",
    "لانجتشين_موديكسيا_تولس_جلب_هيستوري_تول": "langchain_modexia.tools.GetHistoryTool",
    "لانجتشين_موديكسيا_تولس_جلب_هيستوري_تول_موديل_بوست_ينيت": "langchain_modexia.tools.GetHistoryTool.model_post_init",
    "لانجتشين_موديكسيا_تولس_جلب_هيستوري_ينبوت": "langchain_modexia.tools.GetHistoryInput",
    "لانجتشين_موديكسيا_تولس_ريتريف_بالانك_تول": "langchain_modexia.tools.RetrieveBalanceTool",
    "لانجتشين_موديكسيا_تولس_ريتريف_بالانك_تول_موديل_بوست_ينيت": "langchain_modexia.tools.RetrieveBalanceTool.model_post_init",
    "لانجتشين_موديكسيا_تولس_ريتريف_بالانك_ينبوت": "langchain_modexia.tools.RetrieveBalanceInput",
    "لانجتشين_موديكسيا_تولس_سمارت_فيتش_تول": "langchain_modexia.tools.SmartFetchTool",
    "لانجتشين_موديكسيا_تولس_سمارت_فيتش_تول_موديل_بوست_ينيت": "langchain_modexia.tools.SmartFetchTool.model_post_init",
    "لانجتشين_موديكسيا_تولس_سمارت_فيتش_ينبوت": "langchain_modexia.tools.SmartFetchInput",
    "لانجتشين_موديكسيا_تولس_سيتل_تشانيل_تول": "langchain_modexia.tools.SettleChannelTool",
    "لانجتشين_موديكسيا_تولس_سيتل_تشانيل_تول_موديل_بوست_ينيت": "langchain_modexia.tools.SettleChannelTool.model_post_init",
    "لانجتشين_موديكسيا_تولس_سيتل_تشانيل_ينبوت": "langchain_modexia.tools.SettleChannelInput",
    "لانجتشين_موديكسيا_تولس_كروس_سلسلة_ترانسفير_تول": "langchain_modexia.tools.CrossChainTransferTool",
    "لانجتشين_موديكسيا_تولس_كروس_سلسلة_ترانسفير_تول_موديل_بوست_ينيت": "langchain_modexia.tools.CrossChainTransferTool.model_post_init",
    "لانجتشين_موديكسيا_تولس_كروس_سلسلة_ترانسفير_ينبوت": "langchain_modexia.tools.CrossChainTransferInput",
    "لانجتشين_موديكسيا_تولكيت_موديكسيا_تولكيت": "langchain_modexia.toolkit.ModexiaToolkit",
    "لانجتشين_موديكسيا_تولكيت_موديكسيا_تولكيت_جلب_تولس": "langchain_modexia.toolkit.ModexiaToolkit.get_tools",
    "لانجتشين_موديكسيا_تولكيت_موديكسيا_تولكيت_فروم_ابي_مفتاح": "langchain_modexia.toolkit.ModexiaToolkit.from_api_key",
}

LANGCHAIN_MODEXIA_CONSTS = {
}

IMPORT_MODULES = ['langchain_modexia', 'langchain_modexia.toolkit', 'langchain_modexia.tools']
IMPORT_CHECK = r"(?<![\w.])(?:langchain_modexia)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGCHAIN_MODEXIA_HELP = [
    "# langchain_modexia - مكتبة langchain_modexia للغة APL",
]

_LANGCHAIN_MODEXIA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langchain_modexia_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGCHAIN_MODEXIA_CONSTS:
        return LANGCHAIN_MODEXIA_CONSTS[word]
    if word in LANGCHAIN_MODEXIA_FUNCS:
        return LANGCHAIN_MODEXIA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGCHAIN_MODEXIA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGCHAIN_MODEXIA_TOKEN.sub(_langchain_modexia_replace, text)
