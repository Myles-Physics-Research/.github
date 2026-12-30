# How projects appear on this profile

Publish a public, non-fork repository with content in this organization. A specific name, a short description or a clear README heading helps the directory place it. No registration, category choice, artwork or API key is required.

[Sync public projects](https://github.com/Myles-Physics-Research/.github/actions/workflows/projects.yml) is scheduled for minute 17 of every hour. You can also run it from Actions. GitHub may queue a run or cache a page. GitHub can [disable the schedule](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/disable-and-enable-workflows) after 60 days of inactivity in this profile repository. Select **Enable workflow** in Actions if needed.

[Directory inventory](../project-inventory.json) checks both languages against the public repository list and validates local images, including small-screen variants. The first successful sync on or after the 28-day review date refreshes the report in place. A missed run can catch up later. This is independent of the hourly check for new projects.

## Where to find a new project

- A clear match goes below the hand-picked entries in its section. The directory can add a second topic beside the title. Each repository appears once per language.
- A new area starts under **New projects**. At three matching public repositories it can get a separate heading. For an unfamiliar subject, three repositories must share a distinctive compound topic or name prefix, also present in each repository’s English or Chinese README heading or in its description. Ambiguous matches stay under **New projects**.
- Sections show recent additions first by creation date and fold older entries by year. Pushing another commit does not move a repository up. If a new area drops below three members, its remaining projects return to **New projects**.

A short question or heading in `README.zh.md` can give the entry a Chinese title. An unambiguous relative PDF or Lean link in the relevant README becomes a shortcut after the file is verified. The personal atlas can also use these links on `main`.

## Art and curation

`vocabulary.py` defines the bilingual headings. `plates.py` draws a small static SVG for each language and width, checking the approved drawing and the space available for lettering. An unfamiliar topic keeps its English label in both languages and uses a neutral illustration. A rejected drawing leaves all projects accessible under the shared heading. Only generated illustrations go in `profile/art/auto/`.

To feature an entry permanently, link its repository outside the `projects:auto` markers in both [English](../../profile/README.md) and [Chinese](../../profile/README.zh.md). Preserve the paired markers. Only text inside them is regenerated. Check the profiles offline using `python3 -B -m unittest discover -s .github/scripts -p 'test_*.py'`.

## 新项目如何收录

在本组织发布有内容的公开、非派生仓库即可。目录会参考仓库名、主题标签、简介和中英文 README 的开头。标题清楚就好，不需要填表或做图。中英文共用一份分组结果，项目只在主栏目出现一次。

已有方向的新项目接在精选条目后面。新方向先放在「新增项目」，同一方向满三个仓库后再单独成栏。词表之外的方向要有共同的英文复合标签或仓库名前缀，该英文词组还要完整出现在每个项目的中文或英文 README 标题或仓库简介中。系统沿用这个英文名称，配一幅抽象图。分类不明确、标题太长或图稿校验未通过时，项目仍留在「新增项目」。如果独立栏目的项目减少到三个以下，剩余项目也会回到这里。

目录按仓库创建时间排序，较早的条目按年份折叠。工作流计划在每小时第 17 分钟检查一次，也可以在 Actions 中运行 **Sync public projects**。更新代码不改变这个顺序。

[目录盘点](../project-inventory.json)每隔 28 天核对公开仓库与双语目录，检查引用的本地插图及各尺寸版本。到期后由下一次成功的同步覆盖这份报告。新项目仍按小时检查，无需等到盘点日。

中文标题可以来自 `README.zh.md` 开头的问题或标题。README 中的 PDF、Lean 相对链接在同类唯一且文件可访问时才会生成快捷入口。要长期保留手选条目，把仓库链接放在两份主页的自动标记区外即可。请保留所有成对的标记。
