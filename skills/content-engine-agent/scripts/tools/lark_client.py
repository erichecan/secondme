#!/usr/bin/env python3
"""
Lark (Feishu) Client Wrapper
Handles authentication and Base (Bitable) operations.
"""

import json
import logging
import time
import requests
import yaml
from pathlib import Path

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("lark_client")

class LarkClient:
    def __init__(self, config_path):
        with open(config_path, "r") as f:
            self.config = yaml.safe_load(f)
        
        self.app_id = self.config.get("app_id")
        self.app_secret = self.config.get("app_secret")
        self.base_token = self.config.get("base_token")
        self.tenant_access_token = None
        self.token_expires_at = 0

    def get_tenant_access_token(self):
        """Get or refresh the tenant access token."""
        if self.tenant_access_token and time.time() < self.token_expires_at:
            return self.tenant_access_token
        
        url = "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal"
        headers = {"Content-Type": "application/json; charset=utf-8"}
        payload = {
            "app_id": self.app_id,
            "app_secret": self.app_secret
        }
        
        try:
            resp = requests.post(url, headers=headers, json=payload)
            data = resp.json()
            
            if data.get("code") == 0:
                self.tenant_access_token = data.get("tenant_access_token")
                # Expire 5 minutes early to be safe
                self.token_expires_at = time.time() + data.get("expire", 7200) - 300
                logger.info("Successfully refreshed Lark access token.")
                return self.tenant_access_token
            else:
                logger.error(f"Failed to get token: {data}")
                return None
        except Exception as e:
            logger.error(f"Error getting token: {e}")
            return None

    def list_tables(self):
        """List all tables in the base to verify connection."""
        token = self.get_tenant_access_token()
        if not token:
            return None
        
        url = f"https://open.feishu.cn/open-apis/bitable/v1/apps/{self.base_token}/tables"
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        }
        
        resp = requests.get(url, headers=headers)
        return resp.json()

if __name__ == "__main__":
    # Test connection
    config_file = Path(__file__).parent.parent.parent / "config" / "lark_config.yaml"
    if config_file.exists():
        client = LarkClient(config_file)
        print("Testing connection...")
        result = client.list_tables()
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print("Config file not found.")
