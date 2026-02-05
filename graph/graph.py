"""
Graph Builder
Constructs the LangGraph workflow for SMS-only functionality
"""

from langgraph.graph import StateGraph, START, END
from graph.state import SMSGraphState
from graph.nodes.welcome_node import welcome_node
from graph.nodes.get_message_node import get_message_node
from graph.nodes.confirm_node import confirm_node
from graph.nodes.send_sms_node import send_sms_node
from graph.nodes.complete_node import complete_node


def build_sms_graph():
    """
    Build LangGraph workflow for SMS-only functionality
    
    Workflow:
        START
          ↓
        welcome (greet user)
          ↓
        get_message (collect message)
          ↓
        confirm (confirm sending)
          ↓
        send_sms (send via MCP)
          ↓
        complete (display result and exit)
          ↓
         END
    
    Returns:
        Compiled graph with SMS workflow
    """
    
    workflow = StateGraph(SMSGraphState)
    
    # Add nodes
    workflow.add_node("welcome", welcome_node)
    workflow.add_node("get_message", get_message_node)
    workflow.add_node("confirm", confirm_node)
    workflow.add_node("send_sms", send_sms_node)
    workflow.add_node("complete", complete_node)
    
    # Add edges - Define workflow flow
    workflow.add_edge(START, "welcome")
    workflow.add_edge("welcome", "get_message")
    
    # Conditional edge for get_message: 
    # - If error, loop back to get_message
    # - If valid, go to confirm
    workflow.add_conditional_edges(
        "get_message",
        lambda state: "get_message" if state.error_message else "confirm"
    )
    
    # Conditional edge for confirm:
    # - If confirmed, go to send_sms
    # - If cancelled, go to complete
    workflow.add_conditional_edges(
        "confirm",
        lambda state: "send_sms" if state.is_confirmed else "complete"
    )
    
    workflow.add_edge("send_sms", "complete")
    workflow.add_edge("complete", END)
    
    # Compile graph
    graph = workflow.compile()
    
    return graph
