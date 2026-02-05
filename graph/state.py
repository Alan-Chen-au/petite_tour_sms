"""
State schema for SMS-only workflow
Defines the structure and fields used throughout the LangGraph workflow
"""

from typing import Optional
from dataclasses import dataclass


@dataclass
class SMSGraphState:
    """
    State schema for SMS workflow
    
    Fields:
        user_message: The SMS message content entered by user
        is_confirmed: Whether user confirmed sending the SMS
        sms_sent: Whether SMS was successfully sent
        error_message: Error details if operation failed
        current_step: Current node in workflow
    """
    
    user_message: Optional[str] = None
    is_confirmed: bool = False
    sms_sent: bool = False
    error_message: Optional[str] = None
    current_step: str = "welcome"
    final_response: Optional[str] = None
