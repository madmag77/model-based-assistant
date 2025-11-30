from typing import Literal
from langchain_core.messages import SystemMessage, HumanMessage, ToolMessage
from langchain_ollama import ChatOllama
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode
from langchain_core.tools import tool
from langgraph.checkpoint.memory import MemorySaver
from .models import AgentState
import json

# Initialize LLM
llm = ChatOllama(model="phi4:latest", temperature=0)

@tool
def update_document(content: str):
    """Update the document with the new content."""
    return content

tools = [update_document]
llm_with_tools = llm.bind_tools(tools)

def chatbot(state: AgentState):
    """Process messages and generate response."""
    print(f"--- Chatbot Node Entered ---")
    messages = state["messages"]
    print(f"Messages count: {len(messages)}")
    if messages:
        print(f"Last message: {messages[-1]}")
        
    document = state.get("document", "")
    
    system_prompt = (
        "You are a helpful co-creation assistant. "
        "You are helping the user write a document. "
        "The current document content is provided to you. "
        "If the user asks to update the document, call the 'update_document' tool with the FULL new content. "
        "Do not just send a diff, send the entire document content. "
        "IMPORTANT: You must respond with text or a tool call."
    )
    
    # Check if the last message was a tool output from update_document
    last_message = messages[-1]
    doc_updated = False
    if isinstance(last_message, ToolMessage) and last_message.content == "Document updated.":
        doc_updated = True
    
    # We need to pass the document context to the LLM
    context_message = SystemMessage(content=f"{system_prompt}\n\nCurrent Document:\n{document}")
    
    print("Invoking LLM...")
    response = llm_with_tools.invoke([context_message] + messages)
    print(f"LLM Response: {response}")
    
    return {"messages": [response]}

def doc_writer(state: AgentState):
    """Update the document state based on tool calls."""
    print(f"--- Doc Writer Node Entered ---")
    messages = state["messages"]
    last_message = messages[-1]
    
    if not last_message.tool_calls:
        print("No tool calls found.")
        return {}
        
    new_doc = state.get("document", "")
    for tool_call in last_message.tool_calls:
        print(f"Processing tool call: {tool_call['name']}")
        if tool_call["name"] == "update_document":
            new_doc = tool_call["args"]["content"]
            print(f"Document updated to: {new_doc[:50]}...")
            
    # We also need to add the ToolMessage to the history so the LLM knows the tool ran.
    tool_messages = []
    for tool_call in last_message.tool_calls:
        tool_messages.append(
            ToolMessage(
                content="Document updated.",
                tool_call_id=tool_call["id"]
            )
        )
            
    return {"document": new_doc, "messages": tool_messages}

def should_continue(state: AgentState):
    print(f"--- Should Continue Check ---")
    messages = state["messages"]
    last_message = messages[-1]
    if last_message.tool_calls:
        print("Tool calls detected, routing to doc_writer")
        return "doc_writer"
    print("No tool calls, ending turn")
    return END

def get_graph():

    # Define the graph
    workflow = StateGraph(AgentState)

    workflow.add_node("chatbot", chatbot)
    workflow.add_node("doc_writer", doc_writer)

    workflow.set_entry_point("chatbot")

    workflow.add_conditional_edges(
        "chatbot",
        should_continue,
        {
            "doc_writer": "doc_writer",
            END: END
        }
    )

    workflow.add_edge("doc_writer", "chatbot") # Loop back to chatbot to let it confirm or continue

    checkpointer = MemorySaver()
    graph = workflow.compile(checkpointer=checkpointer)
    graph.get_graph().print_ascii()
    return graph
