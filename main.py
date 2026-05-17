import os
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from src.graph_simple import create_simple_graph
from src.graph_memory import create_memory_graph
from src.graph_tools import create_tool_graph

load_dotenv()

def question_1():
    print("\n=== Question 1: Basic LangGraph ===")
    graph = create_simple_graph()
    inputs = {"messages": [HumanMessage(content="Hello from Question 1!")]}
    result = graph.invoke(inputs)
    print(f"Bot Response: {result['messages'][-1].content}")

def question_2():
    print("\n=== Question 2: LangGraph with Memory ===")
    graph = create_memory_graph()
    config = {"configurable": {"thread_id": "tp9_memory_test"}}
    
    print("Turn 1: Telling my name...")
    graph.invoke({"messages": [HumanMessage(content="My name is Zakariae")]}, config=config)
    
    print("Turn 2: Asking my name...")
    result = graph.invoke({"messages": [HumanMessage(content="Do you remember my name?")]}, config=config)
    print(f"Bot Response: {result['messages'][-1].content}")

def question_3():
    print("\n=== Question 3: LangGraph with Tools ===")
    graph = create_tool_graph()
    inputs = {"messages": [HumanMessage(content="Check the weather in Berkane")]}
    result = graph.invoke(inputs)
    print(f"Bot Response: {result['messages'][-1].content}")

if __name__ == "__main__":
    question_1()
    question_2()
    question_3()
