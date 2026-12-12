"""Quick verification script for Ollama (local), Gemini API, and Groq API.

Usage:
    1. Copy .env.example to .env and fill in GEMINI_API_KEY and GROQ_API_KEY.
    2. Run: python scripts/test_llm_setup.py
"""

import os
import requests
from dotenv import load_dotenv

load_dotenv()


def test_ollama() -> None:
    host = os.getenv("OLLAMA_HOST", "http://localhost:11434").rstrip("/")
    model = os.getenv("OLLAMA_MODEL", "llama3.2")
    print(f"\n[1/3] Testing Ollama ({model} @ {host})...")
    try:
        resp = requests.post(
            f"{host}/api/generate",
            json={
                "model": model,
                "prompt": "Reply with exactly: Ollama is ready.",
                "stream": False,
            },
            timeout=60,
        )
        resp.raise_for_status()
        text = resp.json().get("response", "").strip()
        print(f"  OK -> {text}")
    except Exception as exc:
        print(f"  FAILED -> {exc}")


def test_gemini() -> None:
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    print("\n[2/3] Testing Gemini API...")
    if not api_key or api_key.startswith("your_"):
        print("  SKIPPED -> Set GEMINI_API_KEY in .env (get one at https://aistudio.google.com/apikey)")
        return
    try:
        from google import genai

        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents="Reply with exactly: Gemini is ready.",
        )
        print(f"  OK -> {(response.text or '').strip()}")
    except Exception as exc:
        print(f"  FAILED -> {exc}")


def test_groq() -> None:
    api_key = os.getenv("GROQ_API_KEY", "").strip()
    print("\n[3/3] Testing Groq API...")
    if not api_key or api_key.startswith("your_"):
        print("  SKIPPED -> Set GROQ_API_KEY in .env (get one at https://console.groq.com/keys)")
        return
    try:
        from groq import Groq

        client = Groq(api_key=api_key)
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": "Reply with exactly: Groq is ready."}],
            max_tokens=30,
        )
        text = completion.choices[0].message.content.strip()
        print(f"  OK -> {text}")
    except Exception as exc:
        print(f"  FAILED -> {exc}")


if __name__ == "__main__":
    test_ollama()
    test_gemini()
    test_groq()
