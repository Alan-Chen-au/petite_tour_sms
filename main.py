"""
Main Application Entry Point
A Petite Tour SMS Service - SMS-only workflow with LangGraph
"""

import sys

from dotenv import load_dotenv

from graph.graph import build_sms_graph
from graph.state import SMSGraphState


def main():
    """
    Main application entry point
    
    Workflow:
    1. Load environment configuration
    2. Initialize LangGraph workflow
    3. Create initial state
    4. Run workflow
    5. Exit
    """
    
    # Load environment variables
    load_dotenv()
    
    print("\n" + "="*60)
    print("A Petite Tour SMS Service")
    print("="*60)
    
    try:
        # Build the graph
        graph = build_sms_graph()
        
        # Create initial state
        initial_state = SMSGraphState()
        
        # Run the graph
        # The complete_node will handle application exit
        graph.invoke(initial_state)
        
    except KeyboardInterrupt:
        print("\n\nApplication interrupted by user.")
        print("Goodbye!\n")
        sys.exit(0)
    
    except Exception as e:
        print(f"\nFatal Error: {str(e)}")
        print("Please contact support for assistance.\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
