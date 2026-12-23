---
title: 六份大厂UI间距规范
category: 设计规范
source: https://x.com/awe0_io/status/2135199064694378872
author: 阿零 @awe0_io
published: 2026-12-22T10:21:41+08:00
archived: 2026-12-23T09:40:46+08:00
capture: copy
tags: [间距规范, 设计系统, AI 前端]
image: cover.jpg
---

# 六份大厂UI间距规范

> AI 写的组件为啥总有股廉价感？间距全靠蒙。

**来源**：X · [@awe0_io（阿零）](https://x.com/awe0_io/status/2135199064694378872) · 2026-12-22
**归档**：2026-12-23 · 分类：设计规范

![六份大厂 UI 间距规范示意：padding 24 / gap 16·8 / radius 24 / 8pt grid](cover.jpg)

## 原文

AI 写的组件为啥总有股廉价感？间距全靠蒙。

6 份大厂间距规范，丢给它 👇

1. 苹果 https://developer.apple.com/design/human-interface-guidelines/layout
2. 谷歌 https://m3.material.io/foundations/layout/grids-spacing/spacing
3. 微软 https://fluent2.microsoft.design/layout
4. IBM https://carbondesignsystem.com/building-blocks/foundations/spacing/overview
5. Atlassian https://atlassian.design/foundations/spacing
6. 蚂蚁 https://ant.design/docs/spec/layout-cn

先收藏

## 六份规范速查

| # | 规范 | 核心规则 | 入口 |
| --- | --- | --- | --- |
| 1 | 苹果 HIG · Layout | 安全区域、布局边距与多尺寸适配 | [apple](https://developer.apple.com/design/human-interface-guidelines/layout) |
| 2 | 谷歌 Material 3 · Grids & spacing | 栅格与间距的规则与度量 | [m3](https://m3.material.io/foundations/layout/grids-spacing/spacing) |
| 3 | 微软 Fluent 2 · Layout | 4px 基准单位；间距阶梯 0–56px（含 2 / 6 / 10 修正值） | [fluent2](https://fluent2.microsoft.design/layout) |
| 4 | IBM Carbon · Spacing | 2 / 4 / 8 的倍数；`$spacing-01`…`$spacing-13` 共 13 档（2–160px） | [carbon](https://carbondesignsystem.com/building-blocks/foundations/spacing/overview) |
| 5 | Atlassian · Spacing | 8px 基准单位；`space.100`=8px、`space.200`=16px，最高 80px | [atlassian](https://atlassian.design/foundations/spacing) |
| 6 | 蚂蚁 Ant Design · 布局 | 8 倍数网格基数、24 栅格、1440 画板 | [ant](https://ant.design/docs/spec/layout-cn) |

## 怎么用

- 写提示词时直接点名规范，例如「按 Atlassian 8px 间距体系，卡片 padding 24、元素 gap 8/16」。
- 把对应规范的链接或上表规则丢给 AI，让间距从「凭感觉」变成「查表」。
- 六套体系都落在 4 / 8px 网格上：先定一个基准单位，再选一套阶梯。
