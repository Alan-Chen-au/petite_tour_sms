"""
Welcome Node
Greets user and explains SMS functionality
"""

from graph.state import SMSGraphState


def welcome_node(state: SMSGraphState) -> dict:
    """
    Welcome node - greets user and prepares for SMS sending
    
    Responsibilities:
    - Display welcome greeting
    - Explain SMS service
    - Transition to Get Message node
    
    Args:
        state: Current workflow state
        
    Returns:
        dict: Updated state for next node
    """
    
    print("\n" + "="*60)
    print("Welcome to A Petite Tour SMS Service")
    print("="*60)
    print("\nThis service allows you to send SMS messages.")
    print("\nLet's get started!")
    print("\n" + "="*60)
    
    return {
        "current_step": "get_message"
    }
