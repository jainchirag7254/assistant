"""
ARIA - Adaptive Reasoning Intelligence Assistant
Main entry point for the system
"""
import sys
import asyncio
from pathlib import Path
from datetime import datetime

# Add project root to path
PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))

from config.settings import settings
from utils.logger import get_logger, setup_logging
from memory_engine.seeder import create_empty_memory_structure, run_onboarding_questionnaire
from memory_engine.reader import read_memory


logger = get_logger("aria")


WELCOME_ART = r"""
    ╔════════════════════════════════════════════════════╗
    ║                                                    ║
    ║           A.R.I.A. - Your AI Companion           ║
    ║                                                    ║
    ║     Adaptive Reasoning Intelligence Assistant    ║
    ║                                                    ║
    ║        Always Learning. Always Evolving.           ║
    ║                                                    ║
    ╚════════════════════════════════════════════════════╝
"""


def check_first_run() -> bool:
    """Check if this is first run (no memories exist)."""
    identity_file = settings.memory_path / "core" / "identity.md"
    return not identity_file.exists()


async def initialize_system() -> bool:
    """Initialize ARIA system."""
    try:
        logger.info("Initializing ARIA system...")

        # Create memory structure
        if not create_empty_memory_structure():
            logger.error("Failed to create memory structure")
            return False

        # Run onboarding if first run
        if check_first_run():
            print("\n" + WELCOME_ART)
            answers = run_onboarding_questionnaire()
            logger.info(f"Onboarding complete for {answers.get('name', 'User')}")
        else:
            print(WELCOME_ART)
            name = read_memory("core", "identity.md")
            if "Name:" in name:
                print(f"Welcome back! 👋\n")
            else:
                print("Welcome back! 👋\n")

        logger.info("System initialized successfully")
        return True

    except Exception as e:
        logger.error(f"Error during initialization: {e}")
        return False


async def main_chat_loop():
    """Main interactive chat loop with LangGraph orchestration."""
    print("\nARIA is ready to chat. Type 'exit' to quit.\n")
    
    try:
        from orchestration.graph import process_message
        use_langgraph = True
    except Exception as e:
        logger.warning(f"LangGraph not available, using basic mode: {e}")
        use_langgraph = False

    thread_id = None

    while True:
        try:
            user_input = input("You: ").strip()

            if user_input.lower() in ["exit", "quit", "bye"]:
                print("\nARIA: Goodbye! I'll remember everything. See you next time. 👋\n")
                break

            if not user_input:
                continue

            # Process through orchestration
            if use_langgraph:
                try:
                    result = await process_message(user_input, thread_id)
                    thread_id = result.get("thread_id")
                    response = result.get("response", "No response")
                    print(f"ARIA: {response}\n")
                except Exception as e:
                    logger.error(f"Orchestration error: {e}")
                    print(f"ARIA: (Processing error, falling back to basic mode)\n")
                    use_langgraph = False
            else:
                # Fallback: simple echo
                print(f"ARIA: I heard you say: '{user_input}'\n")

        except KeyboardInterrupt:
            print("\n\nARIA: Interrupted. Goodbye!\n")
            break
        except Exception as e:
            logger.error(f"Error in chat loop: {e}")
            print(f"Error: {e}\n")


async def main():
    """Main ARIA entry point."""
    try:
        # Setup logging first
        setup_logging()

        logger.info("ARIA starting...")

        # Initialize system
        if not await initialize_system():
            logger.error("Failed to initialize ARIA")
            sys.exit(1)

        # Start main chat loop
        await main_chat_loop()

    except KeyboardInterrupt:
        print("\n\nARIA shutting down gracefully...\n")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    # Run async main
    asyncio.run(main())
