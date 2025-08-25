from typing import Annotated
from typing_extensions import TypedDict
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import AnyMessage, add_messages
from langgraph.checkpoint.memory import MemorySaver
from dotenv import load_dotenv
load_dotenv()

# 1) Define the graph state (just a running chat history)
class State(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]


# 2) Wire up the Gemini chat model
# NOTE: Gemini doesn’t support system messages; use user text for instructions when needed.
llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",   # <- the model id you asked for
    temperature=0.3,
)


# 3) A single node that calls the model and appends the reply
def chatbot_node(state: State):
    ai_msg = llm.invoke(state["messages"])
    return {"messages": [ai_msg]}


# 4) Build the smallest possible LangGraph
builder = StateGraph(State)
builder.add_node("chatbot", chatbot_node)
builder.add_edge(START, "chatbot")
builder.add_edge("chatbot", END)

# Optional: keep per-thread history in memory
memory = MemorySaver()
app = builder.compile(checkpointer=memory)


# 5) Tiny REPL to chat
if __name__ == "__main__":
    print("Chatbot ready. Type 'quit' to exit.")
    thread = {"configurable": {"thread_id": "demo"}}
    while True:
        user_text = input("You: ").strip()
        if user_text.lower() in {"quit", "exit"}:
            break
        result = app.invoke({"messages": [HumanMessage(content=user_text)]}, config=thread)
        print("Bot:", result["messages"][-1].content)
