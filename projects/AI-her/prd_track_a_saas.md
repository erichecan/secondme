# PRD: Track A - AI 语音接待员 (MVP)

**版本：** v0.1 (Ruthless MVP)
**核心理念：** "No UI is the Best UI" (无界面后台，纯语音/短信交互)
**目标用户：** 北美独立执业的房屋检测师 (Solo Home Inspectors)

---

## 1. 用户故事 (User Story)

*   **场景：** Mark 是一个房屋检测师，正在给房子拍屋顶照片。他的手机响了。
*   **现状：** 他无法接听。客户听到语音信箱，挂断，打给下一个检测师。Mark 丢了 $500。
*   **有了我们：** AI 接听 -> 确认 Mark 在忙 -> 询问客户需求 -> 自动查询 Mark 的日历 -> 预约周五下午 2 点检测 -> 发短信给 Mark 确认。
*   **Mark 的体验：** 手机响了一声（AI 接起），5分钟后收到短信："已帮你预约周五下午 2 点的检测，客户叫 Sarah，电话 xxx"。

## 2. 功能列表 (Feature List - P0 Only)

我们**不做**：用户登录后台、数据仪表盘、复杂的 CRM。

### P0 功能 (必须有)
1.  **AI 语音接听 (Voice Answer)**
    *   **Tech:** Vapi.ai (接入 Twilio 号码)
    *   **Logic:** 低延迟 (<800ms)，支持随时打断。
    *   **Persona:** "Hi, thanks for calling HomeSpecs. Mark is inspecting a roof right now. I'm his AI assistant. How can I help?"

2.  **可用性查询 (Availability Check)**
    *   **Tech:** Google Calendar API
    *   **Logic:** 读取 Mark 的日历，识别 "Free/Busy"。
    *   **Interaction:** 客户问 "Is he available Friday?", AI 答 "He has a slot at 2 PM."

3.  **短信闭环 (SMS Handling)**
    *   **Tech:** Twilio Programmable SMS
    *   **Trigger:** 电话挂断后。
    *   **To Customer:** "Hi Sarah, thanks for calling. I've blocked 2PM Friday for you. Mark will confirm shortly."
    *   **To Mark:** "[AI Booking] New Lead: Sarah, 2PM Friday. Call back needed? Y/N"

## 3. 技术架构 (Technical Architecture)

```mermaid
sequenceDiagram
    participant Customer
    participant Twilio
    participant Vapi (AI)
    participant Backend (Python/Make)
    participant GCal (Calendar)
    participant Mark (SOW)

    Customer->>Twilio: Calls Number
    Twilio->>Vapi: Forward Stream
    Vapi->>Customer: "Hello..."
    Customer->>Vapi: "Can I book Friday?"
    Vapi->>Backend: Tool Call: check_availability(Friday)
    Backend->>GCal: Get Free Slots
    GCal-->>Backend: [2 PM, 4 PM]
    Backend-->>Vapi: Available slots
    Vapi->>Customer: "We have 2 PM open."
    Customer->>Vapi: "I'll take it."
    Vapi->>Backend: Tool Call: create_event(Sarah, 2PM)
    Backend->>Twilio: Send SMS to Mark & Customer
```

## 4. 成功指标 (Success Metrics)
*   **电话接通率 (Pickup Rate):** 100% (这是核心价值)
*   **预约完成率 (Conversion):** > 30% (从咨询到锁定时间)
*   **延迟 (Latency):** < 1s (对话流畅度)

## 5. 开发计划 (Sprint 1)
*   **Day 1:** 搞定 Twilio 号码 + Vapi 基础 Prompt。
*   **Day 2:** 写一个简单的 Python FastAPI 服务，暴露 `check_calendar` 接口。
*   **Day 3:** 将接口挂载到 Vapi 的 `functions` 中。
*   **Day 4:** 测试。
