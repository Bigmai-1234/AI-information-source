---
title: 概念具象化成可交互图
category: 可视化讲解
source: https://github.com/wheresryan22/anatomy
author: wheresryan22
archived: 2026-12-23T10:18:35+08:00
capture: summary
tags: [可视化, 交互图解, SVG, 物理实验]
image: cover.jpg
---

# 概念具象化成可交互图

> A Claude skill that explains an idea by building it as a real, working object.

**来源**：GitHub · [wheresryan22/anatomy](https://github.com/wheresryan22/anatomy) · ★ 32.7k · JavaScript · 更新于 2026-10-18 · 归档分类：可视化讲解（综述）

## 这是什么

一个把抽象概念「造出来」讲清楚的 Agent Skill：让 Claude 把技术或物理概念设计成一台真实可运转的装置，用带阴影的等距小零件拼装，并配标题、提示与实时读数。除 Claude Code 外也支持 Antigravity、OpenCode、Codex、MiniMax Code。

## 里面有什么

- **表现力**：每个图由几十个小零件组成，鼠标悬停可拆解、键盘可操控，自动逐关节放大自检；输出 SVG、WebGL 或 3D。
- **示例**：`raptor-engine`（可拆为 11 个总成的发动机，含管线不穿透审计）、`ripple-tank`（SVG + 两层 WebGL 的水波 / 焦散物理装置）、`turning-dial`（3D，约 90 个零件实时重投影）、`dial-indicator`（约 300 行最小示例）。
- **零依赖**：只用 Node 内置模块，无需 API Key，也无需 `npm install`。

## 怎么用

```bash
npx skills add wheresryan22/anatomy -g
```

- 安装时选择目标 agent（也可加 `-a claude-code` 等跳过提问）。
- 在 Claude Code 里输入：`/anatomy explain how a token bucket rate limiter works, interactive`；Codex 里用 `$anatomy`，其他 agent 同类调用。

## 链接

- GitHub：https://github.com/wheresryan22/anatomy
