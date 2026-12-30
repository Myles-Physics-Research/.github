"""Conservative bilingual topic selection for newly discovered repositories."""

from functools import cache
import re
from unicodedata import normalize

from vocabulary import TOPICS


def _normal(text):
    """Treat a slug like prose and allow optional spaces next to Chinese characters."""
    text = normalize("NFKC", text).casefold()
    text = re.sub(r"[\s_\-‐‑–—]+", " ", text).strip()
    return re.sub(r"(?<=[\u3400-\u9fff]) | (?=[\u3400-\u9fff])", "", text)


@cache
def _dictionary(field):
    owners = {}
    for key, (_, _, phrases) in TOPICS[field].items():
        for phrase in phrases:
            word = _normal(phrase)
            if word:
                owners.setdefault(word, set()).add(key)
    # A longer phrase consumes its component words. Shared aliases cast no vote.
    alternatives = []
    for word in sorted(owners, key=lambda x: (-len(x), x)):
        start = r"(?<![a-z0-9])" if word[0].isascii() else ""
        if word == "数论":
            # Do not join the final character of 多数 or 少数 to 论证 or 论文.
            start = r"(?<![多少])"
        end = r"(?![a-z0-9])" if word[-1].isascii() else ""
        alternatives.append(start + re.escape(word) + end)
    return re.compile("|".join(alternatives) or r"(?!)"), owners


def clean_evidence(text):
    if not isinstance(text, str) or not text:
        return ""
    # URLs, badges and cross-references do not describe this repository.
    return re.sub(r"<a\b[^>]*>.*?(?:</a>|\Z)|<!--.*?(?:-->|\Z)"
                  r"|(?:(?:(?:https?|ftp):)?//|www\.|\b(?:[\w-]+\.)+[a-z]{2,}[/?#])\S+"
                  r"|!?\[[^\]\n]*\](?:\([^\n)]*\)|\[[^\]\n]*\])?"
                  r"|<[^>\n]*>|`[^`\n]*`", " / ", text[:8192], flags=re.I).strip(" /")


def _hits(field, text):
    text = clean_evidence(text)
    if not text:
        return ()
    pattern, owners = _dictionary(field)
    matches = {}
    for match in pattern.finditer(_normal(text)):
        keys = owners[match[0]]
        if len(keys) == 1:
            matches[next(iter(keys))] = None
    return tuple(matches)


_INSTRUCTIONS = re.compile(
    r"\b(?:readme|requirements?|install(?:ation)?|quick ?start|getting started|usage|how to|"
    r"reproduc(?:e|tion|ibility)|setup|build|dependencies|related work|references|license)\b"
    r"|自述文件|阅读说明|使用说明|读我|安装|运行方法|复现步骤|快速开始|依赖|下载|参考文献|相关工作|许可协议",
    re.I,
)


def _front(text):
    """Keep only a project heading and opening prose, never later sections."""
    if not isinstance(text, str):
        return "", ""
    text = text[:8192].lstrip("\ufeff").replace("\r\n", "\n")
    text = re.sub(r"\A---[ \t]*\n.*?(?:\n---[ \t]*(?:\n|$)|\Z)", "", text, flags=re.S)
    text = re.sub(r"<!--.*?(?:-->|\Z)|<(a|pre|code|script|style|details)\b[^>]*>.*?(?:</\1>|\Z)",
                  "", text, flags=re.S | re.I)
    lines = text.splitlines()
    fence = title = ""
    prose = []
    for i, line in enumerate(lines):
        stripped = line.strip()
        if fence:
            if stripped.startswith(fence) and not stripped.strip(fence[0]):
                fence = ""
            continue
        opening = re.match(r"^(`{3,}|~{3,})", stripped)
        if opening:
            fence = opening[1]
            continue
        if not stripped or line.startswith(("    ", "\t")) or stripped.startswith((">", "|", "[", "![")):
            continue
        if _INSTRUCTIONS.search(stripped):
            break
        heading = re.match(r"^#\s+(.+)", stripped)
        setext = i + 1 < len(lines) and re.fullmatch(r"=+", lines[i+1].strip())
        if not title and not prose and (heading or setext):
            title = (heading[1] if heading else stripped)[:180]
        elif stripped.startswith("#"):
            break
        elif not re.fullmatch(r"[=-]+", stripped):
            prose.append(stripped)
    return title, " / ".join(prose)[:1200]


def readme_title(text):
    """Opening Markdown title without examples, instructions, links or code."""
    return clean_evidence(_front(text)[0])


def classify(field, repo, en="", zh="") -> tuple[str, ...]:
    """Return up to two allowlisted keys. Ties without a clear primary stay unclassified."""
    return known_topics(field, repo, en, zh) or ()


def known_topics(field, repo, en="", zh=""):
    """Use None for unseen subjects and () for conflicting or invalid evidence."""
    if field not in TOPICS or not isinstance(repo, dict):
        return ()
    name = _hits(field, repo.get("name"))
    topics = repo.get("topics")
    if not isinstance(topics, (list, tuple)):
        topics = ()
    topics = {tag.casefold() for tag in topics if isinstance(tag, str)}
    tags = {key for tag in topics for key in _hits(field, tag)}
    summary = clean_evidence(repo.get("description"))
    description = set(_hits(field, summary))
    titles, prose = set(), set()
    for readme in (en, zh):
        heading, intro = _front(readme)
        if _normal(clean_evidence(heading)) != _normal(summary):
            titles.update(_hits(field, heading))
        if _normal(clean_evidence(intro)) != _normal(summary):
            prose.update(_hits(field, intro))

    # Generic keys such as "training" alone are too broad to make a positive match.
    # Multiple declared subjects still signal ambiguity unless the title or slug
    # identifies a focus. Incidental wording in a comparison cannot decide it.
    declared = tags | (topics & TOPICS[field].keys())
    if len(declared) > 1 and declared.isdisjoint(name) and len(declared & titles) != 1:
        return ()

    # A translation, a repeated word or a list of aliases is still just one signal.
    candidates = set(name) | tags | description
    if not candidates:
        if not titles:
            return None
        return tuple(titles) if len(titles) == 1 else ()

    def rank(key):
        return (10 * (key in name) + 8 * (key in tags) + 5 * (key in description)
                + 3 * (key in titles) + (key in prose))

    ordered = sorted(candidates, key=rank, reverse=True)
    if len(ordered) > 1 and rank(ordered[0]) == rank(ordered[1]):
        return ()
    result = [ordered[0]]
    if len(ordered) > 1 and (len(ordered) == 2 or rank(ordered[1]) > rank(ordered[2])):
        other = ordered[1]
        if other in name or other in tags or other in titles:
            result.append(other)
    return tuple(result)
