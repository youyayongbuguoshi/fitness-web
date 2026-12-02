import json
import logging

from langchain_core.output_parsers import StrOutputParser

from clients.llm_client import create_llm
from core.config import settings
from models.ai_message import AIMessage
from prompts.loader import load_prompt
from repositories.ai_message_repository import AIMessageRepository
from repositories.user_repository import UserRepository
from schemas.ai import AIChatResponse, AIHistoryResponse, ChatRequest, RecommendRequest

logger = logging.getLogger(__name__)


class AIService:
    def __init__(
        self,
        message_repository: AIMessageRepository,
        user_repository: UserRepository,
    ) -> None:
        self.message_repository = message_repository
        self.user_repository = user_repository
        self.llm = create_llm(settings)

    async def chat(self, user_id: int, payload: ChatRequest) -> AIChatResponse:
        profile = await self._profile(user_id)
        history = await self.message_repository.list_by_session(user_id, payload.session_id)
        prompt = load_prompt("fitness_qa.jinja2")
        reply = ""
        degraded = False

        if self.llm is not None:
            chain = prompt | self.llm | StrOutputParser()
            try:
                reply = await chain.ainvoke(
                    {
                        "goal": profile[0],
                        "level": profile[1],
                        "history": self._history_text(history),
                        "message": payload.message,
                    }
                )
            except Exception as exc:
                logger.warning("AI chat failed: %s", type(exc).__name__)
                degraded = True
        else:
            degraded = True

        reply = (reply or self._fallback_reply(payload.message, profile[0])).strip()
        await self._save_turn(
            user_id, payload.session_id, payload.message, reply, "chat"
        )
        return AIChatResponse(reply=reply, session_id=payload.session_id, degraded=degraded)

    async def recommend(
        self, user_id: int, payload: RecommendRequest
    ) -> AIChatResponse:
        prompt = load_prompt("plan_recommendation.jinja2")
        raw = ""
        degraded = False

        if self.llm is not None:
            chain = prompt | self.llm | StrOutputParser()
            try:
                raw = await chain.ainvoke(payload.model_dump())
            except Exception as exc:
                logger.warning("AI recommendation failed: %s", type(exc).__name__)
                degraded = True
        else:
            degraded = True

        recommendation = self._parse_recommendation(raw)
        if recommendation is None:
            recommendation = self._fallback_plan(payload)
            degraded = True

        reply = (
            f"已为你生成 {recommendation['duration_weeks']} 周训练计划："
            f"{recommendation['title']}。按每周 {recommendation['days_per_week']} 天执行，"
            "每个动作先以标准动作为主，再逐步增加重量或组数。"
        )
        await self._save_turn(
            user_id, payload.session_id, f"推荐训练计划：{payload.goal}", json.dumps(recommendation, ensure_ascii=False), "recommendation"
        )
        return AIChatResponse(
            reply=reply,
            recommendation=recommendation,
            session_id=payload.session_id,
            degraded=degraded,
        )

    async def history(self, user_id: int, session_id: str) -> AIHistoryResponse:
        messages = await self.message_repository.list_by_session(user_id, session_id)
        return AIHistoryResponse(
            items=[
                {
                    "id": item.id,
                    "role": item.role,
                    "message_type": item.message_type,
                    "content": item.content,
                    "created_at": item.created_at,
                }
                for item in messages
            ],
            session_id=session_id,
        )

    async def _profile(self, user_id: int) -> tuple[str, str]:
        user = await self.user_repository.get_by_id(user_id)
        if user is None:
            return "保持健康", "beginner"
        return user.fitness_goal, user.experience_level

    @staticmethod
    def _history_text(history: list[AIMessage]) -> list[dict[str, str]]:
        return [
            {"role": item.role, "content": item.content[:300]}
            for item in history[-8:]
        ]

    async def _save_turn(
        self,
        user_id: int,
        session_id: str,
        question: str,
        answer: str,
        message_type: str,
    ) -> None:
        await self.message_repository.create_many(
            [
                AIMessage(
                    user_id=user_id,
                    session_id=session_id,
                    role="user",
                    message_type=message_type,
                    content=question[:1000],
                ),
                AIMessage(
                    user_id=user_id,
                    session_id=session_id,
                    role="assistant",
                    message_type=message_type,
                    content=answer[:4000],
                ),
            ]
        )

    @staticmethod
    def _parse_recommendation(raw: str) -> dict | None:
        if not raw:
            return None
        cleaned = raw.strip().removeprefix("```json").removesuffix("```").strip()
        try:
            data = json.loads(cleaned)
        except json.JSONDecodeError:
            return None
        if not isinstance(data, dict) or "weekly_schedule" not in data:
            return None
        return data

    @staticmethod
    def _fallback_reply(message: str, goal: str) -> str:
        return (
            f"针对“{message}”，建议围绕{goal}目标安排 3 到 5 次训练。"
            "每次先做 5 到 8 分钟动态热身，再进行 4 个主训练动作，每个动作 3 组、每组 10 到 12 次，组间休息 60 秒。"
            "训练后补充蛋白质和充足水分，并保证 7 小时以上睡眠。若出现关节疼痛，请立即停止相关动作并咨询专业人士。"
        )

    @staticmethod
    def _fallback_plan(payload: RecommendRequest) -> dict:
        focus_map = {
            "增肌": ["上肢推", "下肢力量", "上肢拉", "核心稳定"],
            "减脂": ["全身循环", "有氧间歇", "下肢燃脂", "核心循环"],
            "塑形": ["臀腿塑形", "背部线条", "肩臂塑形", "核心收紧"],
            "提升耐力": ["心肺耐力", "循环训练", "下肢耐力", "核心耐力"],
            "保持健康": ["全身激活", "心肺训练", "力量基础", "拉伸放松"],
        }
        focuses = focus_map.get(payload.goal, focus_map["保持健康"])
        schedule = []
        for index in range(payload.days_per_week):
            schedule.append(
                {
                    "day": index + 1,
                    "focus": focuses[index % len(focuses)],
                    "exercises": [
                        "深蹲 3组x12次",
                        "俯卧撑 3组x10次",
                        "平板支撑 3组x40秒",
                    ],
                }
            )
        return {
            "title": f"{payload.goal}进阶训练计划",
            "goal": payload.goal,
            "level": payload.level,
            "days_per_week": payload.days_per_week,
            "duration_weeks": 4,
            "weekly_schedule": schedule,
            "notes": (payload.limitations or "无特殊限制") + "；训练前热身，训练后拉伸。",
        }
