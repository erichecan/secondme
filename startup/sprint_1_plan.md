# 双周工作计划 (Sprint 1): 破冰行动

**周期：** Day 1 - Day 14
**CEO 指令：** "Done is better than perfect." 本周期的核心任务是**跑通最小闭环**，不要纠结细节。
**总目标：** SaaS 获得 1 个真实意向，Content 产出 1 个样片。

---

## 1. 部门任务看板 (Departmental OKRs)

### A. CEO 办公室 (你 - 战略家)
*   **目标：** 建立公司节奏，防止动作变形。
*   **关键结果 (KRs)：**
    *   [ ] 每天严格执行“4小时销售/4小时研发”的时间表。
    *   [ ] 选定 SaaS 的具体切入点（是水管工还是房屋检测师？），不再摇摆。
    *   [ ] 完成 Sprint Review，并在 Day 14 决定是否 pivot。

### B. 研发部 (你 - 架构师)
*   **Track A (SaaS) 任务：**
    *   [ ] **Day 1-3 (Hello World):** 购买 Twilio 号码，对接 Vapi.ai，实现“打通电话，AI 说你好”。
    *   [ ] **Day 4-7 (Logic Intergration):** 使用 Make.com 或 Python 实现：电话挂断 -> 自发短信 ("Thanks for calling...")。
    *   [ ] **Day 8-14 (Calendar Hook):** 简单的空闲时间查询逻辑 (暂不需完美对接 Google Calendar，Mock 数据即可)。
*   **Track B (Content) 任务：**
    *   [ ] **Day 1-7 (Scripting):** 写好 `generator.py` 的 v0.1，实现：输入文本 -> 生成字幕 SRT -> 合成 10 秒视频。
    *   [ ] **Day 8-14 (Visuals):** 测试 Midjourney API 参数，固定一套“恐龙风格”的 Prompt。

### C. 增长部 (你 - 销售)
*   **Track A (Sales) 任务：**
    *   [ ] **Day 1-5 (Data Cleaning):** 建立包含 50 个目标客户（如：Austin 地区的房屋检测师）的 Excel 表格（姓名、电话、邮箱）。
    *   [ ] **Day 6-10 (Outreach):** 发送 20 条冷短信/邮件，测试 2 种话术。
        *   话术 A: "帮你接电话的 AI"
        *   话术 B: "不错过任何订单的自动预约系统"
    *   [ ] **Day 11-14 (Feedback):** 争取获得 1 次通话机会或回复 (就算是被拒绝也是有效反馈)。
*   **Track B (Operations) 任务：**
    *   [ ] **Day 1-3:** 注册 YouTube 频道，完成 Logo/Banner 设计（用 AI 生成）。
    *   [ ] **Day 4-14:** 手动上传 3 个竞品视频（Creative Commons 协议）或简单的 AI 样片，测试 Shorts 流量。

### D. 运营部 (你 - 管家)
*   **任务：**
    *   [ ] 注册公司域名 (建议: 简洁、非描述性，如 "SecondMe Labs" 或 "Apex Automation")。
    *   [ ] 开通 Stripe 账号 (为收款做准备)。

---

## 2. 每日日程执行表 (Daily Execution Rhythm)

这是你未来两周必须死磕的时间表。**没有例外。**

| 时间 | 角色 | 具体动作 (Action Items) |
| :--- | :--- | :--- |
| **08:30 - 09:00** | **CEO** | 晨会：查看 Todo，确认今日必须完成的 1 件事。 |
| **09:00 - 12:00** | **增长 (Sales)** | **SaaS 获客**。搜集客户名单，写 Cold Email，去 Reddit/FB Group 潜水找痛点。**禁止写代码。** |
| **12:00 - 13:30** | **Human** | 吃饭，健身，午休。离开屏幕。 |
| **13:30 - 17:30** | **研发 (Dev)** | **Content 自动化**。编写 `generator.py`。这是你的长期资产建设时间。 |
| **17:30 - 18:30** | **研发 (Dev)** | **SaaS 调试**。调试 Vapi/Twilio 接口。 |
| **20:00 - 21:00** | **运营 (Ops)** | 收尾。整理文档，上传视频，回复非紧急邮件。 |

---

## 3. 交付定义 (Definition of Done)

到了 Day 14 (两周后)，你需要向股东（你自己）交付什么？

1.  **SaaS 端：** 一个能打通的 Demo 号码 + 一份包含 50 个潜客的名单 + 至少 1 个真实的市场反馈（哪怕是“滚”）。
2.  **Content 端：** 频道上线，且不仅有一个 LOGO，必须要有一个由于代码生成的 MP4 视频文件。
3.  **心态：** 习惯了“上午卖铲子，下午造印钞机”的节奏。

**CEO 寄语：**
不要这一周只写代码，也不要这一周只做表。**分裂**是痛苦的，但这是从“技术人员”进化成“企业家”的必经之路。执行吧。
