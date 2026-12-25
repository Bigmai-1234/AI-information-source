---
title: 火柴人视频导演技能
category: 可视化讲解
source: https://github.com/doorlessai/stickman-video-director
author: doorlessai
published: 2026-08-03
archived: 2026-12-25T08:58:00+08:00
capture: summary
tags: [短视频, 动画生成, AgentSkill, ffmpeg, 开源, TTS]
image: cover.jpg
---

# 火柴人视频导演技能

**是什么**：一个 MIT 开源、免费的 AI Agent Skill（`directing-stickman-videos`），适配 Claude Code、OpenAI Codex、Cursor、OpenCode、Antigravity 等能读写文件并执行命令的编程 Agent。给一段主题、笔记、文章或链接，它就能在本地产出一条配音、字幕、音效齐全的 2D 火柴人 / 白板手绘动画 MP4，面向无脸 YouTube、Shorts、TikTok。

**两套引擎**

| 引擎 | 风格 | 做法 |
| --- | --- | --- |
| Model Engine（A1–A10） | 经典黑白、现代波普、史前洞穴、温馨叙事、历史卡通、琥珀黑色电影、1930s 橡皮管、吉卜力水粉、体素沙盒、纸质定格 | 先用文本/生图模型出分镜和画面提示词，再逐镜头生成片段后剪辑 |
| Code Engine（B1–B10） | 极简线稿（Casually Explained 风格）、彩色手绘、复古 CRT 电视、生存惊悚、头像讲解、梗图故事、像素剧场、希腊神话、白板逐笔手绘、日常切片 | Agent 写 Python/Canvas 程序化动画代码，本地 `ffmpeg` 直接渲染 1080p 成片 |

Code Engine 的 **B3 复古 CRT、B7 像素剧场、B9 白板手绘** 三种风格纯代码逐帧绘制，**零图像/视频生成 API 调用**。

**内置能力**

- 20 种视觉风格，原生支持 16:9 长视频与 9:16 竖屏短视频
- 自带 890+ 条已授权音频（774 个音效/转场、31 首配乐、85 个过场短音）
- 自带 storytelling 心理学套路：3 秒钩子、视觉隐喻、反应镜头与喜剧停顿
- 20 秒有声预览关卡：先出脚本/分镜并渲染 20 秒试看，确认节奏与风格后再生成长片
- 发布套件：一次生成缩略图、标题、简介、置顶评论，支持跨风格混搭（如 B8 画面配 B7 像素缩略图）
- 数据：★ 13,687 / fork 2,246 / MIT / 主力 Python，创建于 2026-08-03、最近更新 2026-12-24，仓库约 1GB、3,529 个文件，内置 `llms.txt` 与中文 CHANGELOG

**怎么用**

```bash
npx skills add doorlessai/stickman-video-director --skill directing-stickman-videos
# 或对 Agent 说：Install https://github.com/doorlessai/stickman-video-director and read SKILL.md
```

之后按风格发一条提示词即可，例如：

```text
Use Code Engine (B) to turn the following topic or article into an engaging stickman video:
[粘贴文章/链接/选题]
Requirements: 16:9 landscape, 8 minutes, style B1 "Minimal Line Art," with voiceover, captions, and sound effects.
First check local image generation and rendering tools. Then give me a full script and a 20-second voiced preview; after I approve both, prepare assets, write code, and render the full video locally.
```

**成本与边界**：技能本身免费可商用、零遥测、本地运行（需 Python 3、Node.js、ffmpeg）；成本来自所选 Agent 订阅与第三方生图/配音 API（Gemini、ElevenLabs 等）或 Model Engine 的视频平台额度；无需高配 GPU，也能免编程使用。作者同期还开源了 3D/WebGL 模板引擎 `doorlessai/explainer-video`（100 个确定性模板，同样零 API 成本）。

**链接**：仓库 https://github.com/doorlessai/stickman-video-director ｜ 展示页 https://doorlessai.github.io/stickman-video-director/ ｜ 技能入口 https://github.com/doorlessai/stickman-video-director/blob/main/skills/directing-stickman-videos/SKILL.md
