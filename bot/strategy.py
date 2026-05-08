import pandas as pd
from bot.logging_config import logger

class SimpleStrategy:
    def __init__(self, rsi_period=14, rsi_overbought=70, rsi_oversold=30):
        self.rsi_period = rsi_period
        self.rsi_overbought = rsi_overbought
        self.rsi_oversold = rsi_oversold

    def calculate_rsi(self, prices):
        """Calculates RSI using pandas."""
        delta = prices.diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=self.rsi_period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=self.rsi_period).mean()
        
        rs = gain / loss
        rsi = 100 - (100 / (1 + rs))
        return rsi

    def generate_signal(self, historical_data):
        """
        Generates BUY/SELL signal based on RSI.
        :param historical_data: List of close prices
        """
        if len(historical_data) < self.rsi_period + 1:
            return None
            
        df = pd.DataFrame(historical_data, columns=['close'])
        rsi_series = self.calculate_rsi(df['close'])
        current_rsi = rsi_series.iloc[-1]
        
        logger.info(f"Strategy Check: Current RSI={current_rsi:.2f}")

        if current_rsi < self.rsi_oversold:
            return "BUY"
        elif current_rsi > self.rsi_overbought:
            return "SELL"
        
        return None
