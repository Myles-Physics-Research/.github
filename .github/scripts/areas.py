"""Stable, bilingual areas. A subject can refine an area without creating a new heading."""

from collections import Counter
from dataclasses import dataclass
import re

from classify import _hits, clean_evidence, readme_title
from sections import GENERAL, PHRASE, emerging_terms
from vocabulary import TOPICS


# The first nonempty areas are visible first. Each key owns its illustration.
# Fine-grained subjects on the right share a parent before we resolve ambiguity.
AREAS = {
    "Math": {
        "discrete": ("graph-theory", "combinatorics"),
        "geometry": ("geometry", "differential-geometry"),
        "matrix": ("matrix",),
        "algorithms": ("puzzles",),
        "number-theory": ("number-theory",),
        "probability": ("probability",),
        "dynamical-systems": ("dynamical-systems",),
        "analysis": ("analysis",),
        "topology": ("topology",),
        "differential-equations": ("differential-equations",),
        "statistics": ("statistics",),
        "optimization": ("optimization",),
        "logic": ("logic",),
        "numerical-analysis": ("numerical-analysis",),
    },
    "Physics": {
        "cosmology": ("cosmology",),
        "gravity": ("orbits", "light", "gravitational-waves"),
        "quantum-mechanics": ("quantum-mechanics",),
        "mechanics": (),
        "optics": ("quantum-optics",),
        "electromagnetism": ("electromagnetism",),
        "statistical-physics": ("statistical-physics", "thermodynamics"),
        "condensed-matter": ("condensed-matter",),
        "particle-physics": ("particle-physics",),
        "nuclear-physics": ("nuclear-physics",),
        "astrophysics": ("astrophysics",),
        "fluid-dynamics": ("fluid-dynamics",),
        "plasma-physics": ("plasma-physics",),
        "quantum-information": ("quantum-computing",),
    },
    "AI": {
        "memory": ("memory",),
        "language-models": ("language-models",),
        "training": ("training",),
        "learning-theory": (),
        "inference": ("inference",),
        "reinforcement-learning": ("reinforcement-learning",),
        "attention": ("attention",),
        "decisions": ("decisions",),
        "agents": ("agents",),
        "generative-models": ("generative-models",),
        "vision": ("vision",),
        "multimodal": ("multimodal",),
        "robotics": ("robotics",),
        "speech": ("speech",),
        "retrieval": ("retrieval",),
        "graph-learning": ("graph-learning",),
        "ai-safety": ("ai-safety", "interpretability"),
    },
}

# Use the existing reviewed lettering and artwork wherever the subject is unchanged.
# The last item selects an illustration, including legacy art in profile/art.
CUSTOM = {
    "discrete": ("Graphs and combinatorics", "图论与组合数学", "graph-theory"),
    "geometry": ("Geometry", "几何学", "geometry"),
    "algorithms": ("Algorithms", "算法与复杂性", "puzzles"),
    "gravity": ("Gravitation", "引力与黑洞", "light"),
    "mechanics": ("Classical mechanics", "经典力学", "orbits"),
    "optics": ("Optics", "光学", "quantum-optics"),
    "quantum-information": ("Quantum information", "量子信息", "quantum-computing"),
    "learning-theory": ("Learning theory", "学习理论", "interpretability"),
    "studies": ("Independent studies", "独立课题", None),
}
FIXED = {"memory", "training", "inference", "attention", "decisions", "matrix"}
PARENTS = {field: {k: area for area, keys in groups.items() for k in (*keys, area)}
           for field, groups in AREAS.items()}
