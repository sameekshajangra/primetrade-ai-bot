import os
from binance.client import Client
from binance.exceptions import BinanceAPIException
from bot.logging_config import logger
from dotenv import load_dotenv

load_dotenv()

class BinanceFuturesClient:
    def __init__(self, api_key=None, api_secret=None, testnet=True):
        self.api_key = api_key or os.getenv("BINANCE_API_KEY")
        self.api_secret = api_secret or os.getenv("BINANCE_API_SECRET")
        self.testnet = testnet
        
        if not self.api_key or not self.api_secret:
            logger.error("API Key or Secret missing.")
            raise ValueError("API Key and Secret must be provided via arguments or .env file.")
        
        try:
            self.client = Client(self.api_key, self.api_secret, testnet=self.testnet)
            logger.info(f"Initialized Binance Client (Testnet={self.testnet})")
        except Exception as e:
            logger.error(f"Failed to initialize Binance Client: {e}")
            raise

    def get_account_balance(self, asset="USDT"):
        """Fetches the balance for a specific asset in Futures account."""
        try:
            balances = self.client.futures_account_balance()
            for balance in balances:
                if balance['asset'] == asset:
                    return float(balance['balance'])
            return 0.0
        except BinanceAPIException as e:
            logger.error(f"Error fetching balance: {e}")
            return 0.0

    def get_market_price(self, symbol):
        """Fetches the latest mark price for a symbol."""
        try:
            price_info = self.client.futures_mark_price(symbol=symbol)
            return float(price_info['markPrice'])
        except BinanceAPIException as e:
            logger.error(f"Error fetching price for {symbol}: {e}")
            return None

    def place_futures_order(self, symbol, side, order_type, quantity, price=None):
        """Places a futures order with basic parameters."""
        try:
            params = {
                "symbol": symbol,
                "side": side,
                "type": order_type,
                "quantity": quantity
            }
            if order_type == "LIMIT":
                params["price"] = price
                params["timeInForce"] = "GTC"
            
            order = self.client.futures_create_order(**params)
            logger.info(f"Successfully placed {side} {order_type} order for {symbol}")
            return order
        except BinanceAPIException as e:
            logger.error(f"Failed to place order: {e}")
            return None

    def get_client(self):
        return self.client
