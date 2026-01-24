# 双轨并行执行路线图 (Dual-Track Execution Roadmap)

**目标：** 一人公司，4年1000万营收
**选定方向：**
1.  **现金流引擎 (Cash Flow)**: 北美垂直 Micro-SaaS (AI 数字化员工)
2.  **资产引擎 (Asset Builder)**: 自动化儿童科普频道 (Kids AI Tube)

---

## 战略协同：如何一人分饰两角？

作为“一人公司”，最大的风险是精力分散。我们采用**“以战养战”**策略：
*   **白天 (美东时间工作时段)**：专注于 **AI 接待员** 的业务落地（BD、调试、客户反馈）。这是**“狩猎”**，需要实时交互。
*   **夜间 (非工作时段/后台)**：运行 **Kids AI Tube** 的自动化脚本。这是**“种田”**，机器自动生产，无需干预。

---

## 轨道一：北美 AI 数字化员工 (The AI Receptionist)

**定位：** 为北美蓝领/服务业提供“永不漏单”的 AI 语音接待员。
**核心价值：** 漏接电话 = 丢钱。AI 接听 = 存钱。

### 1. 技术栈选型 (Tech Stack)
*   **语音底座 (Voice Engine)**: **Vapi.ai** (低延迟，支持打断，开发者友好) 或 **Bland.ai**。
*   **通信 (Telephony)**: **Twilio** (购买北美本地号码，短信收发)。
*   **大脑 (Brain)**: **OpenAI GPT-4o** (理解意图，提取 Slot：时间、地点、问题)。
*   **工具链 (Integrations)**:
    *   **Cal.com / Google Calendar API**: 读取空闲，写入预约。
    *   **Stripe**: (进阶) 电话中发送支付链接。
    *   **Make.com (Integromat)**: 快速搭建后端逻辑流 (Webhook 处理)。

### 2. MVP 定义 (最小可行性产品)
*   **目标客户**：房屋检测师 (Home Inspectors) 或 园艺师 (Landscapers)。
*   **功能闭环**：
    1.  客户拨打 Twilio 号码。
    2.  AI 接通："Thanks for calling [Name] Landscaping. I can help with quotes or scheduling."
    3.  客户："I need my lawn mowed this Friday."
    4.  AI (查日历): "We have a slot at 2 PM. Does that work?"
    5.  客户："Yes."
    6.  挂断 -> AI 发送确认短信给客户 -> AI 发送工单短信给园艺师。

### 3. 执行步骤 (Next Steps)
1.  注册 Vapi.ai 和 Twilio 账号。
2.  编写第一版 System Prompt (Persona: 专业、友好的前台)。
3.  跑通 "Call -> Calendar" 的自动化流程。

---

## 轨道二：自动化儿童科普频道 (Kids AI Tube)

**定位：** 百科全书式的儿童教育视频矩阵（恐龙、交通工具、动物）。
**核心价值：** 建立长尾流量资产，赚取 YouTube AdSense 和 品牌植入。

### 1. 工业化流水线 (The Pipeline)
**核心逻辑：** `Topic` -> `Python Script` -> `Video File`

*   **脚本 (Scripting)**:
    *   **Source**: GPT-4 生成结构化 JSON (Title, Educational Facts, Scene Descriptions)。
    *   *Example*: "T-Rex: The King of Dinosaurs"
*   **视觉 (Visuals)**:
    *   **Midjourney v6 (via API)**: 生成一致画风的角色 (Style Reference)。
    *   **Runway Gen-2 / Pika**: 让静态图动起来 (4s loops)。
*   **听觉 (Audio)**:
    *   **ElevenLabs**: "Friendly Teacher" Voice Clone。
    *   **Suno AI**: 生成背景 BGM (Instrumental, playful)。
*   **剪辑 (Editing)**:
    *   **Python MoviePy / FFmpeg**: 自动拼接素材，添加 Ken Burns 效果（推拉镜头），添加字幕 (Whisper timestamping)。

### 2. 内容策略 (Content Strategy)
*   **垂直切入**：**"The Ultimate Dinosaur Encyclopedia"** (恐龙百科)。
    *   这种内容结构高度标准化，不管是霸王龙还是三角龙，结构都是：名字含义 -> 吃什么 -> 多大 -> 哪里发现。非常适合程序化生成。
*   **多语言**：代码写好后，翻译 Text -> 重新 TTS -> 重新合成 = 英语/西语/中文 三个频道。

### 3. 执行步骤 (Next Steps)
1.  确定美术风格 (Midjourney Prompt Engineering)。
2.  编写 `generator.py`：输入一个恐龙名字，输出一个 2分钟视频。
3.  建立 YouTube 频道，准备上传脚本。

---

## 资源分配建议

| 维度 | AI 接待员 (SaaS) | 儿童科普 (Content) |
| :--- | :--- | :--- |
| **你的角色** | **产品经理 + 销售** | **首席架构师** |
| **代码量** | 20% (主要靠 API 胶水代码) | 80% (复杂的媒体处理管线) |
| **现金流** | **快** (谈成一个客户收 $500) | **慢** (积累播放量需要数月) |
| **建议投入** | **50% 精力 (白天)** | **50% 精力 (夜间/周末)** |

**立即行动 (Action Item)：**
我们要先跑通哪一个的 **"Hello World"**？
*   **A**: 用 Vapi 接通第一个 AI 电话？
*   **B**: 用 Python 生成第一个 10 秒钟的恐龙视频？
