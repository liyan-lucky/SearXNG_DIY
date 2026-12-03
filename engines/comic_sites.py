"""Discover public work pages through publishers' own search forms."""
import re
from urllib.parse import quote, urljoin

from lxml import html
from searx.enginelib import EngineAbout
from searx.network import raise_for_httperror

about = EngineAbout(website="https://www.dongmanmanhua.cn", require_api_key=False)
categories = ["general"]
paging = False
site = "dongman"

_SUFFIX = re.compile(r'(?:\s+(?:漫画|漫畫|manga|comic|章节|章節|封面|在线阅读|線上閱讀))+$', re.I)
_SITES = {
    "dongman": (
        "https://www.dongmanmanhua.cn/search?keyword={title}",
        re.compile(r"/episodeList\?titleNo=\d+"),
        '//a[starts-with(@href, "/episodeList?titleNo=")][.//p[@class="subj"]]',
        './/p[@class="subj"]//text()',
    ),
    "tencent": (
        "https://ac.qq.com/Comic/searchList/search/{title}",
        re.compile(r"/Comic/comicInfo/id/\d+"),
        '//a[starts-with(@href, "/Comic/comicInfo/id/")][@class="f14"]',
        '@title',
    ),
}


def request(query, params):
    template = _SITES[site][0]
    original = query.strip()
    title = _SUFFIX.sub("", original).strip('"“” ') or original
    params["url"] = template.format(title=quote(title, safe=""))
    return params


def response(resp):
    raise_for_httperror(resp)
    template, path_pattern, selector, title_selector = _SITES[site]
    document = html.fromstring(resp.content)
    results = []
    seen = set()
    for item in document.xpath(selector):
        href = item.get("href", "")
        title = " ".join(" ".join(item.xpath(title_selector)).split())
        if not title or href in seen or not path_pattern.fullmatch(href):
            continue
        seen.add(href)
        results.append({"url": urljoin(template, href), "title": title, "content": ""})
    return results
