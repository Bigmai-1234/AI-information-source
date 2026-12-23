---
title: 论文精读笔记生成器
category: 科研工具
source: https://github.com/917Dhj/DeepPaperNote
author: 917Dhj
archived: 2026-12-23T10:18:05+08:00
capture: summary
tags: [论文精读, Obsidian, Agent Skill, 科研写作]
image: cover.jpg
---

# 论文精读笔记生成器

> Turn one complex paper into an Obsidian note you will actually want to keep.

**来源**：GitHub · [917Dhj/DeepPaperNote](https://github.com/917Dhj/DeepPaperNote) · ★ 1.6k · Python · 更新于 2026-12-19 · 归档分类：科研工具（综述）

## 这是什么

可在 Claude Code、Codex、Antigravity 等支持 Skills 的 Agent 中运行的论文精读 Skill：给标题、DOI、arXiv ID 或 PDF，它会读全文、生成图文并茂的深读笔记，存入 Obsidian vault 并链接到已读论文。

## 里面有什么

- **分类型精读**：10 种论文类型各有一套读法与笔记结构，依据 50+ 评审指南 / 报告规范（如 NeurIPS 评审标准、CONSORT），在 34 篇真实论文上测试。
- **可溯源**：结论回指原文，数字直接来自正文与表格；图表从 PDF 裁剪后放到对应段落，关键公式在 Obsidian 渲染；原文未报告的内容会明说而不编造。
- **质量门**：保存前经过独立审查与严格质检；笔记自动归入既有领域文件夹、与库内相关论文互链，并结合你记录的研究方向写 Takeaways。
- **版本**：v3.0.0，MIT 许可。

## 怎么用

- Claude Code：`claude plugin marketplace add 917Dhj/DeepPaperNote` → `claude plugin install deeppapernote@deeppapernote`
- 通用 skills CLI：`npx skills add 917Dhj/DeepPaperNote`；Antigravity：`agy plugin install https://github.com/917Dhj/DeepPaperNote`
- 之后只需说：「Generate a deep-reading note for this paper」并附上标题 / DOI / arXiv ID / PDF。

## 链接

- GitHub：https://github.com/917Dhj/DeepPaperNote
- 主页：https://917dhj.github.io/DeepPaperNote/
