"""مولّد تلقائياً — مكتبة treq لـ APL.

مكتبة treq للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية treq، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TREQ_FUNCS = {
    "تريق_ابي_احذف": "treq.api.delete",
    "تريق_ابي_افتراضي_بول": "treq.api.default_pool",
    "تريق_ابي_افتراضي_ريكتور": "treq.api.default_reactor",
    "تريق_ابي_باتش": "treq.api.patch",
    "تريق_ابي_بوت": "treq.api.put",
    "تريق_ابي_بوست": "treq.api.post",
    "تريق_ابي_جلب": "treq.api.get",
    "تريق_ابي_جلب_جلوبال_بول": "treq.api.get_global_pool",
    "تريق_ابي_رأس": "treq.api.head",
    "تريق_ابي_ريكويست": "treq.api.request",
    "تريق_ابي_ضبط_جلوبال_بول": "treq.api.set_global_pool",
    "تريق_اوث_أضف_اوث": "treq.auth.add_auth",
    "تريق_اوث_أضف_باسيك_اوث": "treq.auth.add_basic_auth",
    "تريق_اوث_ونكنون_اوث_إعداد": "treq.auth.UnknownAuthConfig",
    "تريق_كلينت_HTTP_كلينت": "treq.client.HTTPClient",
    "تريق_كلينت_HTTP_كلينت_احذف": "treq.client.HTTPClient.delete",
    "تريق_كلينت_HTTP_كلينت_باتش": "treq.client.HTTPClient.patch",
    "تريق_كلينت_HTTP_كلينت_بوت": "treq.client.HTTPClient.put",
    "تريق_كلينت_HTTP_كلينت_بوست": "treq.client.HTTPClient.post",
    "تريق_كلينت_HTTP_كلينت_جلب": "treq.client.HTTPClient.get",
    "تريق_كلينت_HTTP_كلينت_رأس": "treq.client.HTTPClient.head",
    "تريق_كلينت_HTTP_كلينت_ريكويست": "treq.client.HTTPClient.request",
    "تريق_كلينت_ورلينكود": "treq.client.urlencode",
    "تريق_كوكيس_سكوبيد_كوكي": "treq.cookies.scoped_cookie",
    "تريق_كوكيس_سيرتش": "treq.cookies.search",
    "تريق_كوكيس_كوكي_كوليسيون": "treq.cookies.CookieCollision",
    "تريق_كوكيس_ينديكسابل_كوكي_جار": "treq.cookies.IndexableCookieJar",
    "تريق_مولتيبارت_مولتي_جزء_برودوسير": "treq.multipart.MultiPartProducer",
    "تريق_مولتيبارت_مولتي_جزء_برودوسير_إيقاف_برودوسينج": "treq.multipart.MultiPartProducer.stopProducing",
    "تريق_مولتيبارت_مولتي_جزء_برودوسير_باوس_برودوسينج": "treq.multipart.MultiPartProducer.pauseProducing",
    "تريق_مولتيبارت_مولتي_جزء_برودوسير_بدء_برودوسينج": "treq.multipart.MultiPartProducer.startProducing",
    "تريق_مولتيبارت_مولتي_جزء_برودوسير_ريسوم_برودوسينج": "treq.multipart.MultiPartProducer.resumeProducing",
}

TREQ_CONSTS = {
    "تريق_ريسبونس_ونكنون_طول": "treq.response.UNKNOWN_LENGTH",
    "تريق_مولتيبارت_CRLF": "treq.multipart.CRLF",
    "تريق_مولتيبارت_ونكنون_طول": "treq.multipart.UNKNOWN_LENGTH",
}

IMPORT_MODULES = ['treq', 'treq.api', 'treq.auth', 'treq.client', 'treq.content', 'treq.cookies', 'treq.multipart', 'treq.response']
IMPORT_CHECK = r"(?<![\w.])(?:treq)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TREQ_HELP = [
    "# treq - مكتبة treq للغة APL",
]

_TREQ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _treq_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TREQ_CONSTS:
        return TREQ_CONSTS[word]
    if word in TREQ_FUNCS:
        return TREQ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TREQ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TREQ_TOKEN.sub(_treq_replace, text)
