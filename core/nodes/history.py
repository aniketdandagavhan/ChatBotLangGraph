from collections import defaultdict
from core.nodes.base import BaseNode


class HistoryNode(BaseNode):
    memory = defaultdict(list)

    def run(self, state):
        if not self.enabled:
            return state

        sid = state.get("session_id")
        msg = state.get("message")
        if sid and msg:
            self.memory[sid].append(msg)
        state["history"] = self.memory[sid]
        return state
