"""مولّد تلقائياً — مكتبة dvc_webdav لـ APL.

مكتبة dvc_webdav للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dvc_webdav، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DVC_WEBDAV_FUNCS = {
    "دفك_ويبداف_اسك_باسورد": "dvc_webdav.ask_password",
    "دفك_ويبداف_بيرير_اوث_بيرير_اوث": "dvc_webdav.bearer_auth.BearerAuth",
    "دفك_ويبداف_بيرير_اوث_بيرير_اوث_اوث_فلو": "dvc_webdav.bearer_auth.BearerAuth.auth_flow",
    "دفك_ويبداف_جلب_بيرير_اوث": "dvc_webdav.get_bearer_auth",
    "دفك_ويبداف_ويب_DAVS_ملف_سيستيم": "dvc_webdav.WebDAVSFileSystem",
    "دفك_ويبداف_ويب_DAV_ملف_سيستيم": "dvc_webdav.WebDAVFileSystem",
    "دفك_ويبداف_ويب_DAV_ملف_سيستيم_فس": "dvc_webdav.WebDAVFileSystem.fs",
    "دفك_ويبداف_ويب_DAV_ملف_سيستيم_وبلود_فوبج": "dvc_webdav.WebDAVFileSystem.upload_fobj",
    "دفك_ويبداف_ويب_DAV_ملف_سيستيم_ونستريب_بروتوكول": "dvc_webdav.WebDAVFileSystem.unstrip_protocol",
}

DVC_WEBDAV_CONSTS = {
    "دفك_ويبداف_ويب_DAV_ملف_سيستيم_PARAM_تشيكسوم": "dvc_webdav.WebDAVFileSystem.PARAM_CHECKSUM",
}

IMPORT_MODULES = ['dvc_webdav', 'dvc_webdav.bearer_auth']
IMPORT_CHECK = r"(?<![\w.])(?:dvc_webdav)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DVC_WEBDAV_HELP = [
    "# dvc_webdav - مكتبة dvc_webdav للغة APL",
]

_DVC_WEBDAV_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dvc_webdav_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DVC_WEBDAV_CONSTS:
        return DVC_WEBDAV_CONSTS[word]
    if word in DVC_WEBDAV_FUNCS:
        return DVC_WEBDAV_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DVC_WEBDAV_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DVC_WEBDAV_TOKEN.sub(_dvc_webdav_replace, text)
