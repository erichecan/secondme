# Content Engine Setup Guide

To get this agent working, we need to connect it to **Feishu (Lark)**.

## Step 1: Create a Feishu App (自建应用)

Since we need to read/write to your Feishu Base (多维表格), we need an App ID.

1.  Go to the **[Feishu Developer Console (开放平台)](https://open.feishu.cn/app)**.
2.  Click **"Create App" (创建企业自建应用)**.
    *   **Name**: SecondMe Brain
    *   **Description**: Content Engine
3.  In the left sidebar, verify you see **"Credentials" (凭证与基础信息)**.
    *   Copy **App ID**.
    *   Copy **App Secret**.

## Step 2: Add Permissions

We need permission to edit Bitable (Base).

1.  Go to **"Permissions" (权限管理)** in the sidebar.
2.  Search for and add these permissions:
    *   `bitable:app:read` (View Bitable apps)
    *   `bitable:app:run` (Edit Bitable apps - checking exact name, usually "Edit Bitable")
    *   *Tip: Just search "Bitable" or "多维表格" and add the Read/Write permissions.*
3.  Click **"Version Management & Release" (版本管理与发布)** -> **"Create Version"** -> **"Publish"**.
    *   *Vital: The app won't work until you publish a version!*

## Step 3: Configure the Agent

Create a file named `skills/content-engine-agent/config/lark_config.yaml` with the following content:

```yaml
app_id: "YOUR_APP_ID_HERE"
app_secret: "YOUR_APP_SECRET_HERE"
```

## Step 4: Create the Base

1.  Create a new **Base (多维表格)** in Feishu.
2.  Copy the **App Token** from the URL.
    *   URL format: `https://feishu.cn/base/bascnXXXXXXXXXX`
    *   The token is the part starting with `bascn...`.
3.  Add this token to your `lark_config.yaml` as `base_token`.
