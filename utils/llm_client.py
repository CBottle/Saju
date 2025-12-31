"""
LLM API 클라이언트 (Claude & Gemini)
"""
import os
from typing import Optional
from anthropic import Anthropic
import google.generativeai as genai


class LLMClient:
    """LLM API 통합 클라이언트"""

    def __init__(self, provider: str = "claude"):
        """
        Args:
            provider: 'claude' 또는 'gemini'
        """
        self.provider = provider.lower()

        if self.provider == "claude":
            api_key = os.getenv("ANTHROPIC_API_KEY")
            if not api_key:
                raise ValueError("ANTHROPIC_API_KEY가 설정되지 않았습니다.")
            self.client = Anthropic(api_key=api_key)
            self.model = "claude-3-5-sonnet-20241022"

        elif self.provider == "gemini":
            api_key = os.getenv("GOOGLE_API_KEY")
            if not api_key:
                raise ValueError("GOOGLE_API_KEY가 설정되지 않았습니다.")
            genai.configure(api_key=api_key)
            self.client = genai.GenerativeModel('gemini-pro')
            self.model = "gemini-pro"

        else:
            raise ValueError(f"지원하지 않는 provider: {provider}")

    async def generate(self, prompt: str, max_tokens: int = 2000) -> str:
        """
        LLM으로 텍스트 생성

        Args:
            prompt: 프롬프트
            max_tokens: 최대 토큰 수

        Returns:
            생성된 텍스트
        """
        try:
            if self.provider == "claude":
                message = self.client.messages.create(
                    model=self.model,
                    max_tokens=max_tokens,
                    messages=[
                        {"role": "user", "content": prompt}
                    ]
                )
                return message.content[0].text

            elif self.provider == "gemini":
                response = self.client.generate_content(prompt)
                return response.text

        except Exception as e:
            return f"오류가 발생했습니다: {str(e)}"

    def generate_sync(self, prompt: str, max_tokens: int = 2000) -> str:
        """
        동기 방식으로 텍스트 생성 (비동기가 필요 없는 경우)

        Args:
            prompt: 프롬프트
            max_tokens: 최대 토큰 수

        Returns:
            생성된 텍스트
        """
        try:
            if self.provider == "claude":
                message = self.client.messages.create(
                    model=self.model,
                    max_tokens=max_tokens,
                    messages=[
                        {"role": "user", "content": prompt}
                    ]
                )
                return message.content[0].text

            elif self.provider == "gemini":
                response = self.client.generate_content(prompt)
                return response.text

        except Exception as e:
            return f"오류가 발생했습니다: {str(e)}"
