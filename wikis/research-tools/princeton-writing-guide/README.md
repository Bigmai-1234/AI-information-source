---
title: 普林斯顿论文写作指南
category: 科研工具
source: https://github.com/zlab-princeton-internal/writing-guide
author: zlab-princeton-internal（Zhuang Liu Lab @ Princeton）
archived: 2026-12-23T10:53:20+08:00
capture: summary
tags: [论文写作, LaTeX, 投稿, 学术写作]
image: cover.jpg
---

# 普林斯顿论文写作指南

> Paper writing guide for Zhuang Liu Lab @ Princeton University.

**来源**：GitHub · [zlab-princeton-internal/writing-guide](https://github.com/zlab-princeton-internal/writing-guide) · ★ 3.3k · 中文 / 英文双语 · 更新于 2026-12-19 · 归档分类：科研工具（综述）

## 这是什么

普林斯顿大学 Zhuang Liu（刘壮）实验室开源的论文写作指南，由 Zhuang Liu 本人撰写，提供中文（`README_CN.md`）和英文（`README.md`）两个版本，CC-BY-4.0 许可。原本是写给组内成员看的，核心是「为读者写作」——好的写作能让论文的贡献更好地传达给学术社区。另配一份 Figure & Table Guide。

## 里面有什么

- **总体原则 G.1–G.5**：始终为读者写作，不是为自己写；非常清楚地说明最重要的贡献；讲一个有矛盾的故事；大部分实验要支撑核心贡献；不要 overclaim。
- **结构 S.1–S.12**：每段围绕一个要点；段落 5–8 行（单栏）/ 约 14 行（双栏）；Abstract 控制在 18 行内；introduction 不放方法层细节；多写 failure cases 与 limitations；related work 建议放在 conclusion 前且 2–3 段；Conclusion 必须超越 abstract；不要 subsubsection。
- **语言 L.1–L.10**：删掉能删的词；不用 novel、critical、great 自夸；零语法 / 拼写错误（含 caption）；避免 delve、underscore 等 AI 味词；不要无引用地写 "commonly assumed"；全文时态一致；缩写首次出现写全称；分清 i.e. 与 e.g.。
- **格式 F.1–F.7**：写法全文一致；少用破折号与粗体；只在句首 / 标题 / 专有名词大写；统一数字精度与数学环境；推荐紧凑的 \paragraph 定义。
- **排版 LA.1–LA.4**：消灭 widow line / widow paragraph；写作阶段不要为页数压缩内容；图表紧跟对应文字；定稿后检查自动排版留下的间距与大块空白。
- **引用 C.1–C.10**：引用要精准且逐条核实（别用 LLM 编的 bib）；参考规模 60 篇以上；`\citet` / `\citep` 正确使用；会议名只用 4 字母缩写；多篇引用按时间排序；引用链接用柔和颜色。
- **Appendix AP.1–AP.8**：与正文同标准；避免一页只有一个小图；正文提到的附录内容必须存在；长附录加目录；开头用 `\section*{\Large Appendix}`。
- **项目设置 P.1–P.5**：Overleaf 同步 Dropbox；单一 `main.tex`；方法名用 `\newcommand` + `\xspace`；及时删除旧文件；装 Grammarly 扩展。
- **LLM 使用 LLM.1–LLM.4**：不要让 LLM 或 coding agent 直接改文字；先看会议对 LLM 的规定；用 coding agent 同时读 `.tex` 与 PDF 逐条对照检查；多模型、多轮 session 复查。
- **投稿 SUB.1–SUB.4**：会议正文正好占满页数；OpenReview / arXiv 摘要与 PDF 最终版一致；删除所有批注与 LaTeX 注释后再公开源码；接收后在 arXiv comments 注明会议。
- **代码发布 CR.1–CR.4 与传播 D.1–D.6**：README 写运行命令、论文链接与 bib；用 X thread、LinkedIn、blog / project website、5 分钟讲解视频、talks 扩散工作，不炒作。
- **实用 LaTeX 命令**：microtype、`\xspace`、hyperref 配色、URL 换行、`\paragraph` 间距、批注开关，可直接复制。

## 怎么用

- 写作前先通读一遍，争取一次做对；初稿写完再逐条对照会多花好几天。
- 中文直接看 `README_CN.md`，英文看 `README.md`；规则都带编号（G / S / L / F / LA / C / AP / P / LLM / SUB / CR / D），方便引用和逐条打勾。
- 投稿前把指南发给 Claude Code / Codex，让它按编号逐条检查 `.tex` 与 PDF（指南自己的 LLM.3 也推荐这么用）。
- 图表单独看配套的 Figure & Table Guide。

## 链接

- GitHub：https://github.com/zlab-princeton-internal/writing-guide
- 图表指南：https://github.com/zlab-princeton-internal/figure-guide
- 作者主页：https://liuzhuang13.github.io/
