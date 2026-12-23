# 信息源档案 · AI Information Source

把值得收藏的链接和信息，整理成极简、可检索的 wiki：**一图、一文、一个来源**。

- 在线访问：<https://bigmai-1234.github.io/AI-information-source/>
- 仓库：<https://github.com/Bigmai-1234/AI-information-source>

## 它是什么

| 组成 | 位置 | 说明 |
| --- | --- | --- |
| Wiki 正文 | `wikis/<类别>/<条目>/README.md` | 原文摘录 + 要点整理，配一张重要附图 `cover.*` |
| 类目归档 | `wikis/<类别>/` | 同类内容自动进入同一子文件夹，新类别自动新建 |
| 记录表 | `data/wikis.json` · `data/wikis.csv` | 标题、归档时间、类别、简介、来源、标签、路径 |
| 查询页 | `index.html` | 左栏标题列表（深色）+ 右栏详情阅读（浅色）；关键词搜索、类别筛选、移动端列表/详情切换（数据内嵌，离线可用） |
| 工具 | `tools/` | 新增条目、重建索引 |

## 收录规则

- **标题**：10 字左右的内容概述，如「六份大厂UI间距规范」。
- **收录方式**（按来源类型二选一）：
  - **原文复制**（`capture: "copy"`）：来源是播客、推文、自媒体文章时，复制原文信息与关键内容。
  - **综述 + 链接**（`capture: "summary"`）：来源是网站、GitHub 仓库地址时，不搬原文，只写综述（是什么 / 里面有什么 / 怎么用）并记录原链接。
- **正文**：极简，速查表 / 步骤 / 结论，只保留最有用的信息。
- **附图**：每条 wiki 最多一张，放条目目录下，命名 `cover.jpg|png|webp|gif`。
- **来源**：保留原始链接、作者与发布时间。
- **一次更新，一次同步**：每次收录（可含多条）完成后单独 commit 并 push。

## 新增一条 wiki

1. 整理信息源：找到原始出处，复制原文，提炼一张速查表，下载一张关键附图。
2. 写一份 `spec.json`（字段见下）与正文 markdown。
3. 运行：

```bash
python tools/add_wiki.py --spec path/to/spec.json --push
```

脚本会：建目录 → 复制附图 → 写 `README.md` → 更新记录表与类目 → 重建 `index.html` 与 CSV → commit & push。

也可以手工按下列结构放文件，再运行 `python tools/build_index.py`：

```
wikis/<category_slug>/<slug>/
├── README.md
└── cover.jpg
```

### spec.json 示例

```json
{
  "title": "六份大厂UI间距规范",
  "category": "设计规范",
  "category_slug": "design-spec",
  "slug": "six-spacing-guidelines",
  "capture": "copy",
  "summary": "AI 写的组件常显得廉价，根源之一是间距全靠猜。这条帖子整理了六套大厂设计系统的间距规范，是给 AI 生成 UI 时的现成约束清单。",
  "source": {
    "platform": "X",
    "url": "https://x.com/awe0_io/status/2135199064694378872",
    "author": "阿零 @awe0_io",
    "published_at": "2026-12-22T10:21:41+08:00"
  },
  "tags": ["间距规范", "设计系统", "AI 前端"],
  "image": {
    "path": "assets/tmp/cover.jpg",
    "alt": "附图说明"
  },
  "content_file": "assets/tmp/wiki.md"
}
```

### 记录表字段

| 字段 | 含义 |
| --- | --- |
| `id` / `slug` | 条目唯一标识，也是文件夹名 |
| `title` | 10 字左右的内容概述 |
| `category` / `category_slug` | 类别显示名 / 归档文件夹名 |
| `capture` | 收录方式：`copy` 原文复制（播客/推文/自媒体） · `summary` 综述+链接（网站/GitHub 仓库） |
| `summary` | 简介（卡片与搜索结果中展示） |
| `source` | `platform` 平台 · `author` 作者 · `url` 原始链接 · `published_at` 发布时间 |
| `tags` | 标签数组 |
| `image` / `image_alt` | 唯一附图路径 / 图注 |
| `wiki` | 正文路径 `wikis/<类>/<条目>/README.md` |
| `archived_at` | 归档时间（ISO 8601） |

## 目录结构

```
.
├── index.html              # 查询页（由 tools/template.html 生成）
├── data/
│   ├── wikis.json          # 记录表（数据源）
│   ├── wikis.csv           # 同内容 CSV，便于表格查看
│   └── categories.json     # 类别 → 文件夹映射
├── wikis/
│   ├── design-spec/
│   │   └── six-spacing-guidelines/
│   │       ├── README.md
│   │       └── cover.jpg
│   └── for-ai/              # 给 AI 用（Stringers 九个页面，综述 + 链接）
│       └── <slug>/{README.md, cover.jpg}
└── tools/
    ├── add_wiki.py         # 新增 / 更新一条 wiki 并重建
    ├── build_index.py      # 由记录表重建 index.html、CSV、类目
    └── template.html       # 查询页模板
```

## 本地预览

直接双击 `index.html` 即可（数据已内嵌，无需服务器）；或 `python -m http.server 8000` 后访问 `http://localhost:8000`。
