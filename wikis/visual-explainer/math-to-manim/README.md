---
title: 数学论文转动画短片
category: 可视化讲解
source: https://github.com/HarleyCoops/Math-To-Manim
author: HarleyCoops
archived: 2026-12-23T10:19:25+08:00
capture: summary
tags: [Manim, 数学动画, 科普视频, 多 Agent]
image: cover.jpg
---

# 数学论文转动画短片

> Create Epic Math and Physics Animations & Study Notes From Text and Images.

**来源**：GitHub · [HarleyCoops/Math-To-Manim](https://github.com/HarleyCoops/Math-To-Manim) · ★ 3.4k · 更新于 2026-12 · 归档分类：可视化讲解（综述）

## 这是什么

开源数学 / 物理动画制作工具，早期从「一句话生成 Manim 动画讲解」出圈；当前主推 Mythos 管线：读论文 → 规划分镜 → 多 act 并行写 Manim 代码 → 本机渲染合成短片，把制作周期从数天压到小时级。

## 里面有什么

- **制作流程**：6 个 planning 阶段把论文转为 scene spec；每个 act 一个 coder agent 负责写 Manim、渲染草稿、看帧自检并修正，最后本机渲染、拼接成最长约 4 分钟的 3D 成片。
- **Showcase**：仓库附 12 部成片（Rosenfeld–Vizing 反证、The abc Tower、Riemann、Hopf Fibration 等）与 `docs/showcase/` 拆解。
- **环境依赖**：Git、Python 3.11+、Node.js 18+、FFmpeg、LaTeX（dvisvgm）；使用 Claude 订阅登录，无需 API Key。

## 怎么用

```bash
git clone --depth 1 https://github.com/HarleyCoops/Math-To-Manim.git
cd Math-To-Manim
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
python -m pip install -e ".[studio]"
npm install -g @anthropic-ai/claude-code
claude auth login
math-to-manim-mythos doctor --ping
```

- 按 README 准备 `brief.txt`（源文本摘要 / 引言）后运行管线；产物在 `runs/mythos/<run-id>/`：MP4、`01_intent.json`–`06_scene_spec.json`、各 act 代码、合并后的 `mythos_scene.py`。

## 链接

- GitHub：https://github.com/HarleyCoops/Math-To-Manim
