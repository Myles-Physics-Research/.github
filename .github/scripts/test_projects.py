"""Offline tests. Run python3 -B .github/scripts/test_projects.py."""

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch

import projects as p


ORG = "Myles-Math-Research"
BASE = "https://github.com/" + ORG + "/"
EMPTY = p.START + "\n" + p.END
TEXT = "Intro\n\n" + EMPTY + "\n\nFooter\n"


def row(name, org=ORG, **changes):
    fields = dict(name=name, owner={"login": org, "id": p.OWNERS[org]}, fork=False,
                  private=False, visibility="public", size=1, disabled=False, default_branch="main",
                  created_at="2026-01-01T00:00:00Z", pushed_at="2026-06-01T00:00:00Z")
    return {**fields, **changes}


def api(*rows, org=ORG, branch=None):
    data = [row(".github", org=org), *rows]

    def get(path):
        if path == f"orgs/{org}":
            return {"id": p.OWNERS[org], "public_repos": len(data)}
        if path.startswith(f"orgs/{org}/repos?type=public&"):
            page = int(path.split("&page=")[1])
            return data[(page - 1) * 100:page * 100]
        if path.startswith(f"repos/{org}/") and path.endswith("/branches?per_page=1"):
            return branch[path.split("/")[2]]
        raise AssertionError(path)
    return get


