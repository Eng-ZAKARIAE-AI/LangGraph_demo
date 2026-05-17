from typing import TypedDict, List, Annotated
from langgraph.graph import StateGraph, START, END
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
import operator

# Define the state object
class AgentState(TypedDict):
    # The operator.add will allow us to append new messages to the existing list
    messages: Annotated[List[BaseMessage], operator.add]

from src.config import basic_model

# Define the nodes
def chatbot(state: AgentState):
    response = basic_model.invoke(state['messages'])
    return {"messages": [response]}

# Build the graph
def create_simple_graph():
    workflow = StateGraph(AgentState)
    
    # Add nodes
    workflow.add_node("chatbot", chatbot)
    
    # Set the entry point
    workflow.add_edge(START, "chatbot")
    
    # Set the exit point
    workflow.add_edge("chatbot", END)
    
    return workflow.compile()

if __name__ == "__main__":
    graph = create_simple_graph()
    initial_state = {"messages": [HumanMessage(content="Hello LangGraph!")]}
    result = graph.invoke(initial_state)
    for message in result['messages']:
        print(f"{type(message).__name__}: {message.content}")
