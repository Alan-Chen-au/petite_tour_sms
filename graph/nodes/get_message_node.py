"""
Get Message Node
Collects and validates SMS message content from user
"""

from graph.state import SMSGraphState


def get_message_node(state: SMSGraphState) -> dict:
    """
    Get Message node - collects user input and validates
    
    Responsibilities:
    - Accept user input
    - Validate input is not empty
    - Return to self if invalid
    - Transition to Confirm if valid
    
    Args:
        state: Current workflow state
        
    Returns:
        dict: Updated state with message or error
    """
    
    print("\n" + "="*60)
    print("Enter your SMS message")
    print("="*60)
    
    user_input = input("\nEnter your message: ").strip()
    
    # Validate input
    if not user_input:
        print("\nError: Message cannot be empty. Please try again.")
        return {
            "error_message": "Empty message",
            "current_step": "get_message"
        }
    
    print(f"\nMessage received: '{user_input}'")
    
    return {
        "user_message": user_input,
        "current_step": "confirm"
    }
