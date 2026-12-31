# Research directory

Publish a public repository with a default-branch commit in this organization. The next successful [directory sync](https://github.com/Myles-Physics-Research/.github/actions/workflows/projects.yml) includes it. No registration, extra file, illustration or paid service is required. The schedule requests a run at minute 17 of every hour. GitHub can queue runs. For a release that should appear immediately, run **Sync public projects** from Actions.

## How the directory works

- One public inventory feeds both languages. Forks, empty repositories, disabled repositories and the profile repository are excluded. A repository appears once, even when it has several topics.
- Only occupied areas are shown. An established area appears with its first entry. Up to three entries remain visible. In larger areas the first two are visible and the rest are available under a single disclosure.
- Each new project uses its title, name, GitHub topics and description. Newly discovered projects appear first in order of creation. A later push can update links without moving an entry. Wording and order for reviewed projects are kept in [selection.py](selection.py) by repository ID, so renames retain their placement.
- In a tie the project stays visible under **Independent studies**. A new subject can get a separate heading when five repositories share an unambiguous, independently supported compound name. A shared software or proof tool does not qualify.
- To correct a new project's placement, optionally add one GitHub topic from the table below. Reviewed entries have editorial priority. A change to their classification can be made in [selection.py](selection.py).
- When a paper or Lean entry point is clearly identified in a README, the generator checks the file before linking. Ambiguous links are omitted. A link to a Lean file describes an entry point. The repository documents proof coverage.
- [area_art.py](area_art.py) reuses reviewed drawings. Generated illustrations are static, with four sizes and two languages. If a drawing fails, the section is still published with a text heading.

## 新项目如何收录

在本组织发布有内容的公开仓库后，下一次成功同步会同时更新中英文目录。无需填写分类表、制作插图或配置付费服务。同步计划在每小时第 17 分钟触发，实际执行可能延后。正式发布时可从 Actions 手动运行 **Sync public projects**。

- 同一仓库只列一次。已有大类从第一项起显示，空类不显示。超过三项时，先展示两项，其余可以展开。
- 程序参考双语标题、仓库名、GitHub Topics 和简介。新项目按建仓日期排列，后续推送不会打乱次序。已审阅的条目按仓库 ID 保留题名和归类，改名时链接跟随更新。
- 暂时难以判断的项目会保留原题，列入「独立课题」。若五个仓库有同一个明确的复合主题，且各自的标题或简介能佐证它，就可单独成栏。
- 新项目需要纠正分类时，可选用下表中的一个 GitHub 标签。已审阅的条目由 [selection.py](selection.py) 管理。仓库的归属、网址与置顶均独立于此目录。
- 插图使用已有设计。缺图时保留文字标题和全部链接。项目说明里记录了 Lean 实际核验的范围。

## Areas · 大类

| English | 中文 | Optional GitHub topic |
| --- | --- | --- |
| Cosmology | 宇宙学 | `area-cosmology` |
| Gravitation | 引力与黑洞 | `area-gravity` |
| Quantum mechanics | 量子力学 | `area-quantum-mechanics` |
| Classical mechanics | 经典力学 | `area-mechanics` |
| Optics | 光学 | `area-optics` |
| EM fields | 电磁学 | `area-electromagnetism` |
| Statistical physics | 统计物理 | `area-statistical-physics` |
| Condensed matter | 凝聚态物理 | `area-condensed-matter` |
| Particle physics | 粒子物理 | `area-particle-physics` |
| Nuclear physics | 核物理 | `area-nuclear-physics` |
| Astrophysics | 天体物理 | `area-astrophysics` |
| Fluid dynamics | 流体力学 | `area-fluid-dynamics` |
| Plasma physics | 等离子体物理 | `area-plasma-physics` |
| Quantum information | 量子信息 | `area-quantum-information` |

## Maintenance · 维护

Keep the directory marker and the single pair of project markers intact in both profile files. The generator owns the block between them. The masthead, introduction and footer stay outside the block. Run `python3 -B -m unittest discover -s .github/scripts -p 'test_*.py'` and `python3 -B .github/scripts/plates.py` before release. The [inventory](../project-inventory.json) separately audits image references and coverage every 28 days. GitHub may [disable scheduled workflows after prolonged inactivity](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/disable-and-enable-workflows). The directory remains readable if a sync is delayed.

保留两种语言的目录标记和唯一一对自动区块标记。简介、横幅和页尾放在区块外。同步时先核对公开仓库清单，再核对双语项目顺序和数量。每 28 天另行[盘点](../project-inventory.json)一次图片和收录情况。
