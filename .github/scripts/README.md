# Maintaining the research directory

Publish a public, non-fork repository with content in this organization. Both profile languages will list it automatically under **New projects**. Give it a short public description or a clear first heading if you want a specific title. No edits to the profile, project manifest or GitHub Actions are needed for an ordinary addition.

[Sync public projects](https://github.com/Myles-Physics-Research/.github/actions/workflows/projects.yml) checks at 17 minutes past each hour. It runs once when the directory code or the profile Markdown changes. It reads the public repository list, orders new entries by creation time, shows the first three and folds older entries by year. A code push alone never moves a project to the front. Empty repositories, forks and the profile itself stay out.

A short Chinese question or heading in `README.zh.md` can give the project a Chinese title. A unique relative link to a PDF or a Lean file in the relevant README produces a shortcut after the file is verified. If there are several candidates or none, the project link still works. The personal atlas also reads verified links on `main` the next time it rebuilds. GitHub may queue a run or cache a page.

To feature a project permanently, put its GitHub repository link outside the `projects:auto` markers in both [English](../../profile/README.md) and [Chinese](../../profile/README.zh.md). The next run omits it from the automatic section. Preserve the markers even when the section is empty. Only text between the markers is regenerated. Keep hand-picked links in sync if a featured repository moves.

To check this locally from the profile repository, run `python3 -B .github/scripts/test_projects.py`. These tests use fixtures. Only the workflow updates the public profiles. After 60 days of inactivity in this profile repository, GitHub can [disable the schedule](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/disable-and-enable-workflows). If needed, select **Enable workflow** in Actions.

## 新项目如何收录

在这个组织里发布有内容的公开非派生仓库即可。中英文主页会在「新增项目」中收录它，按仓库创建时间展示前三项，其余按年份折叠。更新代码不改变这个顺序。

仓库简介或 README 一级标题可用作显示名。中文页也会尝试读取 `README.zh.md` 开头明确写出的问题。若相应 README 有唯一且可访问的同仓相对链接，就会配上 PDF 和 Lean 入口。没有这些材料也可以正常出现。

工作流每小时的第 17 分钟检查一次。需要提前检查时，可在本仓库的 Actions 中手动运行 **Sync public projects**。自动区以外的精选条目不会被覆盖。