class ProfileTests(unittest.TestCase):
    def test_links_in_either_syntax(self):
        manual = f"""
<details>
<summary>Research</summary>

<a href="{BASE}ONE/blob/main/README.zh.md" title="Question"><picture>
  <img src="{BASE}image/raw/main/photo.png"></picture></a>
[![Label]({BASE}image/raw/main/pic.png)]({BASE}two)
[Proof]({BASE.lower()}three/blob/main/File.lean) · [PDF]({BASE}three/blob/main/paper.pdf)
[Four]({BASE}four#heading)
<https://github.com/{ORG}/five/>
[section]: {BASE}six/tree/main
{BASE}seven

</details>"""
        self.assertEqual(p.parse(TEXT + manual, ORG).covered,
                         {"one", "two", "three", "four", "five", "six", "seven"})

    def test_external_urls_do_not_count(self):
        for link in ("https://github.com/Elsewhere/example",
                     f"https://github.com.invalid/{ORG}/example",
                     f"https://notgithub.com/{ORG}/example",
                     f"https://github.com@elsewhere.org/{ORG}/example",
                     "https://elsewhere.org/?next=" + BASE + "example",
                     "https://elsewhere.org/" + BASE + "example"):
            self.assertFalse(p.parse(TEXT + f'[Text]({link}) <a href="{link}">X</a>', ORG).covered)
        self.assertFalse(p.parse(TEXT + f"<!-- [hidden]({BASE}example) -->", ORG).covered)
        teaser = f'<a href="https://other.org/test" title="More {BASE}example">Test</a>'
        self.assertFalse(p.parse(TEXT + teaser, ORG).covered)

    def test_generated_block_is_replaced_not_appended(self):
        for org in p.OWNERS:
            read = Mock(return_value=None)
            items = [row("Just-added", org)]
            new = p.render(p.parse(TEXT, org), org, items, "en", read)
            self.assertIn('\n</picture>\n\nJust added<br>\n<a ', new)
            self.assertIn(f'<a href="https://github.com/{org}/Just-added">', new)
            self.assertEqual(p.render(p.parse(new, org), org, items, "en", read), new)
            self.assertEqual(p.render(p.parse(new, org), org, [], "en", read), TEXT)
            curated = f"\n[Manual](https://github.com/{org}/just-added/blob/main/x)"
            parsed = p.parse(new + curated, org)
            self.assertEqual(p.render(parsed, org, items, "en", read), TEXT + curated)

    def test_responsive_heading_for_all_profiles(self):
        for org in p.OWNERS:
            for lang, title in (("en", "New projects"), ("zh", "新增项目")):
                profile = p.parse(TEXT, org)
                read = Mock(return_value=None)
                self.assertEqual(p.render(profile, org, [], lang, read), TEXT)
                text = p.render(profile, org, [row("new-paper", org)], lang, read)
                art = f"https://raw.githubusercontent.com/{org}/.github/main/profile/art/new-{lang}"
                limit = 979 if lang == "en" else 749
                self.assertEqual(text.split("<picture>")[1].split("</picture>")[0].splitlines()[1:], [
                    f'  <source media="(max-width: 368px) and (prefers-color-scheme: dark)" srcset="{art}-xs.svg#night">',
                    f'  <source media="(max-width: 368px)" srcset="{art}-xs.svg">',
                    f'  <source media="(max-width: 512px) and (prefers-color-scheme: dark)" srcset="{art}-m.svg#night">',
                    f'  <source media="(max-width: 512px)" srcset="{art}-m.svg">',
                    f'  <source media="(max-width: {limit}px) and (prefers-color-scheme: dark)" srcset="{art}-tab.svg#night">',
                    f'  <source media="(max-width: {limit}px)" srcset="{art}-tab.svg">',
                    f'  <source media="(prefers-color-scheme: dark)" srcset="{art}.svg#night">',
                    f'  <img width="100%" src="{art}.svg" alt="{title}">',
                ])
                self.assertEqual(text.count("<picture>"), 1)
                self.assertNotIn("### ", text)
                self.assertIn(f'<a href="https://github.com/{org}/new-paper">', text)
                self.assertIn(f"/open-{lang}.svg", text)
                self.assertNotIn("new-paper/blob/", text)

    def test_new_project_and_later_push_to_an_old_repo(self):
        with TemporaryDirectory(dir=Path(__file__).parent) as temp:
            folder = Path(temp)
            files = [folder / filename for filename in p.PROFILES]
            for path in files:
                path.write_bytes(TEXT.encode())
            old = row("old-project")
            new = row("new-project", created_at="2026-05-02T00:00:00Z")
            read = Mock(return_value=None)
            p.sync(ORG, folder, api(old), read)
            p.sync(ORG, folder, api(old, new), read)
            for path in files:
                text = path.read_text(encoding="utf-8")
                self.assertLess(text.index(BASE + "new-project"), text.index(BASE + "old-project"))
                self.assertEqual(text.count("<picture>"), 1)
                self.assertEqual(text.count('height="34"'), 2)
            old["pushed_at"] = "2026-12-31T00:00:00Z"
            with patch.object(Path, "write_bytes") as write:
                p.sync(ORG, folder, api(new, old), read)
                write.assert_not_called()

    def test_three_visible_then_older_projects_folded_by_year(self):
        projects = [row(f"paper-{i:03}", created_at=f"{2025 + (i >= 100)}-01-01T00:00:00Z")
                    for i in range(105)]
        ordered = p.public_projects(ORG, set(), api(*projects))
        profile = p.parse(TEXT + f"\n[Curated]({BASE}paper-104)", ORG)
        for lang in ("zh", "en"):
            read = lambda url, method: None
            small = p.render(profile, ORG, ordered[:4], lang, read)
            self.assertNotIn("<details>", small)
            text = p.render(profile, ORG, ordered, lang, read)
            self.assertEqual(text.count("<details>"), 2)
            self.assertEqual(text.count("</details>"), 2)
            self.assertEqual(text.split("<details>")[0].count("<br>\n<a "), 3)
            self.assertEqual(text.count("<br>\n<a "), 104)
            self.assertNotIn("\n- ", text)
            self.assertNotIn("\n  <a ", text)
            self.assertIn("<summary>2026 年 · 1 个项目</summary>" if lang == "zh"
                          else "<summary>2026 · 1 project</summary>", text)
            self.assertIn("<summary>2025 年 · 100 个项目</summary>" if lang == "zh"
                          else "<summary>2025 · 100 projects</summary>", text)
            urls = list(p.links(text[:text.index(p.END)]))
            self.assertEqual(urls, [BASE + repo["name"] for repo in ordered[1:]])
            self.assertEqual(p.render(p.parse(text, ORG), ORG, ordered, lang, read), text)

    def test_short_chinese_question_only_when_clear(self):
        repo = row("graph-bounds", description="A short English description.")
        question = "给定边数，图中最多有多少个三角形？"
        document = ("# 题目\n<!-- 这是答案吗？ -->\n~~~\n这是什么代码？\n~~~\n"
                    "如何运行本项目？\n\n## **问题：" + question + "**\n")
        entry = p.entry(ORG, repo, "zh", Mock(return_value=document))
        self.assertTrue(entry.startswith(question + "<br>\n<a "))
        self.assertIn("/blob/main/README.zh.md", entry)
        self.assertEqual(p.label(repo, "en", document), repo["description"])
        self.assertEqual(p.label(row("test", description="更短的描述"), "zh", document), "更短的描述")
        for uncertain in [None, "这只是介绍。", "如何复现？", "一问一答？哪一个？",
                          "请点击[链接](x)？", "这是一个太长的提问" * 13 + "？"]:
            self.assertEqual(p.label(repo, "zh", uncertain), "Graph bounds")
        fallback = p.entry(ORG, repo, "zh", Mock(side_effect=[None, question]))
        self.assertTrue(fallback.startswith("Graph bounds<br>\n<a "))
        self.assertNotIn("README.zh.md", fallback)

    def test_human_title_without_a_description(self):
        project = row("circles-13", description=None)
        title = "Four-point circles on thirteen points"
        entry = p.entry(ORG, project, "en", Mock(return_value="# " + title))
        self.assertTrue(entry.startswith(title + "<br>\n"))
        self.assertEqual(p.label(project, "en", "# [A title](example)"), "Circles 13")
        self.assertEqual(p.label(project, "zh", "# " + title), "Circles 13")
        self.assertEqual(p.label(project, "en", "# README"), "Circles 13")

    def test_job_token_only_for_own_public_listing(self):
        env = {"GITHUB_ACTIONS": "true", "GITHUB_REPOSITORY": ORG + "/.github", "GH_TOKEN": "mock"}
        with patch.object(p.os, "environ", env), patch.object(p, "urlopen", side_effect=OSError) as network:
            for path, authorized in [(f"orgs/{ORG}", True), (f"orgs/{ORG}/repos?type=public", True),
                                     ("orgs/Myles-AI-Research/repos?type=public", False),
                                     (f"repos/{ORG}/test/branches?per_page=1", False)]:
                with self.assertRaises(OSError):
                    p.get_json(path)
                request = network.call_args.args[0]
                self.assertEqual(request.get_header("Authorization"), "Bearer mock" if authorized else None)
                self.assertNotIn("Authorization", request.headers)
            with self.assertRaises(OSError):
                p.raw_file("https://raw.githubusercontent.com/" + ORG + "/test/main/README.md", "GET")
            self.assertIsNone(network.call_args.args[0].get_header("Authorization"))
            env.pop("GITHUB_ACTIONS")
            with self.assertRaises(OSError):
                p.get_json(f"orgs/{ORG}")
            self.assertIsNone(network.call_args.args[0].get_header("Authorization"))

    def test_invalid_markers(self):
        for text in ("", TEXT + p.START, TEXT + p.END, p.END + "\n" + p.START,
                     p.START + p.END, "inline " + EMPTY, EMPTY + "suffix"):
            with self.assertRaises(ValueError):
                p.parse(text, ORG)

    def test_public_nonempty_and_newest_first(self):
        get = api(row("old"), row("recent", size=0, created_at="2026-04-01T00:00:00Z"),
                  row("empty", size=0, pushed_at=None), row("fork", fork=True),
                  row("disabled", disabled=True), row("archived", archived=True,
                                                      created_at="2026-02-01T00:00:00Z"),
                  branch={"recent": [{"name": "main"}], "empty": []})
        self.assertEqual([r["name"] for r in p.public_projects(ORG, set(), get)], ["recent", "archived", "old"])

    def test_pagination_and_owner_checks(self):
        for org in p.OWNERS:
            rows = [row(f"repo{i}", org) for i in range(103)]
            got = [r["name"] for r in p.public_projects(org, set(), api(*rows, org=org))]
            self.assertEqual(len(got), 103)
            self.assertIn("repo102", got)
        for entry in (row("wrong", owner={"login": ORG, "id": 1}), row("REPO"),
                      row("private", private=True), row("a/b"), row("..")):
            with self.assertRaises(ValueError):
                p.public_projects(ORG, set(), api(row("repo"), entry))

    def test_languages_and_failure_behaviour(self):
        with TemporaryDirectory(dir=Path(__file__).parent) as temp:
            folder = Path(temp)
            en, zh = (folder / f for f in p.PROFILES)
            en.write_bytes((TEXT + f"\n[A]({BASE}a)").encode())
            zh.write_bytes(TEXT.replace("\n", "\r\n").encode())
            get = api(row("a"), row("b"))
            read = Mock(return_value=None)
            p.sync(ORG, folder, get, read)
            self.assertEqual(en.read_text().count(BASE + "a"), 1)
            self.assertIn(f'href="{BASE}b"', en.read_text())
            self.assertIn('alt="新增项目"', zh.read_text(encoding="utf-8"))
            self.assertIn(f'href="{BASE}a"', zh.read_text(encoding="utf-8"))
            self.assertNotIn(b"\n", zh.read_bytes().replace(b"\r\n", b""))
            with patch.object(Path, "write_bytes") as write:
                p.sync(ORG, folder, get, read)
                with self.assertRaises(ValueError):
                    p.sync(ORG, folder, lambda path: get(path) if "?" not in path else [])
                with self.assertRaises(TimeoutError):
                    p.sync(ORG, folder, api(row("another")), Mock(side_effect=TimeoutError))
                with self.assertRaises(TimeoutError):
                    p.sync(ORG, folder, api(row("another")), Mock(side_effect=[None, TimeoutError]))
                write.assert_not_called()
            before = en.read_bytes()
            zh.write_bytes(b"markers missing")
            with self.assertRaises(ValueError):
                p.sync(ORG, folder, api(row("new")), read)
            self.assertEqual(en.read_bytes(), before)

    def test_icon_markup_and_verified_relative_materials(self):
        raw = f"https://raw.githubusercontent.com/{ORG}/test/next/"
        icon = f"https://raw.githubusercontent.com/{ORG}/.github/main/profile/art/"
        zh = '[论文](./manuscript/a%20b.pdf#page=2) <a href="proof/Final.lean">证明</a>'
        resources = {
            (raw + "README.zh.md", "GET"): zh,
            (raw + "manuscript/a%20b.pdf", "HEAD"): True,
            (raw + "proof/Final.lean", "HEAD"): True,
        }

        def read(url, method):
            return resources.pop((url, method))

        result = p.entry(ORG, row("test", default_branch="next", description="几何问题"), "zh", read)
        self.assertEqual(result, '几何问题<br>\n'
                         f'<a href="{BASE}test/blob/next/README.zh.md">'
                         f'<img src="{icon}open-zh.svg" height="34" alt="项目"></a>'
                         f'<a href="{BASE}test/blob/next/manuscript/a%20b.pdf">'
                         f'<img src="{icon}pdf.svg" height="34" alt="PDF"></a>'
                         f'<a href="{BASE}test/blob/next/proof/Final.lean">'
                         f'<img src="{icon}lean.svg" height="34" alt="Lean"></a>')
        self.assertFalse(resources)
        self.assertEqual(p.parse(TEXT + result, ORG).covered, {"test"})

    def test_private_or_uncertain_materials_are_not_guessed(self):
        text = """
[Other](https://github.com/other/repo/x.pdf)
[File without extension](pdf)
[Absolute](/x.pdf)
[Wrong](../paper.pdf) [Parent](%2e%2e/paper.pdf) [Strange](//host/x.lean)
[Code](proof/One.lean) [More code](proof/Two.lean)
<!-- [Old](other.pdf) -->
[Missing](main.pdf)
"""
        self.assertEqual(list(p.materials(text)), [("pdf", "main.pdf")])
        read = Mock(side_effect=[None, text, None])
        result = p.entry(ORG, row("name-here", description='<img src="fake">'), "zh", read)
        self.assertTrue(result.startswith("Name here<br>"))
        self.assertEqual(result.count("<a "), 1)
        self.assertIn(f'href="{BASE}name-here"', result)
        self.assertNotIn("fake", result)

    def test_no_project_reads_if_already_curated_and_cache_across_languages(self):
        with TemporaryDirectory(dir=Path(__file__).parent) as temp:
            folder = Path(temp)
            for filename in p.PROFILES:
                (folder / filename).write_bytes((TEXT + f"\n[A]({BASE}a)").encode())
            read = Mock(return_value=None)
            p.sync(ORG, folder, api(row("a", size=0)), read)
            read.assert_not_called()
            p.sync(ORG, folder, api(row("a"), row("b")), read)
            self.assertEqual(read.call_count, 2)
            self.assertTrue(all("/b/main/README" in c.args[0] for c in read.call_args_list))
            en = (folder / "README.md").read_text(encoding="utf-8")
            self.assertIn('/open-en.svg" height="34" alt="Project"', en)


if __name__ == "__main__":
    unittest.main()
