from core.nodes.base import BaseNode
from core.llm.gemini import get_gemini


class ResponseGeneratorNode(BaseNode):
    def __init__(self, enabled=True, **settings):
        super().__init__(enabled, **settings)
        self.llm = get_gemini()

    def run(self, state):
        if not self.enabled:
            return state

        user_msg = state.get("message", "")
        intent = state.get("intent", "unknown")
        history = state.get("history", [])

        # Guardrails (simple demo)
        if self.settings.get("guardrails", False) and "badword" in user_msg:
            state["response"] = "Sorry, I cannot respond to that."
            return state

        # Tonality control
        tone = self.settings.get("tone", "neutral")
        tone_prompt = {
            "friendly": "Respond in a friendly and casual way.",
            "formal": "Respond in a professional and polite way.",
            "neutral": "",
        }.get(tone, "")

        prompt = f"{tone_prompt}\nUser said: {user_msg}\nIntent: {intent}\nHistory: {history}\nRespond appropriately."

        reply = self.llm.invoke([{"role": "user", "content": prompt}])
        state["response"] = reply.content
        return state
