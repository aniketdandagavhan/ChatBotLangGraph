from typing import Dict, Any


class BaseNode:
    def __init__(self, enabled: bool = True, **settings):
        self.enabled = enabled
        self.settings = settings

    def run(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """Override in subclasses"""
        return state
