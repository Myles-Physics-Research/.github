"""Assign stable bilingual groups without using push times."""

from collections import Counter
from dataclasses import dataclass
import re

from classify import clean_evidence, known_topics, readme_title
from vocabulary import EXISTING, TOPICS

MIN_SERIES = 3
SERIES = 'series'
KEY = r'[a-z][a-z0-9-]{0,45}'
REGION = re.compile(
    rf'^<!-- projects:auto:(?P<key>{KEY}):start -->(?P<eol>\r?\n).*?'
    r'^<!-- projects:auto:(?P=key):end -->(?=\r?$)', re.M | re.S
)


def slots(text, field):
    blocks = list(REGION.finditer(text))
    keys = [m['key'] for m in blocks]
    if (text.count('<!-- projects:auto:') != 2 + 2 * len(keys)
            or len(keys) != len(set(keys))
            or (keys and keys != [*EXISTING[field], SERIES])):
        raise ValueError('Missing, extra or nested section markers')
    if blocks and text.index('<!-- projects:auto:end -->') > blocks[0].start():
        raise ValueError('Overlapping project sections')
    return keys


def fill(text, groups):
    def insert(match):
        key, newline = match['key'], match['eol']
        content = groups.get(key, '').strip()
        body = '\n' + content + '\n\n' if content else ''
        return (f'<!-- projects:auto:{key}:start -->' + newline
                + body.replace('\n', newline) + f'<!-- projects:auto:{key}:end -->')
    return REGION.sub(insert, text)


# Ignore infrastructure and common publication words.
GENERAL = frozenset("""
draft drafts working release releases public setup local getting started start
guide guides templates basics document documents documentation docs under review
misc other miscellaneous various files repository stable version versions latest
package packages project personal home website blog assets pages tutorial tutorials
github readme repo repos repositories research lab labs project projects
demo example examples sample starter template collection archive notes data results
model models toolkit tool tools experiment experiments test tests benchmark
benchmarks scripts library code open source work study studies personal
application programming package simulation solver paper papers challenge
analysis theoretical numerical method methods introduction foundations practical
learning deep neural network networks computer science intelligence machine
python java julia cpp rust javascript markdown latex typst lean leanprover theorem
proof proofs formal formalization verification math mathematics mathematical
physics physical for and with the from using new old short long first
""".split())
PHRASE = re.compile(r'[a-z]{3,}(?:-[a-z]{3,}){1,2}')
TEMPLATE = re.compile(
    r'\b(?:templates?|boilerplate|placeholder|starter kit|hello world|coming soon|'
    r'under construction|quick start|getting started|work in progress)\b'
    r'|仓库模板|项目模板|使用说明|快速开始|待完善', re.I)


def emerging_terms(row, intro, zh=''):
    """Require an explicit compound topic or prefix plus a matching title or description."""
    name = row['name'].lower().replace('_', '-')
    prefix = '-'.join(name.split('-')[:2])
    tags = {t for t in (row.get('topics') or []) if isinstance(t, str)}
    sources = (readme_title(intro), readme_title(zh), clean_evidence(row.get('description')))
    # A separator in a URL or a boundary between sources cannot join two words.
    sources = [re.sub(r'[ \t_\-‐‑–—]+', ' ', text.lower()) for text in sources]
    evidence = [text for text in sources if text and not TEMPLATE.search(text)]
    for term in sorted(tags | {prefix}):
        if not PHRASE.fullmatch(term) or len(term) > 21:
            continue
        words = term.split('-')
        if len(set(words)) < len(words) or GENERAL.intersection(words):
            continue
        phrase = re.compile(r'(?<![a-z0-9])' + ' '.join(words) + r'(?![a-z0-9])')
        if any(phrase.search(text) for text in evidence):
            yield term


@dataclass(frozen=True)
class Route:
    primary: str
    secondary: str = ''


def plan(field, projects, intros):
    routes, unknown = {}, {}
    for row in projects:
        name = row['name']
        en, zh = intros[name]
        keys = known_topics(field, row, en, zh)
        if keys is not None:
            routes[name] = Route(*keys) if keys else Route('')
        else:
            unknown[name] = [term for term in emerging_terms(row, en, zh)
                             if term not in TOPICS[field] and term != SERIES]
    counts = Counter(term for terms in unknown.values() for term in terms)
    for name, terms in unknown.items():
        eligible = [t for t in terms if counts[t] >= MIN_SERIES]
        routes[name] = Route(eligible[0] if len(eligible) == 1 else '')
    return routes


def title(field, key, lang):
    if key in TOPICS[field]:
        return TOPICS[field][key][lang == 'zh']
    if not PHRASE.fullmatch(key):
        raise ValueError('Unrecognized topic')
    # Retain the evidence-backed English name until a translation is available.
    return key.replace('-', ' ').capitalize()
