---
title: AI编码四条铁律
category: AI 工程
source: https://github.com/multica-ai/andrej-karpathy-skills
author: multica-ai（原 forrestchang）
archived: 2026-12-23T10:19:15+08:00
capture: summary
tags: [CLAUDE.md, Claude Code, AI 编程, 提示词]
image: cover.jpg
---

# AI编码四条铁律

> A single CLAUDE.md file to improve Claude Code behavior, derived from Andrej Karpathy's observations on LLM coding pitfalls.

**来源**：GitHub · [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) · ★ 242.7k · 更新于 2026-12 · 归档分类：AI 工程（综述）

## 这是什么

一个约 65 行的 `CLAUDE.md`（原 `forrestchang/andrej-karpathy-skills`），把 Karpathy 总结的 LLM 编程系统性失误写成四条行为准则，放进项目即可约束 Claude Code / Codex 等编码 Agent。

## 四条准则

1. **Think Before Coding**：先想再写。明确陈述假设，不确定就问，有歧义列出多种解释，发现更简方案主动提出，不默默选一种跑下去。
2. **Simplicity First**：只写解决问题的最少代码。不做未要求的功能 / 抽象 / 配置 / 过度错误处理；200 行能写成 50 行就重写。
3. **Surgical Changes**：只改必须改的。匹配现有风格，不顺手优化相邻代码或重构没坏的东西，只清理自己的改动造成的孤儿代码，每行改动都能追溯到需求。
4. **Goal-Driven Execution**：先定义可验证的成功标准再编码。把「修 Bug」改写成「写复现测试 → 让测试通过 → 确认无回归」，循环直到验证通过。

## 怎么用

- 项目级：`curl -o CLAUDE.md https://raw.githubusercontent.com/multica-ai/andrej-karpathy-skills/main/CLAUDE.md`
- 全局：复制到 `~/.claude/CLAUDE.md`；仓库也提供 Claude Code 插件与 Cursor 规则（`.cursor/rules/karpathy-guidelines.mdc`）。
- 社区流传「65% → 94% 准确率」属于经验说法，无权威基准背书。

## 链接

- GitHub：https://github.com/multica-ai/andrej-karpathy-skills
- Karpathy 原帖：https://x.com/karpathy/status/2015883857489522876
