---
title: 孩子先学什么知识图谱
category: 教育学习
source: https://github.com/withmarbleapp/os-taxonomy
author: withmarbleapp（Marble）
archived: 2026-12-23T10:19:05+08:00
capture: summary
tags: [知识图谱, 小学教育, 先修关系, 开源课程]
image: cover.jpg
---

# 孩子先学什么知识图谱

> Marble Skill Taxonomy：小学阶段「孩子学什么」的开放、结构化分类。

**来源**：GitHub · [withmarbleapp/os-taxonomy](https://github.com/withmarbleapp/os-taxonomy) · ★ 7.9k · 更新于 2026-11-30 · 归档分类：教育学习（综述）

## 这是什么

Marble 开源的小学知识分类体系（v1）：把小学阶段的学习内容拆成细粒度微主题，并连成先修依赖图，标注与国家课程标准的对应关系。

## 里面有什么

- **规模**：1,861 个 topics、4,003 条 prerequisite edges、9 个 subjects。
- **数据与规范**：`data/` 存知识点与先修关系，`schema/` 为准；页面可见 3D 旋转图谱。
- **附加内容**：仓库还包含 Marble player 本地应用（Electron + 语音课程 UI + 教学 runtime）及语音课程编写 Skill，附带立方体体积、白天月亮、彩虹等示例课。

## 怎么用

- 直接读取 `data/` + `schema/`，接入自己的学习路径、课程规划或辅导产品，做先修关系查询。
- 本地体验示例：`npm run player:install`（Node 24+）→ `npm run player:dev`（浏览器 `localhost:3235`）或 `npm run player:start`（桌面应用）。

## 链接

- GitHub：https://github.com/withmarbleapp/os-taxonomy
