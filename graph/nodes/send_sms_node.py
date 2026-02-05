"""
Send SMS Node - Using LangChain MCP Adapters (proper MCP protocol)
"""

import os
import asyncio
from graph.state import SMSGraphState
from langchain_mcp_adapters.tools import load_mcp_tools
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client


async def _send_sms_async(message: str) -> str:
    """
    Send SMS using LangChain MCP adapter.
    Uses proper streamable HTTP transport and session management.

    Args:
        message: The SMS message to send

    Returns:
        Status string indicating success or failure
    """
    mcp_url = os.getenv("MCP_SMS_URL", "https://mcp-sms.onrender.com/mcp")

    try:
        print(f"\nConnecting to MCP server: {mcp_url}")

        # Use streamable HTTP transport (proper MCP protocol)
        async with streamablehttp_client(mcp_url) as (read, write, _):
            async with ClientSession(read, write) as session:
                print("Initializing session...")
                await session.initialize()

                print("Loading tools from MCP server...")
                tools = await load_mcp_tools(session)

                print(f"Available tools: {[t.name for t in tools]}")

                # Find the send_sms tool
                send_sms_tool = next(
                    (tool for tool in tools if tool.name == "send_sms"),
                    None
                )

                if not send_sms_tool:
                    return "❌ send_sms tool not found on MCP server"

                print(f"Invoking send_sms tool with message: {message}")

                # Invoke the tool
                result = await send_sms_tool.ainvoke({"message": message})
                print(f"✅ SMS sent successfully!")
                print(f"Result from mcp-sms: {result}")
                return result

    except Exception as e:
        print(f"❌ Got an error when trying to send sms to service provider: {str(e)}")
        raise


def send_sms_node(state: SMSGraphState) -> dict:
    """
    Send SMS Node for LangGraph - wraps async MCP call

    Args:
        state: LangGraph state containing user_message

    Returns:
        Dictionary with sms_sent, final_response/error_message, and current_step
    """

    sms_body = state.user_message

    if not sms_body:
        print("\nError: No SMS message to send.")
        return {
            "sms_sent": False,
            "error_message": "No message content",
            "current_step": "complete"
        }

    print("\n" + "=" * 60)
    print("Sending SMS via MCP server...")
    print("=" * 60)

    try:
        # Run the async MCP call
        result = asyncio.run(_send_sms_async(sms_body))

        print("\n" + "=" * 60)
        print("Operation Completed Successfully")
        print("=" * 60)

        return {
            "sms_sent": True,
            "final_response": f"SMS sent successfully! {result}",
            "current_step": "complete"
        }

    except Exception as e:
        error_msg = str(e)
        print(f"\n❌ Failed to send SMS: {error_msg}")
        print("=" * 60)

        return {
            "sms_sent": False,
            "error_message": error_msg,
            "current_step": "complete"
        }
