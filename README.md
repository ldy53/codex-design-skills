# Codex Design Skills · AI 设计工作流合集

一个面向海报、品牌视觉、包装、Photoshop、Illustrator、Blender、字体和动效设计的公开技能安装包与上游索引。

## 你会得到什么

- **59 个第三方 Skill 入口**，按用途分成 14 组；并非 59 个独立项目。
- **3 个带 MIT 许可证的可直接安装 Skill**：Layout Logic、Practical Typography、PSD Layer Extractor（本合集含安全改动，保留原版权与许可）。
- 其他 Skill 按清单从各自公开上游下载；Video Shotcraft 仅链接，不下载未获授权的音视频素材。
- 本合集不包含私人备份、账号与配置、API key、聊天记录、设计文件、商用素材包、系统内置技能、应用安装器或模型。

## 安装

直接下载并解压仓库中的 `codex-design-skills-kit.zip`，进入解压后的目录。如果点击 GitHub 的 Download ZIP 下载整个仓库，请再解压其中的安装包。Python 3.8+（安装上游组还需要 Git）。

```bash
# 查看完整目录及来源（不改文件）
python3 install.py --list
# 预览三项打包技能安装（默认不改文件）
python3 install.py
# 明确安装三项；已存在则跳过，绝不覆盖
python3 install.py --apply
# 检查其他组的安装计划
python3 install.py --group photoshop visual print
# 明确从公开上游下载这些指定组，安装前自己核对仓库和许可证
python3 install.py --group photoshop visual print --apply
# 改用 Codex / Antigravity 共用的全局目录
python3 install.py --target shared --apply
```

install.py 仅复制技能文件，不运行其任何脚本、不安装付费依赖、不读取本地凭据、不调用模型或服务。上游分支可能变化，清单中完整提交 hash 的条目为固定引用，其他为分支。先查看 README 和 LICENSE，并按上游说明配置依赖、MCP 与权限。源代码在各作者仓库，不得把“公开可下载”等同于可再分发。

## 典型使用方式

- 海报：`$layout-logic` / `$poster-design`；先选阅读路径、信息层级和构图，再通过 Photoshop 编辑分层文档。
- PSD 拆层：`$psd-layer-extractor`；先用合成样例验证，不把重建的文字当成真实可编辑文本。打包版本默认禁用真实收费 API，需要明确知情授权。
- 印刷：`$print-layout` / `$alterlab-vcd-packaging`；出血、字体、色彩、条码及 PDF/X 以现行标准、实际印厂和实物资料为准。
- 3D：`$text-to-blender`、`$create-3d-model`、`$blender-studio`；优先确定尺寸，保持一个控制桥，先小样后渲染。
- 视频：`$remotion-best-practices`；仅使用自己有权的素材，具体工具、编码器、许可和渲染环境另行准备。
- Codex 用 `$skill-name`，Antigravity 文档支持通用 `~/.agents/skills` 及斜杠技能命令。旧项目若未发现新技能，重新加载或启动新一轮。

## MCP 参考（单独配置）

- [Photoshop MCP](https://github.com/alisaitteke/photoshop-mcp) — 本地 PS，文字、图层、导出。
- [Illustrator MCP for Codex](https://github.com/zipging/illustrator-mcp-for-codex) — 本地 AI 矢量工具。
- [MCP for Blender](https://github.com/ahujasid/mcp-for-blender) — 社区本地桥，关闭可选遥测及第三方服务。
- [Blender Lab](https://projects.blender.org/lab/blender_mcp) — 官方实验项目；与社区桥选一套启用，不公开监听端口。
- [Google Antigravity Skills](https://antigravity.google/docs/skills/) / [MCP](https://antigravity.google/docs/mcp/)：MCP 需按所用宿主单独注册。

## 来源索引

- **Layout Logic — layout and visual hierarchy** — [Mtx20050731/layout-logic](https://github.com/Mtx20050731/layout-logic)；1项；随包提供。
- **Practical Typography — editorial typography** — [danium/practicaltypography](https://github.com/danium/practicaltypography)；1项；随包提供。
- **PSD Layer Extractor — layered PSD assembly** — [JongLeePc/gpt-image2-layered-psd](https://github.com/JongLeePc/gpt-image2-layered-psd)；1项；随包提供。
- **Canvas Design — visual concepts** — [anthropics/skills](https://github.com/anthropics/skills)；1项；通过上游安装。
- **Photoshop UXP — scripted local editing** — [LissaGreense/photoshop-uxp](https://github.com/LissaGreense/photoshop-uxp)；1项；通过上游安装。
- **Font Maker — prototype font generation** — [ali-abassi/font-maker-skill](https://github.com/ali-abassi/font-maker-skill)；1项；通过上游安装。
- **Visual Communication Design — composition, VI, color, type** — [shangliny10-lab/visual-communication-design-skills](https://github.com/shangliny10-lab/visual-communication-design-skills)；4项；通过上游安装。
- **Packaging Design — production guidance** — [roohe/agentic-super-skills](https://github.com/roohe/agentic-super-skills)；1项；通过上游安装。
- **Print Layout — prepress checklist** — [SkillMedev/skills](https://github.com/SkillMedev/skills)；1项；通过上游安装。
- **Blender professional workflow (30 skills)** — [RobLe3/cc-blender-skill](https://github.com/RobLe3/cc-blender-skill)；30项；通过上游安装。
- **Blender Studio — product mockups** — [shadowtor/blender-studio](https://github.com/shadowtor/blender-studio)；1项；通过上游安装。
- **Create 3D Model — reference-based modeling** — [CheshireJCat/create-3d-model-skill](https://github.com/CheshireJCat/create-3d-model-skill)；1项；通过上游安装。
- **Remotion — official video skills** — [remotion-dev/skills](https://github.com/remotion-dev/skills)；14项；通过上游安装。
- **Video Shotcraft — storyboarding and motion design** — [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft)；1项；仅提供上游链接。

详细技能名、路径及引用版本见 catalog.json。每个项目保留其各自许可证和署名。
