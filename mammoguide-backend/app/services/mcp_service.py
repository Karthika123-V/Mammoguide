import httpx
from loguru import logger
from typing import Optional

MCP_SERVER_URL = "http://localhost:5678/mcp/e434df98-1407-4e0c-8089-d91503dbd233"

async def call_schedule_followup(name: str, email: str, phone: str, risk_level: str) -> bool:
    """
    Calls the n8n MCP tool 'schedule_followup' to automate reminders.
    """
    payload = {
        "method": "tools/call",
        "params": {
            "name": "schedule_followup",
            "arguments": {
                "name": name,
                "email": email,
                "phone": phone,
                "riskLevel": risk_level
            }
        }
    }
    
    try:
        async with httpx.AsyncClient() as client:
            logger.info(f"Calling MCP tool 'schedule_followup' for {name} ({risk_level})")
            response = await client.post(MCP_SERVER_URL, json=payload, timeout=30.0)
            
            if response.status_code == 200:
                logger.success(f"Successfully scheduled follow-up via MCP for {name}")
                return True
            else:
                logger.error(f"MCP Tool Error ({response.status_code}): {response.text}")
                return False
    except Exception as e:
        logger.error(f"Failed to connect to MCP server: {e}")
        return False
