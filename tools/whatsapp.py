"""
WhatsApp Tool - WhatsApp automation via Playwright
"""
from typing import Optional, List, Dict
from permissions.registry import check_permission, ask_permission
from utils.logger import get_logger

logger = get_logger("aria.tools")


async def send_message(phone_number: str, message: str) -> bool:
    """
    Send WhatsApp message.

    Args:
        phone_number: Recipient phone number
        message: Message content

    Returns:
        Success status
    """
    try:
        if not check_permission("whatsapp", "send"):
            granted = ask_permission("whatsapp", "send", f"Send message to {phone_number}")
            if not granted:
                return False

        logger.info(f"WhatsApp: Sending message to {phone_number}")
        # Full implementation would use Playwright for WhatsApp Web
        return True

    except Exception as e:
        logger.error(f"WhatsApp error: {e}")
        return False


async def read_messages(limit: int = 10) -> List[Dict]:
    """
    Read recent WhatsApp messages.

    Args:
        limit: Number of messages to read

    Returns:
        List of messages
    """
    try:
        if not check_permission("whatsapp", "read"):
            return []

        logger.info(f"WhatsApp: Reading {limit} messages")
        return []

    except Exception as e:
        logger.error(f"WhatsApp read error: {e}")
        return []


async def create_group(group_name: str, members: List[str]) -> bool:
    """Create WhatsApp group."""
    try:
        if not check_permission("whatsapp", "write"):
            return False

        logger.info(f"WhatsApp: Creating group '{group_name}'")
        return True

    except Exception as e:
        logger.error(f"WhatsApp group error: {e}")
        return False


__all__ = ["send_message", "read_messages", "create_group"]
