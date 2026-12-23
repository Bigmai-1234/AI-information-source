---
title: iOS提审红线预检
category: 给 AI 用
source: https://stringers.io/preflight/
author: Stringers 什么值得做
archived: 2026-12-23T10:14:00+08:00
capture: summary
tags: [App Store, 审核, 过审预检, 开源 Skill]
image: cover.jpg
---

# iOS提审红线预检

> 本地 0.66 秒扫 26 条 iOS 拒审红线 · 免费开源零上传。

**来源**：网站 · [stringers.io/preflight/](https://stringers.io/preflight/) · 归档分类：给 AI 用（综述）

## 这是什么

`komako-workshop/stringers` 里的开源预检 Skill：提审前在本地扫描 SwiftUI / Expo / React Native / Flutter 项目，对照 26 条高频拒审红线给出问题与最小改动方案。

## 里面有什么

- 26 条红线：11 必拒、12 高危、3 提醒；覆盖隐私清单、外部 AI 声明、Sign in with Apple、账号注销、恢复购买等。
- 纯本地只读，源码不上传；官方实测 877 个文件用时 0.66 秒，确定性扫描不靠 AI 猜。
- 支持提审前自查、被拒后排查并起草申诉信；也可用单文件离线脚本运行。

## 怎么用

- 装好 Skill 后说：「用 Stringers 帮我做一下 App Store 提审预检」。
- 被拒时把拒审邮件贴给 AI：「这是苹果拒审邮件，用 Stringers 排查代码并起草申诉信」。
- 单文件脚本：`stringer-preflight .`；安装见页面 curl 命令。
- 上架前最后 5 件人工事：沙盒购买与恢复购买、演示账号、原创价值、截图与当前构建一致、隐私与支持链接无痕可打开。

## 链接

- 过审预检：https://stringers.io/preflight/
- 开源仓库：https://github.com/komako-workshop/stringers
