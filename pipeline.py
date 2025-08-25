from typing import List, Dict, Any
from core.nodes.base import BaseNode


class Pipeline:
    def __init__(self, layers: List[BaseNode]):
        self.layers = layers

    def run(self, state: Dict[str, Any]) -> Dict[str, Any]:
        for layer in self.layers:
            state = layer.run(state)
        return state
