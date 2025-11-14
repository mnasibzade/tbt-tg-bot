import sys
import logging
from telegram.ext import Application, CommandHandler
from modules.start import start

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

def read_token():
    try:
        with open("token.txt", "r") as file:
            token = file.read().strip()
            logger.info("Bot token successfully read.")
            return token
    except FileNotFoundError:
        logger.error("Token file (token.txt) not found!")
        return None

TOKEN = read_token()
if not TOKEN:
    logger.error("Bot token missing. Program stopped.")
    sys.exit(1)

def main():
    app = Application.builder().token(TOKEN).build()

    # Handlers
    app.add_handler(CommandHandler("start", start))

    logger.info("Bot polling started...")
    app.run_polling()

if __name__ == "__main__":
    main()
