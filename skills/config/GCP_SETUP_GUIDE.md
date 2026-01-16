# GCP Setup Guide for SecondMe

This guide walks you through creating a Google Cloud Project and enabling APIs for SecondMe.

## Step 1: Create Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Click **Select a project** → **New Project**
3. Name: `secondme`
4. Click **Create**

## Step 2: Enable APIs

1. In the project, go to **APIs & Services** → **Library**
2. Search and enable:
   - **Google Calendar API**
   - **Gmail API**

## Step 3: Add Test Users (IMPORTANT!)

> ⚠️ **This step is required to fix the "access_denied" error.**

1. Go to **APIs & Services** → **OAuth consent screen**
2. Scroll down to **Test users** section
3. Click **+ ADD USERS**
4. Add your email: `erichecan@gmail.com`
5. Click **Save**

Now your email is authorized to use this app during testing.

## Step 4: Create OAuth Credentials

1. Go to **APIs & Services** → **Credentials**
2. Click **Create Credentials** → **OAuth client ID**
3. If prompted, configure OAuth consent screen:
   - User Type: **External**
   - App name: `SecondMe`
   - User support email: Your email
   - Developer contact: Your email
   - Click **Save and Continue** through all steps
4. Back to Credentials → **Create OAuth client ID**:
   - Application type: **Desktop app**
   - Name: `SecondMe Desktop`
5. Click **Create**
6. **Download JSON** and save as:
   ```
   /Users/eric/Desktop/secondme/skills/config/credentials.json
   ```

## Step 4: First-Time Authorization

Run this command to authorize (a browser window will open):
```bash
python3 /Users/eric/Desktop/secondme/skills/personal-assistant-agent/scripts/daily_briefing.py --memory-path /Users/eric/Desktop/secondme/记忆系统
```

This will:
1. Open a browser for Google login
2. Ask you to grant Calendar and Gmail permissions
3. Save `token.json` to the config directory

## Important Notes

- This is **free** within Google's generous quotas (way more than personal use needs)
- The OAuth token needs refresh every ~7 days if the app is in "Testing" mode
- To avoid this, you can publish the app (no review needed for personal use with <100 users)
