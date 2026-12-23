---
title: PubMed检索技能
category: 科研工具
source: https://github.com/YusukeKimata-Moo/pubmed-search-skill
author: YusukeKimata-Moo
archived: 2026-12-23T14:37:00+08:00
capture: summary
tags: [PubMed, Agent Skill, 文献检索, NCBI]
image: cover.jpg
---

# PubMed检索技能

> Agent skill for PubMed searches and literature retrieval

**来源**：GitHub · [YusukeKimata-Moo/pubmed-search-skill](https://github.com/YusukeKimata-Moo/pubmed-search-skill) · ★ 0 · Python · MIT · 更新于 2026-09-29 · 归档分类：科研工具（综述）

## 这是什么

一个给 AI 编码助手（Antigravity、Claude Code 等）用的 Agent Skill：通过官方 NCBI E-utilities API 检索 PubMed 生物医学 / 分子生物学文献，能提出优化检索策略、执行查询、取回论文元数据与摘要，可用于文献综述、写稿与参考文献管理。

## 里面有什么

- **智能检索策略**：Agent 给出 Narrow / Moderate / Broad 三档检索式并解释，由你选。
- **命中数预览**：先用 `count` 看结果规模，确认范围再执行完整检索。
- **丰富元数据**：标题、作者、期刊、DOI、摘要、MeSH 主题词、关键词。
- **多种输出**：JSON / Markdown / CSV，可筛选排序（relevance / pub_date / first_author）。
- **零依赖**：只用 Python 标准库，Python 3.7+；公开接口无需 API Key（高频 >3 次/秒可配 `NCBI_API_KEY`）。
- **克制的 8 步流程**：描述主题 → 提出 1–3 条检索式待批准 → 只展示命中数 → 你审核 → 执行 → 展示结果 → 询问是否存 CSV / Markdown → 询问是否删临时文件。
- **仓库结构**：`SKILL.md`（流程与 CLI 规范）、`references/search-design.md`（同义词扩展、范围控制、字段标签）、`scripts/pubmed_search.py`（count / search / fetch）。

## 怎么用

- 安装到 Agent 技能目录：

```bash
git clone https://github.com/YusukeKimata-Moo/pubmed-search-skill.git ~/.agents/skills/pubmed-search
```

- 直接对 Agent 说：「Search PubMed for recent papers about CRISPR-Cas9 genome editing」「Find review articles on autophagy in cancer」「Get the abstract and details for PMID 32553272」。
- 也可直接调脚本（复杂检索式建议写进文件）：

```bash
python scripts/pubmed_search.py count --query-file /tmp/q.txt
python scripts/pubmed_search.py --format markdown search --query-file /tmp/q.txt --max 20
python scripts/pubmed_search.py --format csv --output results.csv search --query-file /tmp/q.txt --max 50
python scripts/pubmed_search.py --format markdown fetch 32553272
```

- 接口端点：`esearch`（检索与命中数）、`esummary`（摘要信息）、`efetch`（完整详情与摘要），均来自 `eutils.ncbi.nlm.nih.gov/entrez/eutils/`。

## 链接

- GitHub：https://github.com/YusukeKimata-Moo/pubmed-search-skill
- NCBI E-utilities 文档：https://www.ncbi.nlm.nih.gov/books/NBK25497/
- PubMed：https://pubmed.ncbi.nlm.nih.gov/
