---
title: MiniMaxH3视频工作流
category: AI 工程
source: https://github.com/pixelaigc/ComfyUI-MiniMax-H3-pi-H3-Workflow
author: pixelaigc
published: 2026-11-23
archived: 2026-12-25T10:11:00+08:00
capture: summary
tags: [ComfyUI, MiniMax H3, 视频生成, 音视频同步, pi-H3, 工作流, 本地部署]
image: cover.jpg
---

# MiniMaxH3视频工作流

**是什么**：一套面向 **MiniMax H3** 的 ComfyUI **FL2VA（首/尾帧 → 视频 + 同步音频）** 工作流集合。给提示词 + 首帧、尾帧（也可只用首帧），本地生成带同步对白的视频，并用 **pi-H3 Adapter** 把采样蒸馏到 **2 步 / 4 步**；配合 Sol 稀疏注意力与 DWD 直出像素解码，RTX 3060 12GB 可跑。

**两代工作流（二选一导入）**

| 工作流文件 | pi-H3 | 实测环境 | 默认参数 | 适合 |
| --- | --- | --- | --- | --- |
| `pi-H3-DWD-3060-2.json` | 1.0（2/4 步） | RTX 3060 12GB | 2 步 · 16:9 · 0.97MP · 10s | 低显存入门、快速出片、长时长 |
| `pi-H3-1_5-DWD-4070-12.json` | 1.5（2/4 步） | RTX 4070 系列 | 4 步 · 16:9 · 0.49MP · 10s | 图生视频更稳、漂移闪烁更少 |

注意：两代共用 MiniMax H3 基础模型，但 **Adapter 不通用**（1.0 用 `pi_h3_*step_dwd_adapter_*`，1.5 用 `pi_h3_1_5_*step_dwd_adapter_*`）。

**亮点**
- 首帧、尾帧、首尾帧联合约束；视频与音频同步生成
- 2/4 步 Adapter 切换；Sol Block Sparse Attention 加速（可绕开改用 Dense）
- DWD Decode：最后一步直接预测像素、跳过视频 VAE，长视频解码压力小
- 内置画幅 / 分辨率 / 时长 / 提示词控制；1.5 版新增 `noise_seed` 便于复现
- 实测（3060 12GB · 1.0 工作流）：768P·8s·4 步约 404 秒，2 步约 262 秒；480P 2 步可直接生成约 30 秒

**pi-H3 1.5 的变化**：2026 年 12 月发布，重点不是更快而是「守住输入图」——重新调校 pi-Flow v2 更贴源图、DWD Adapter 自蒸馏减轻闪烁；代价是对提示词更敏感，需用 MiniMax H3 官方详细格式（工作流内置 10 秒民国酒吧双人对白分镜示例：全局设定 + 场景人物 + 2 秒切分镜头 + 台词 + 环境音 + 禁 BGM/字幕/水印）。调度参数统一 `max_raw_t=1.0`、`final_step_size_scale=0.5`（1.0 为 0.93/0.96、0.6）。注意 1.5 内置 Sol-Attn 会明显降质，追求画质改用 Spark-Attn 版（SM86/SM89/SM120，仓库暂未提供）或 Dense Attention；Windows 下 1.0 推荐 Sol-Attn + DWD、勿启 Spark-Attn。

**没有 Ref2VA**：pi-H3 只有 FL2VA 主干，不能直接丢角色参考图复刻人物。作者绕行思路：用现成角色图（如两张表情包 GIF）分别作首帧与尾帧，让 1.5 补出中间连贯动作来模拟参考生视频；输入图比例需与输出画幅一致，转场模糊用剪映修补而非重生成；迭代时固定 `noise_seed` 只改提示词或步数。

**部署要点**
1. 下载 `.json` 拖入较新版 ComfyUI（两代勿同画布混用）
2. 安装必需节点 **ComfyUI-piFlow**（1.5 需更新到支持 1.5 的版本）；缺失节点用 ComfyUI Manager 补齐
3. 模型：共用 `minimax_h3_fl2va_pruned_int8_convrot`（diffusion_models）、`qwen3vl_32b_minimax_h3_nvfp4_awq`（text_encoders）、`minimax_h3_video_vae_int8_convrot` + `minimax_h3_audio_vae_fp32`（vae，Video VAE 仅编码首尾帧）；Adapter 按 1.0/1.5 与 2/4 步选 int8 或 fp16 版放 `models/loras/`
4. 选首帧/尾帧（仓库不带示例图，默认引用 `example.png` 需替换）→ 设 `steps`、`aspect_ratio`、`megapixels`、`seconds`、`prompt`（1.5 加 `noise_seed`）→ 运行 → 保存视频节点设文件名前缀

**提示词建议**：写明时长/画幅/帧率/清晰度、人物场景动作镜头运动、分镜时间段与对白、环境声/音色/BGM、首尾帧需保持一致的主体特征；规格描述不替代节点参数。

**仓库数据**：★ 261 / fork 33，无代码语言（纯 JSON 工作流 + README），创建 2026-11-23、更新 2026-12-10，约 1.6MB；未声明开源许可证，模型文件不在仓库内，遵守 ComfyUI / MiniMax H3 Community License / pi-H3 各自条款，商用前自行确认。同作者另有 `ComfyUI-MiniMax-H3-Workflow`、`ComfyUI-MiniMax-H3-Studio`。

**链接**：https://github.com/pixelaigc/ComfyUI-MiniMax-H3-pi-H3-Workflow ｜ 作者主页 https://pixelaigc.cc ｜ X https://x.com/PixelAigc
