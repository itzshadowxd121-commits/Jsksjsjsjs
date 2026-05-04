import logging
import random
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# =============================================================================
# 1. CONFIGURATION & SETTINGS
# =============================================================================

# --- Telegram Bot Configuration ---
# IMPORTANT: Replace this placeholder with your actual BotFather token!
TELEGRAM_BOT_TOKEN = "8641761765:AAFQuuo6JpDyfuT605m6KYU9oZE_9WBW_Yc"

# --- Username Finder Configuration ---
# The specific length requested by the user
TARGET_USERNAME_LENGTH = 5

# Themes/Base words to draw from for 'meaning'
# Since we are limited to 5 letters, we use shorter, punchier words.
THEME_WORDS = [
    "zen", "nova", "echo", "star", "void", "byte", "glow", "atom"
]

# Setup basic logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO
)
logger = logging.getLogger(__name__)


# =============================================================================
# 2. USERNAME FINDER LOGIC
# =============================================================================

class UsernameFinder:
    """Handles the generation and simulation of Telegram username checks."""

    def __init__(self):
        self.themes = THEME_WORDS
        print("UsernameFinder initialized. Ready to generate names.")

    def _generate_base_name(self) -> str:
        """
        Generates a random, meaningful name structure targeted to be
        close to the desired length, allowing for padding/modification.
        """
        theme = random.choice(self.themes)

        # We aim for the base word length, and if it's too short, pad it.
        base = theme.lower()

        # Add a small, random suffix (e.g., number, letter) to increase uniqueness
        suffix = random.randint(1, 9)

        # Combine them and ensure we stick close to the target length
        potential_name = f"{base}{suffix}"

        # If the combination is too long, we might truncate or simplify,
        # but for 5 letters, we prioritize the core theme + number.
        if len(potential_name) > TARGET_USERNAME_LENGTH:
            return potential_name[:TARGET_USERNAME_LENGTH]

        # Pad with a letter if it's too short (e.g., theme 'zen' + num 1 -> 'zen1' (4 chars))
        if len(potential_name) < TARGET_USERNAME_LENGTH:
            padding_char = random.choice("xyz")
            return potential_name + padding_char

        return potential_name


    def find_unused_usernames(self, count: int = 5) -> list[str]:
        """
        Generates and attempts to validate a specified number of usernames.

        NOTE: This implementation SIMULATES the check for availability.
        """
        found_names = []
        attempts = 0

        print(f"Starting search for {count} usernames of length {TARGET_USERNAME_LENGTH}...")

        # We iterate until we find enough, or hit a high attempt cap
        while len(found_names) < count and attempts < count * 20:
            new_name = self._generate_base_name()

            # --- SIMULATED CHECK ---
            is_available = self._simulate_check_availability(new_name)
            # -----------------------

            if is_available:
                found_names.append(new_name)

            attempts += 1

        print(f"Search finished after {attempts} attempts.")
        return found_names

    def _simulate_check_availability(self, username: str) -> bool:
        """
        Placeholder method: Simulates API check.
        For demonstration, names ending in '0' are always unavailable.
        """
        if username.endswith('0'):
            return False
        # Simple chance of being available for others
        return random.random() > 0.2


# =============================================================================
# 3. TELEGRAM BOT HANDLERS
# =============================================================================

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Sends a welcome message when the /start command is issued."""
    await update.message.reply_text(
        '✨ Hello! I am your Telegram Username Finder Bot.\n\n'
        f'I specialize in finding **{TARGET_USERNAME_LENGTH}-letter** meaningful usernames!'
    )

async def find_usernames_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handles the /find command to search for usernames."""
    await update.message.reply_text("⏳ Searching for meaningful usernames... This might take a moment!")

    try:
        finder = UsernameFinder()
        # Requesting 5 names as per the requirement
        usernames = finder.find_unused_usernames(count=5)

        if usernames:
            message = "✅ Found the following potential usernames for you:\n\n"
            for i, name in enumerate(usernames, 1):
                # Format as a clickable link
                link = f"@{name}"
                message += f"{i}. {link}\n"

            await update.message.reply_text(message)
        else:
            await update.message.reply_text("😔 I couldn't find any available usernames matching the criteria right now. Try asking again!")

    except Exception as e:
        logger.error(f"Error during username finding: {e}")
        await update.message.reply_text(f"❌ An internal error occurred while finding usernames: {e}")

# =============================================================================
# 4. MAIN EXECUTION
# =============================================================================

def main() -> None:
    """Start the bot."""
    if TELEGRAM_BOT_TOKEN == "8641761765:AAFQuuo6JpDyfuT605m6KYU9oZE_9WBW_Yc":
        print("\n" + "="*60)
        print("!!! CRITICAL SETUP ERROR !!!")
        print("Please update 'TELEGRAM_BOT_TOKEN' in this file with your actual token.")
        print("="*60)
        return

    # 1. Create the Application
    application = Application.builder().token(TELEGRAM_BOT_TOKEN).build()

    # 2. Register handlers
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("find", find_usernames_command))

    # 3. Run the bot
    logger.info("Bot is starting polling. Press Ctrl+C to stop.")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()
