"""
LLM 客户端 - 支持 Gemini / OpenAI
2026-03-07 创建
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# 加载项目根目录的 .env
PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")
load_dotenv()


def generate(prompt: str, system_prompt: str = "", max_tokens: int = 4096) -> str:
    """
    调用 LLM 生成文本。优先 Gemini，其次 OpenAI。
    """
    # 1. 尝试 Gemini
    api_key = os.getenv("GEMINI_API_KEY")
    if api_key:
        try:
            import google.generativeai as genai
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel("gemini-1.5-flash")
            full_prompt = f"{system_prompt}\n\n{prompt}" if system_prompt else prompt
            response = model.generate_content(full_prompt, generation_config={"max_output_tokens": max_tokens})
            return response.text.strip() if response.text else ""
        except Exception as e:
            pass  # fallback to OpenAI

    # 2. 尝试 OpenAI
    api_key = os.getenv("OPENAI_API_KEY")
    if api_key:
        try:
            from openai import OpenAI
            client = OpenAI(api_key=api_key)
            messages = []
            if system_prompt:
                messages.append({"role": "system", "content": system_prompt})
            messages.append({"role": "user", "content": prompt})
            resp = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=messages,
                max_tokens=max_tokens,
            )
            return (resp.choices[0].message.content or "").strip()
        except Exception as e:
            pass

    return ""


def generate_with_fallback(prompt: str, system_prompt: str = "", max_tokens: int = 4096) -> str:
    """生成文本，若无 API 则返回占位"""
    result = generate(prompt, system_prompt, max_tokens)
    if not result:
        return "[LLM 未配置或调用失败，请设置 GEMINI_API_KEY 或 OPENAI_API_KEY]"
    return result
