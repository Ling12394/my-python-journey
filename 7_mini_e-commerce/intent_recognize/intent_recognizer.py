import json
from dataclasses import dataclass
from typing import Any
import re

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from .prompt import INTENT_RECOGNIZE_PROMPT

"""
{{"intents": ["track_shipping"], "slots": {{"order_id": null, "new_address": null}}, "confidence": 0.0}}
"""
@dataclass(frozen=True)
class IntentResult:
    intents: list[str]
    slots: dict[str, Any]
    confidence: float


class IntentRecognizer:
    """意图识别器：通过大语言模型识别用户输入的意图，输出 IntentResult。"""
    def __init__(self, llm) -> None:
        self.__prompt = ChatPromptTemplate.from_messages([
            ("system", INTENT_RECOGNIZE_PROMPT)
        ])
        self.__llm = llm
        self.__chain = self.__prompt | self.__llm | StrOutputParser()

    def recognize(self, user_input: str, chat_history: str | None = None) -> IntentResult:
        """
        识别用户输入的意图。
        :param user_input: 用户当前输入
        :param chat_history: 最近 N 轮会话（拼好的字符串）
        :return: IntentResult
        """
        # 1. 调用 LLM，得到 JSON 字符串
        chat_history = chat_history or ""
        result = self.__chain.invoke({
            "history": chat_history,
            "user_input": user_input
        })
        # result 是 str 类型 的 json -> dict
        # 2. 解析
        data = self.__parse_str_to_json(result)
        # 2.1 intents
        intents = data.get("intents")
        # 2.2 slots（保证 order_id / new_address 始终存在）
        slots = data.get("slots") if isinstance(data.get("slots"), dict) else {}
        # 2.3 confidence
        try:
            confidence = float(data.get("confidence"))
        except (ValueError, TypeError):
            confidence = 0.0
        confidence = max(0.0, min(1.0, confidence))

        # 3.返回
        return IntentResult(intents, slots, confidence)


    def __parse_str_to_json(self, text: str) -> dict[str, Any]:
        """把模型输出解析为 dict，失败时返回兜底结构。"""
        fallback = {"intents": ["general"], "slots": {"order_id": None, "new_address": None}, "confidence": 0.0}

        if not text or not text.strip():
            return fallback

        try:
            return json.loads(text)
        except json.JSONDecodeError:
            pass

        match = re.search(r"\{.*\}", text, re.DOTALL)
        if match:
            try:
                return json.loads(match.group())
            except json.JSONDecodeError:
                pass

        return fallback