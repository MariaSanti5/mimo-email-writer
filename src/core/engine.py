"""
Email Writer Engine — generates professional emails using MiMo V2.5.
"""
import os
import json
import asyncio
import aiohttp
from typing import Optional

MIMO_API_URL = "https://api.xiaomi.com/v1/chat/completions"
MIMO_MODEL = "MiMo-V2.5"

TONE_INSTRUCTIONS = {
    "professional": "Write in a formal, professional tone suitable for business communication.",
    "casual": "Write in a friendly, relaxed tone suitable for informal communication.",
    "urgent": "Write with urgency and clarity, emphasizing time-sensitivity.",
    "friendly": "Write in a warm, approachable tone while remaining professional.",
    "persuasive": "Write persuasively, emphasizing benefits and clear calls to action.",
}


class EmailWriterEngine:
    """AI-powered email writing engine using MiMo V2.5."""

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("MIMO_API_KEY", "")

    async def _call_mimo(self, prompt: str) -> str:
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        payload = {
            "model": MIMO_MODEL,
            "messages": [
                {"role": "system", "content": "You are an expert email writer. Generate professional, well-structured emails."},
                {"role": "user", "content": prompt},
            ],
            "temperature": 0.7,
            "max_tokens": 2000,
        }
        async with aiohttp.ClientSession() as session:
            async with session.post(MIMO_API_URL, json=payload, headers=headers) as resp:
                data = await resp.json()
                return data["choices"][0]["message"]["content"]

    async def generate_email(
        self,
        context: str,
        tone: str = "professional",
        recipient: str = "",
        language: str = "english",
    ) -> dict:
        tone_inst = TONE_INSTRUCTIONS.get(tone, TONE_INSTRUCTIONS["professional"])
        prompt = (
            f"Write an email based on the following context:\n"
            f"Context: {context}\n"
            f"Recipient: {recipient}\n"
            f"Language: {language}\n\n"
            f"Tone instructions: {tone_inst}\n\n"
            f"Please provide:\n"
            f"1. A professional email draft\n"
            f"2. A suggested subject line\n"
            f"3. 3 alternative subject line variants for A/B testing\n"
            f"4. A follow-up email for if no response in 3 days\n\n"
            f"Format your response as JSON with keys: email, subject, subject_variants, followup"
        )
        result = await self._call_mimo(prompt)
        try:
            parsed = json.loads(result)
        except json.JSONDecodeError:
            parsed = {
                "email": result,
                "subject": "Follow-up",
                "subject_variants": ["Re: Your inquiry", "Following up", "Quick update"],
                "followup": "Hi,\n\nFollowing up on my previous email.",
            }
        return parsed

    async def generate_sequence(
        self, context: str, steps: int = 3, tone: str = "professional"
    ) -> list:
        prompt = (
            f"Create a {steps}-step email sequence for: {context}\n"
            f"Tone: {tone}\n\n"
            f"Provide each step with subject line, email body, and timing.\n"
            f"Format as JSON array with keys: step, subject, body, timing"
        )
        result = await self._call_mimo(prompt)
        try:
            return json.loads(result)
        except json.JSONDecodeError:
            return [{"step": 1, "subject": "Initial", "body": result[:500], "timing": "Day 1"}]

    async def process(self, data: dict) -> dict:
        mode = data.get("mode", "email")
        if mode == "sequence":
            seq = await self.generate_sequence(
                context=data.get("context", ""),
                steps=data.get("steps", 3),
                tone=data.get("tone", "professional"),
            )
            return {"sequence": seq, "status": "success"}
        result = await self.generate_email(
            context=data.get("context", ""),
            tone=data.get("tone", "professional"),
            recipient=data.get("recipient", ""),
            language=data.get("language", "english"),
        )
        return {**result, "status": "success"}
