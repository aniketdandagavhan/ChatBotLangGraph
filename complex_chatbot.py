from core.nodes.history import HistoryNode
from core.nodes.intent_detector import IntentDetectorNode
from core.nodes.response_generator import ResponseGeneratorNode
from pipeline import Pipeline


if __name__ == "__main__":
    bot = Pipeline(layers=[
        HistoryNode(),
        IntentDetectorNode(intents=["greeting", "goodbye"]),
        ResponseGeneratorNode(guardrails=True, tone="meditation guru", llm={"model": "gpt-3.5-turbo"}),
    ])

    print("Chatbot ready. Type 'quit' to exit.")
    while True:
        msg = input("You: ").strip()
        if msg.lower() in {"quit", "exit"}:
            break
        result = bot.run({"session_id": "123", "message": msg})
        print("Bot:", result.get("response", ""))
