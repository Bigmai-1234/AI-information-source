---
title: 科研Agent技能大全
category: 科研工具
source: https://github.com/K-Dense-AI/scientific-agent-skills
author: K-Dense-AI
archived: 2026-12-23T10:18:45+08:00
capture: summary
tags: [科研 Agent, Agent Skills, 科学数据库, MIT]
image: cover.jpg
---

# 科研Agent技能大全

> Turn any AI agent into an AI Scientist.

**来源**：GitHub · [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) · ★ 61.4k · Python · 更新于 2026-12-21 · 归档分类：科研工具（综述）

## 这是什么

K-Dense 维护的科研 Agent Skills 库（前身 Claude Scientific Skills），基于开放 Agent Skills 标准，不绑定单一模型宿主，让通用编码 Agent 具备科研工作流能力。

## 里面有什么

- **规模**：177 个可直接调用的 Skill，覆盖 100+ 科学数据库；每个 Skill 经过安全扫描与自动测试。
- **领域**：生物信息、化学、医学、数据分析、文献检索、科学写作与图表等。
- **兼容**：Claude Code、Claude Cowork、Codex、Gemini CLI、Google Antigravity、Cursor 等；论文 arXiv:2609.00065，MIT 许可，v2.72.0。
- **桌面版**：K-Dense BYOK，自带 API Key、40+ 模型与本地研究工作区。

## 怎么用

- 一行安装：`npx skills add K-Dense-AI/scientific-agent-skills`
- 用 GitHub CLI：`gh skill install K-Dense-AI/scientific-agent-skills [skill名] --agent claude-code|cursor|codex|gemini`
- 安装后在 Agent 里按任务调用对应 Skill 即可（如生信分析、数据库检索、论文写作）。

## 链接

- GitHub：https://github.com/K-Dense-AI/scientific-agent-skills
- 论文：https://arxiv.org/abs/2609.00065
