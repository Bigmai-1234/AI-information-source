---
title: 顶会论文配图脚本库
category: 科研工具
source: https://github.com/ChenLiu-1996/figures4papers
author: ChenLiu-1996（陈刘）
archived: 2026-12-23T10:19:45+08:00
capture: summary
tags: [论文配图, Python, 科研绘图, Agent Skill]
image: cover.jpg
---

# 顶会论文配图脚本库

> My Python scripts to make high-quality figures for publications in top AI conferences and journals.

**来源**：GitHub · [ChenLiu-1996/figures4papers](https://github.com/ChenLiu-1996/figures4papers) · ★ 13.3k · Python · 更新于 2026-11-22 · 归档分类：科研工具（综述）

## 这是什么

耶鲁大学计算机博士生 Chen Liu（陈刘）维护的论文配图脚本库，收录他发表在图灵奖级顶会与期刊（Nature Machine Intelligence、ICML、NeurIPS、ECCV 等）的论文配图 Python 源码与演示图。

## 里面有什么

- **图类型**：定量对比柱状图、构成拆解柱状图、3D 球体、雷达图、折线图、概念图、趋势图，以及部分用 Python 辅助的混合图。
- **可直接调用的 Skill**：`scientific-figure-making/` 内含 `SKILL.md` 与 `references/`（`api.md`、`common-patterns.md`、`demos.md`、`design-theory.md`、`tutorials.md`），把配色、helpers、导出规范沉淀成套。
- **示例与项目**：`assets/` 放演示图，`figure_*/` 放各论文的具体脚本与输出。

## 怎么用

- 用 Cursor、Claude Code 等打开仓库，在提示词里要求遵循 `scientific-figure-making/SKILL.md` 与 `references/design-theory.md` 生成新的绘图脚本，无需安装插件或软链。
- 也可以直接翻 `figure_*` 复用现成代码，顺手把参考图交给 AI 照着改。

## 链接

- GitHub：https://github.com/ChenLiu-1996/figures4papers
