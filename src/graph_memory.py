from typing import TypedDict, List, Annotated
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
import operator

# Define the state object
class AgentState(TypedDict):
    messages: Annotated[List[BaseMessage], operator.add]

from src.config import basic_model

# Define the chatbot node
def chatbot(state: AgentState):
    response = basic_model.invoke(state['messages'])
    return {"messages": [response]}

# Build the graph with memory
def create_memory_graph():
    workflow = StateGraph(AgentState)
    workflow.add_node("chatbot", chatbot)
    workflow.add_edge(START, "chatbot")
    workflow.add_edge("chatbot", END)
    
    # Initialize memory saver
    memory = InMemorySaver()
    
    # Compile with checkpointer
    return workflow.compile(checkpointer=memory)

if __name__ == "__main__":
    graph = create_memory_graph()
    
    # Thread ID is required for persistent memory
    config = {"configurable": {"thread_id": "1"}}
    
    print("--- Turn 1 ---")
    res1 = graph.invoke({"messages": [HumanMessage(content="My name is Zakariae")]}, config=config)
    print(f"Chatbot: {res1['messages'][-1].content}")
    
    print("\n--- Turn 2 ---")
    res2 = graph.invoke({"messages": [HumanMessage(content="What is my name?")]}, config=config)
    print(f"Chatbot: {res2['messages'][-1].content}")