# Optional topic "area-<key>" is only needed to correct a tie or an unwanted placement.
# These precise phrases identify the object of study, not a method or a proof assistant.
SIGNALS = {
    "Math": {
        "discrete": ("bipartite graph", "bipartite graphs", "bipartite crossings", "complete graph",
                     "ramsey", "cycle clique", "additive combinatorics", "sum product",
                     "extremal graph theory", "二部图", "拉姆齐", "圈与团", "加法组合", "和积猜想"),
        "geometry": ("empty rectangles", "empty rectangle", "convex geometry", "lattice rectangles",
                     "incidence geometry", "algebraic geometry", "lattice points", "buffon",
                     "overhang", "rational distances", "epsilon nets", "space curves",
                     "格点集", "凸几何", "空矩形", "代数几何", "有理距离", "弱 ε 网", "布丰"),
        "probability": ("broadcast trees", "tree reconstruction", "percolation", "optimal stopping",
                        "stochastic process", "broadcasting on trees", "random graph", "random graphs",
                        "概率", "最优停止", "传话树", "渗流", "随机图"),
        "matrix": ("linear algebra", "abstract algebra", "algebraic complexity", "galois theory",
                   "tensor rank", "lie algebras", "representation theory", "群论", "表示论", "李代数"),
        "algorithms": ("computational complexity", "algorithm design", "shortest solution",
                       "shortest paths", "approximation algorithms", "combinatorial puzzles",
                       "计算复杂性", "算法设计", "拼图", "最短解"),
        "dynamical-systems": ("hamiltonian systems", "period function", "periodic orbits",
                              "hexagon period", "周期轨道", "哈密顿系统", "六边形的周期"),
        "number-theory": ("diophantine approximation", "rational runners", "lonely runner",
                          "analytic number theory", "丢番图逼近", "孤独跑者", "分数速度跑者"),
        "optimization": ("optimal control", "operations research", "运筹学", "最优控制"),
        "numerical-analysis": ("numerical linear algebra", "finite element methods", "数值线性代数"),
    },
    "Physics": {
        "cosmology": ("bounce depth", "bounce depths", "cosmological bounce", "cosmological bounces",
                      "bounce spectrum", "cosmic topology", "cosmic microwave background", "cosmic expansion",
                      "cyclic universe", "cyclic universes", "milne universe", "milne universes", "flrw",
                      "宇宙反弹", "宇宙拓扑", "循环宇宙", "米尔恩宇宙"),
        "gravity": ("black holes", "black hole", "kerr", "hawking radiation", "general relativity",
                    "event horizon", "黑洞", "霍金辐射", "引力波", "广义相对论"),
        "mechanics": ("classical mechanics", "analytical mechanics", "rigid body", "elasticity",
                      "classical dynamics", "经典力学", "刚体", "弹性力学"),
        "optics": ("optics", "optical fibers", "photonics", "wave optics", "光学", "光子学"),
        "quantum-mechanics": ("quantum clock", "quantum clocks", "quantum measurement",
                              "quantum physics", "quantum noise", "量子钟", "量子测量", "量子物理"),
        "quantum-information": ("quantum information", "quantum channels", "quantum communication",
                                "量子信息", "量子通信", "量子信道"),
    },
    "AI": {
        "language-models": ("shared softmax", "mixture of softmaxes", "softmax head", "softmax robustness",
                            "sharing or widening a softmax", "next token prediction", "输出层", "共享预测头"),
        "learning-theory": ("learning theory", "compositional generalization", "generalization bounds",
                            "permutation composition", "approximation theory", "expressivity",
                            "学习理论", "泛化界", "长度泛化", "表达能力"),
        "reinforcement-learning": ("grpo", "maxrl", "policy gradient", "policy optimization",
                                   "policy learning", "强化学习", "策略梯度"),
        "training": ("gradient descent", "training precision", "optimizer states", "fine tuning",
                     "adam", "lora merge", "模型合并", "训练精度"),
        "inference": ("token sampling", "top p sampling", "nucleus sampling", "expert placement",
                      "mixture of experts", "moe", "speculative decoding", "kv cache", "推测解码", "专家路由"),
        "attention": ("distillation", "mask audit", "attention visibility", "attention mask", "模型蒸馏", "核验"),
        "decisions": ("decision making", "decision theory", "information theory", "active learning", "信息论", "决策理论"),
    },
}

def title(field, key, lang):
    words = CUSTOM.get(key) or TOPICS[field].get(key)
    if not words:
        return key.replace("-", " ").capitalize()
    return words[int(lang == "zh")]


def signals(field, value):
    text = re.sub(r"[\s_\-‐‑–—]+", " ", clean_evidence(value).casefold())
    result = set()
    if not text:
        return result
    for key, phrases in SIGNALS[field].items():
        for phrase in phrases:
            if (phrase in text and (not phrase.isascii() or
                    re.search(r"(?<![a-z0-9])" + re.escape(phrase) + r"(?![a-z0-9])", text))):
                result.add(key)
                break
    return result


def primary(field, row, en="", zh=""):
    """Rank evidence by role. Never use the number of synonyms to break a tie."""
    parent = PARENTS[field]
    tags = {t.casefold() for t in row.get("topics") or () if isinstance(t, str)}
    manual = {parent[t[5:]] for t in tags if t.startswith("area-") and t[5:] in parent}
    if manual:
        return next(iter(manual)) if len(manual) == 1 else ""
    scores = Counter()
    for weight, values in ((12, (readme_title(en), readme_title(zh))),
                           (10, (row["name"],)), (7, tags),
                           (4, (row.get("description"),))):
        specific, broad = set(), set()
        for text in values:
            specific.update(signals(field, text))
            broad.update(parent[k] for k in _hits(field, text) if k in parent)
            if values is tags and text in parent:
                broad.add(parent[text])
        if "numerical-analysis" in specific:
            specific.discard("matrix")
        if field == "Physics" and "cosmology" in specific:
            specific.discard("gravity")
        for key in specific | broad:
            scores[key] += weight + (4 if key in specific else 0)
    best = scores.most_common(2)
    if not best or (len(best) == 2 and best[0][1] == best[1][1]):
        return ""
    return best[0][0]


# A genuinely new, independently evidenced area can grow out of the index.
# Ambiguous claims do not turn a language, framework or publishing tool into a field.
PROMOTE = 5
STOP = GENERAL | set("formal verification mathlib theorem proving proofs prover type checked checking open source reproducible manuscript programming code citation examples public repository".split())


@dataclass(frozen=True)
class Placement:
    area: str
    subject: str = ""


def plan(field, projects, intros, curated):
    choices, unknown = {}, {}
    for row in projects:
        k = row["id"]
        en, zh = intros.get(k, ("", ""))
        area = curated[k]["area"] if k in curated else primary(field, row, en, zh)
        if area:
            if area not in AREAS[field]:
                raise ValueError("Unknown editorial area")
            choices[k] = Placement(area)
        else:
            terms = set(emerging_terms(row, en, zh))
            terms = {t for t in terms if not STOP.intersection(t.split("-"))
                     and t not in PARENTS[field] and t != "studies"
                     and PHRASE.fullmatch(t) and max(map(len, t.split("-"))) <= 13}
            unknown[k] = next(iter(terms)) if len(terms) == 1 else ""
    counts = Counter(unknown.values())
    for k, term in unknown.items():
        promote = term and counts[term] >= PROMOTE
        choices[k] = Placement(term if promote else "studies", "" if promote else term)
    return choices
