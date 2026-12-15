"""مولّد تلقائياً — مكتبة redis_cli لـ APL.

مكتبة redis_cli للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية redis_cli، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REDIS_CLI_FUNCS = {
    "ريديس_كلي_كلينت_بارس_سينتينيل_ورل": "redis_cli.client.parse_sentinel_url",
    "ريديس_كلي_كلينت_بارس_ورل": "redis_cli.client.parse_url",
    "ريديس_كلي_كلينت_ريديس_غلاف": "redis_cli.client.RedisWrapper",
    "ريديس_كلي_كلينت_ريديس_غلاف_جلب_ريديس": "redis_cli.client.RedisWrapper.get_redis",
    "ريديس_كلي_كلينت_ريديس_غلاف_ينيت_فروم_ريديس": "redis_cli.client.RedisWrapper.init_from_redis",
    "ريديس_كلي_كلينت_ريديس_غلاف_ينيت_فروم_سينتينيل": "redis_cli.client.RedisWrapper.init_from_sentinel",
    "ريديس_كلي_كلينت_ينيت_فروم_ورل": "redis_cli.client.init_from_url",
    "ريديس_كلي_وتيلس_جلب_ريديس": "redis_cli.utils.get_redis",
    "ريديس_كلي_وتيلس_ينيت_فروم_ريديس": "redis_cli.utils.init_from_redis",
    "ريديس_كلي_وتيلس_ينيت_فروم_سينتينيل": "redis_cli.utils.init_from_sentinel",
}

REDIS_CLI_CONSTS = {
}

IMPORT_MODULES = ['redis_cli', 'redis_cli.client', 'redis_cli.utils']
IMPORT_CHECK = r"(?<![\w.])(?:redis_cli)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REDIS_CLI_HELP = [
    "# redis_cli - مكتبة redis_cli للغة APL",
]

_REDIS_CLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _redis_cli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REDIS_CLI_CONSTS:
        return REDIS_CLI_CONSTS[word]
    if word in REDIS_CLI_FUNCS:
        return REDIS_CLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REDIS_CLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REDIS_CLI_TOKEN.sub(_redis_cli_replace, text)
