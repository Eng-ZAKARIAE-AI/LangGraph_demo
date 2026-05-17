from typing import TypedDict, List, Annotated, Union, Literal
from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage, ToolMessage
from langchain_core.language_models import BaseChatModel
import operator

# Import tools from TP8
from src.tools.custom_tools import (
    search_news, get_weather, get_employee_info, 
    web_search, tavily_search_tool, get_python_repl_tool
)
from src.config import advanced_model

# Define the state
class AgentState(TypedDict):
    messages: Annotated[List[BaseMessage], operator.add]

# Define the tools list
tools = [search_news, get_weather, get_employee_info, web_search]
tool_node = ToolNode(tools)

# Define the model node
def call_model(state: AgentState):
    messages = state['messages']
    model_with_tools = advanced_model.bind_tools(tools)
    response = model_with_tools.invoke(messages)
    return {"messages": [response]}

# Define the conditional logic to decide if tools should be called
def should_continue(state: AgentState) -> Literal["tools", END]:
    messages = state['messages']
    last_message = messages[-1]
    # If the LLM is a tool calling model, it will have tool_calls in its output
    if hasattr(last_message, "tool_calls") and last_message.tool_calls:
        return "tools"
    return END

# Build the graph
def create_tool_graph():
    workflow = StateGraph(AgentState)
    
    workflow.add_node("agent", call_model)
    workflow.add_node("tools", tool_node)
    
    workflow.add_edge(START, "agent")
    
    # Add conditional edge
    workflow.add_conditional_edges(
        "agent",
        should_continue,
    )
    
    # Add edge from tools back to agent
    workflow.add_edge("tools", "agent")
    
    return workflow.compile()

if __name__ == "__main__":
    graph = create_tool_graph()
    
    print("--- Testing Tool Graph ---")
    # For testing, we might need a message that triggers a tool call if using a real model
    inputs = {"messages": [HumanMessage(content="What is the weather in Berkane?")]}
    # result = graph.invoke(inputs)
    # print(result['messages'][-1].content)
    print("Graph compiled successfully with tools integrated.")
