from bot.logging_config import logger

class RiskManager:
    def __init__(self, risk_per_trade=0.02, default_tp_percent=0.05, default_sl_percent=0.02):
        """
        :param risk_per_trade: Percentage of account balance to risk per trade (default 2%)
        :param default_tp_percent: Default Take Profit percentage (5%)
        :param default_sl_percent: Default Stop Loss percentage (2%)
        """
        self.risk_per_trade = risk_per_trade
        self.default_tp_percent = default_tp_percent
        self.default_sl_percent = default_sl_percent

    def calculate_position_size(self, balance, entry_price, stop_loss_price):
        """
        Calculates the quantity to trade based on the amount of capital at risk.
        Risk Amount = Balance * risk_per_trade
        Quantity = Risk Amount / (abs(entry_price - stop_loss_price))
        """
        try:
            risk_amount = balance * self.risk_per_trade
            price_risk = abs(entry_price - stop_loss_price)
            
            if price_risk == 0:
                return 0
                
            quantity = risk_amount / price_risk
            logger.info(f"Risk Calculation: Balance={balance}, RiskAmount={risk_amount}, Qty={quantity}")
            return round(quantity, 3)
        except Exception as e:
            logger.error(f"Error calculating position size: {e}")
            return 0

    def get_sl_tp_prices(self, side, entry_price, sl_percent=None, tp_percent=None):
        """
        Calculates SL and TP prices based on entry price and percentages.
        """
        sl_pct = sl_percent or self.default_sl_percent
        tp_pct = tp_percent or self.default_tp_percent

        if side.upper() == "BUY":
            sl_price = entry_price * (1 - sl_pct)
            tp_price = entry_price * (1 + tp_pct)
        else:  # SELL
            sl_price = entry_price * (1 + sl_pct)
            tp_price = entry_price * (1 - tp_pct)

        return round(sl_price, 2), round(tp_price, 2)
