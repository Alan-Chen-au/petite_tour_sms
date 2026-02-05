# A Petite Tour SMS Service

SMS-only workflow for A Petite Tour using LangGraph.

## Overview

This is a simple, single-operation SMS service that allows users to send SMS messages through a LangGraph-based state machine.

**Features:**
- Welcome node with greeting
- Simple message input with validation
- Message confirmation before sending
- MCP server integration for Twilio SMS
- Plain text interface
- Single operation (exits after sending)

## Project Structure

```
petite_tour_sms/
├── graph/
│   ├── __init__.py
│   ├── state.py                 # State schema
│   ├── graph.py                 # Graph builder
│   └── nodes/
│       ├── __init__.py
│       ├── welcome_node.py      # Welcome greeting
│       ├── get_message_node.py  # Message input
│       ├── confirm_node.py      # Confirmation
│       ├── send_sms_node.py     # SMS delivery
│       └── complete_node.py     # Completion/exit
├── .env.example                 # Example configuration
├── main.py                      # Application entry point
├── pyproject.toml               # Project configuration (uv)
└── README.md                    # This file
```

## Quick Start

### 1. Setup Environment

```bash
# Copy environment file
cp .env.example .env

# Edit .env if needed (configure MCP_SMS_URL)
# Default should work with: https://mcp-sms.onrender.com/mcp
```

### 2. Install Dependencies

Using `uv` (recommended):

```bash
# Sync all dependencies
uv sync
```

### 3. Run Application

```bash
# Start the SMS service
uv run main.py
```

## Workflow

The application follows this flow:

```
START
  ↓
Welcome (greets user)
  ↓
Get Message (collects SMS content)
  ↓
Confirm (shows preview and asks yes/no)
  ↓
Send SMS (sends via MCP server)
  ↓
Complete (shows result and exits)
  ↓
END
```

## Usage Example

```bash
$ uv run main.py

============================================================
A Petite Tour SMS Service
============================================================

============================================================
Welcome to A Petite Tour SMS Service
============================================================

This service allows you to send SMS messages.

Let's get started!

============================================================

============================================================
Enter your SMS message
============================================================

Enter your message: Hello! I'd like to book a tour!

Message received: 'Hello! I'd like to book a tour!'

============================================================
Message Preview
============================================================

Hello! I'd like to book a tour!

============================================================

Send this message? (yes/no): yes

Confirmed! Preparing to send...

============================================================
Sending SMS via MCP server...
============================================================

Success: SMS sent successfully!

============================================================
Operation Completed Successfully
============================================================

SMS Message: 'Hello! I'd like to book a tour!'
Status: SMS sent successfully!

Thank you for using A Petite Tour SMS Service.
============================================================
```

## Error Handling

The application handles various error scenarios gracefully:

### Empty Message
```
Error: Message cannot be empty. Please try again.
```
User is returned to message input.

### Invalid Confirmation
```
Invalid input. Please enter 'yes' or 'no'.
```
User is prompted again for confirmation.

### User Cancellation
```
SMS sending cancelled by user.
```
Application exits gracefully.

### MCP Server Unavailable
```
Error: MCP server unavailable. Please try again later.
```
Application exits after showing error.

### Network Timeout
```
Error: Network timeout. Please try again later.
```
Application exits after showing error.

## Configuration

### Environment Variables

**Required:**
- `MCP_SMS_URL`: MCP server endpoint (default: `https://mcp-sms.onrender.com/mcp`)

**Optional:**
- `SEARCH_TIMEOUT`: HTTP timeout in seconds (default: `10`)
- `MAX_RETRIES`: Maximum retry attempts (default: `3`)

### Python Version

- Minimum: Python 3.10+
- Recommended: Python 3.12+

## Dependencies

- `langgraph>=0.2.0` - Workflow orchestration
- `langchain>=1.0.0` - Core framework
- `langchain-core>=0.3.0` - Core utilities
- `python-dotenv>=1.0.0` - Environment configuration
- `httpx>=0.27.0` - HTTP client for MCP requests

## Development

### Using uv Commands

```bash
# Sync dependencies
uv sync

# Run application
uv run main.py

# Run with specific Python version
uv run --python 3.12 main.py
```

### Project Structure Notes

- **State Schema**: Defined in `graph/state.py`
- **Node Implementations**: Located in `graph/nodes/`
- **Graph Builder**: Main workflow logic in `graph/graph.py`
- **Entry Point**: Application starts from `main.py`

## Workflow Details

### Welcome Node
- Displays greeting message
- Transitions to Get Message node

### Get Message Node
- Accepts user input
- Validates message is not empty
- Loops back if invalid
- Transitions to Confirm if valid

### Confirm Node
- Shows message preview
- Asks yes/no confirmation
- Routes to Send SMS (if yes) or Complete (if no)
- Re-prompts if invalid input

### Send SMS Node
- Prepares JSON-RPC payload
- Calls MCP SMS endpoint
- Handles success and errors
- Transitions to Complete

### Complete Node
- Displays operation result
- Shows success/failure/cancellation message
- Exits application

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError` | Run `uv sync` to install dependencies |
| MCP connection error | Check `MCP_SMS_URL` in `.env` |
| Timeout errors | Verify network connection and MCP server status |
| `KeyboardInterrupt` | Application exits gracefully with `Ctrl+C` |

## Future Enhancements

- Message templates
- SMS history logging
- Multiple recipient support
- Web UI interface
- Batch SMS sending

## License

A Petite Tour - 2026

## Support

For support, please contact: info@apetitetour.com

---

**Status:** Production Ready ✅  
**Version:** 1.0.0  
**Last Updated:** February 3, 2026
