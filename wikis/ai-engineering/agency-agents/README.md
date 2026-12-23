---
title: 专家级Agent角色库
category: AI 工程
source: https://github.com/msitarzewski/agency-agents
author: msitarzewski
archived: 2026-12-23T10:18:25+08:00
capture: summary
tags: [Agent 角色, 提示词库, 多 Agent, MIT]
image: cover.jpg
---

# 专家级Agent角色库

> A complete AI agency at your fingertips.

**来源**：GitHub · [msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents) · ★ 177.4k · 更新于 2026-12-22 · 归档分类：AI 工程（综述）

## 这是什么

The Agency：一套按部门组织的专家级 Agent 人设与工作流库，每个角色都是独立、可安装的 Markdown 文件，带有鲜明性格、专业流程和可衡量的交付物。

## 里面有什么

- **规模**：140+ 个角色，18 个部门（Engineering、Design、Paid Media、Sales、Marketing、Product、Project Management、Testing、Security、Support、Spatial Computing、Specialized、Finance、Game Development、Academic、GIS、Healthcare、Research）。
- **每个角色包含**：Identity & personality、Core mission & workflows、Technical deliverables（含代码示例）、Success metrics 与沟通风格。
- **多种用法**：桌面 App 一键安装（macOS / Linux / Windows）；脚本安装到 Claude Code、Cursor、Codex、Gemini CLI、OpenCode、Qwen 等；也可逐个文件当参考手动改写。

## 怎么用

- 最省事：下载 Agency Agents 桌面 App（https://agencyagents.app），或 macOS 执行 `brew install --cask msitarzewski/agency-agents/agency-agents`。
- 命令行：`./scripts/install.sh --tool claude-code`；只想装部分可加 `--division engineering,security`；或手动复制 `engineering/*.md` 到 `~/.claude/agents/`。
- 在 Claude Code 里直接说「Activate Frontend Developer mode」即可召唤对应角色。

## 链接

- GitHub：https://github.com/msitarzewski/agency-agents
- 桌面 App：https://agencyagents.app
