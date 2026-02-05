"""
Confirm Node
Gets user confirmation before sending SMS
"""

from graph.state import SMSGraphState


def confirm_node(state: SMSGraphState) -> dict:
    """
    Confirm node - displays message preview and gets confirmation
    
    Responsibilities:
    - Display message preview
    - Ask for yes/no confirmation
    - Route based on user response
    - Handle invalid input with retry
    
    Args:
        state: Current workflow state
        
    Returns:
        dict: Updated state with confirmation or error
    """
    
    message = state.user_message
    
    print("\n" + "="*60)
    print("Message Preview")
    print("="*60)
    print(f"\n{message}\n")
    print("="*60)
    
    while True:
        user_input = input("\nSend this message? (yes/no): ").strip().lower()
        
        if user_input in ["yes", "y"]:
            print("\nConfirmed! Preparing to send...")
            return {
                "is_confirmed": True,
                "current_step": "send_sms"
            }
        
        elif user_input in ["no", "n"]:
            print("\nSMS sending cancelled by user.")
            return {
                "is_confirmed": False,
                "current_step": "complete",
                "final_response": "Cancelled"
            }
        
        else:
            print("\nInvalid input. Please enter 'yes' or 'no'.")
