"""
Complete Node
Handles workflow completion and application exit
"""

from graph.state import SMSGraphState


def complete_node(state: SMSGraphState):
    """
    Complete node - displays final status and exits application
    
    Responsibilities:
    - Display operation result
    - Show success/error message
    - Exit application gracefully
    
    Args:
        state: Current workflow state
        
    Returns:
        dict: Final state (application exits before returning)
    """
    
    print("\n" + "="*60)
    
    if state.sms_sent:
        print("Operation Completed Successfully")
        print("="*60)
        print(f"\nSMS Message: '{state.user_message}'")
        print(f"Status: {state.final_response}")
    
    elif state.final_response == "Cancelled":
        print("Operation Cancelled")
        print("="*60)
        print("\nReason: SMS sending cancelled by user.")
    
    else:
        print("Operation Incomplete")
        print("="*60)
        if state.error_message:
            print(f"\nReason: {state.error_message}")
    
    print("\nThank you for using A Petite Tour SMS Service.")
    print("="*60 + "\n")

    # Exit application
    # sys.exit(0)
