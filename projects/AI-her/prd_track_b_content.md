# PRD: Track B - Kids AI Tube (MVP)

**版本：** v0.1 (Automated Pipeline)
**核心理念：** "Code Once, Generate Forever" (脚本跑起来，视频自出来)
**目标用户：** 需要 20 分钟安静时间的父母 + 喜爱重复内容的 3-8 岁儿童

---

## 1. 用户故事 (User Story)

*   **场景：** 这是一个周二晚上。你（创始人）正在睡觉。
*   **后台：** 你的 Mac Mini 上的 `launchd` 唤醒了 `generator.py`。
*   **流程：** 脚本从 `topics.json` 读取 "T-Rex Facts"。它让 GPT-4 写脚本，让 Midjourney 画 5 张图，让 ElevenLabs 配音，用 MoviePy 合成。
*   **结果：** 早上醒来，文件夹里多了一个 `T-Rex_Final_v1.mp4`。
*   **用户（儿童）：** 在 iPad 上看到关于恐龙的视频，画面鲜艳，声音亲切，他还要再看一遍。

## 2. 功能列表 (Feature List - P0 Only)

我们**不做**：像皮克斯那样的复杂 3D 动画，不做复杂的人物对口型。我们做 **"Dynamic Slideshow" (动态幻灯片)** 风格。

### P0 功能 (必须有)
1.  **脚本生成器 (Script Engine)**
    *   **Tech:** OpenAI API (GPT-4)
    *   **Structure:** JSON 输出 `{ "title": "...", "scenes": [ {"text": "...", "visual_prompt": "..."} ] }`
    *   **Logic:** 必须严格控制字数（适合儿童的语速）。

2.  **视觉生成 (Visual Gen)**
    *   **Tech:** Midjourney V6 (API/Proxy)
    *   **Style:** 使用以固定的 `--sref` (Style Reference) 码，保证所有恐龙画风一致（如 "Cute 3D Pixar Style"）。
    *   **Action:** 简单的 Zoom/Pan 效果 (Ken Burns) 让图片动起来。

3.  **视频合成 (Assembly)**
    *   **Tech:** Python `moviepy`
    *   **Logic:** Audio + Image + Subtitles = Video.
    *   **BGM:** 预设 5 首欢快的无版权音乐循环使用（不要每次都生成，省钱）。

## 3. 技术架构 (Technical Architecture)

```mermaid
graph LR
    Input[Topic: "Triceratops"] --> LLM[GPT-4 Scripting]
    LLM --> JSON[Script JSON]
    
    JSON --> TTS[ElevenLabs Audio]
    JSON --> IMG[Midjourney Images]
    
    TTS --> Assets[Assets Folder]
    IMG --> Assets
    
    Assets --> MoviePy[Python Assembler]
    MoviePy --> Result[Result.mp4]
```

## 4. 成功指标 (Success Metrics)
*   **自动化率 (Automation Rate):** 100% (除了上传 YouTube 这一步，生成过程不应有人工干预)
*   **成本 (Cost per Video):** < $2.00 (TTS + MJ 成本)
*   **完播率 (Retention):** > 40% (通过鲜艳色彩和快节奏实现)

## 5. 开发计划 (Sprint 1)
*   **Day 1:** 写好 `prompts.py` (GPT-4 System Prompt)。
*   **Day 2:** 调试 Midjourney API，确定画风 `--sref`。
*   **Day 3:** 写 `assembler.py` (MoviePy 拼接逻辑)。
*   **Day 4:** 跑通第一个 "Hello World" 视频。
