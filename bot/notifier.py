import os
import requests
from bot.logging_config import logger
from dotenv import load_dotenv

load_dotenv()

class TelegramNotifier:
    def __init__(self):
        self.token = os.getenv("TELEGRAM_BOT_TOKEN")
        self.chat_id = os.getenv("TELEGRAM_CHAT_ID")
        self.enabled = bool(self.token and self.chat_id)
        
        if self.enabled:
            logger.info("Telegram Notifier enabled.")
        else:
            logger.warning("Telegram Notifier disabled (Token or Chat ID missing).")

    def send_message(self, message):
        """Sends a message to the configured Telegram chat."""
        if not self.enabled:
            return

        url = f"https://api.telegram.org/bot{self.token}/sendMessage"
        payload = {
            "chat_id": self.chat_id,
            "text": message,
            "parse_mode": "Markdown"
        }
        
        try:
            response = requests.post(url, json=payload)
            if response.status_code != 200:
                logger.error(f"Telegram API Error: {response.text}")
        except Exception as e:
            logger.error(f"Failed to send Telegram message: {e}")

    def notify_trade(self, symbol, side, qty, price, pnl=None):
        """Standardized trade notification."""
        emoji = "🟢" if side.upper() == "BUY" else "🔴"
        msg = (
            f"{emoji} *Trade Executed*\n"
            f"*Symbol:* {symbol}\n"
            f"*Side:* {side}\n"
            f"*Qty:* {qty}\n"
            f"*Price:* ${price}"
        )
        if pnl is not None:
            msg += f"\n*Est. PnL:* ${pnl}"
        
        self.send_message(msg)
