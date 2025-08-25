from core.nodes.base import BaseNode


class IntentDetectorNode(BaseNode):
    def run(self, state):
        if not self.enabled:
            return state

        message = state.get("message", "").lower()
        intents_enabled = self.settings.get("intents", ["greeting", "goodbye"])

        intent = "unknown"
        if "greeting" in intents_enabled and any(w in message for w in ["hi", "hello"]):
            intent = "greeting"
        elif "goodbye" in intents_enabled and "bye" in message:
            intent = "goodbye"

        state["intent"] = intent
        return state
