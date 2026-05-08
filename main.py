import click
import time
from bot.client import BinanceFuturesClient
from bot.validators import validate_symbol, validate_side, validate_quantity, validate_order_type, validate_price
from bot.risk_manager import RiskManager
from bot.notifier import TelegramNotifier
from bot.logging_config import logger

@click.group()
def cli():
    """PrimeTrade AI - Professional Binance Futures Trading Bot"""
    pass

@cli.command()
@click.option("--symbol", default="BTCUSDT", help="Trading symbol")
def status(symbol):
    """Check account balance and market price."""
    try:
        client = BinanceFuturesClient()
        balance = client.get_account_balance()
        price = client.get_market_price(symbol)
        
        click.echo(f"--- Status for {symbol} ---")
        click.echo(f"Account Balance: {balance} USDT")
        click.echo(f"Current Price: {price} USDT")
    except Exception as e:
        logger.error(f"Status check failed: {e}")

@cli.command()
@click.option("--symbol", required=True, help="Trading symbol (e.g. BTCUSDT)")
@click.option("--side", required=True, help="BUY or SELL")
@click.option("--qty", required=True, help="Quantity to trade")
@click.option("--type", "order_type", default="MARKET", help="MARKET or LIMIT")
@click.option("--price", default=None, help="Price for LIMIT orders")
@click.option("--risk", default=0.02, help="Risk percentage (0.01 = 1%)")
def trade(symbol, side, qty, order_type, price, risk):
    """Place a trade with automatic risk management."""
    try:
        # Validate inputs
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        qty = validate_quantity(qty)
        order_type = validate_order_type(order_type)
        price = validate_price(price, order_type)

        client = BinanceFuturesClient()
        rm = RiskManager(risk_per_trade=risk)
        notifier = TelegramNotifier()

        # Execute Order
        order = client.place_futures_order(symbol, side, order_type, qty, price)
        
        if order:
            # For MARKET orders, avgPrice might be in the response. For LIMIT, it's the requested price.
            entry_price = float(order.get('avgPrice', 0)) or price or client.get_market_price(symbol)
            sl, tp = rm.get_sl_tp_prices(side, entry_price)
            
            click.echo(f"✅ Trade Success: {side} {qty} {symbol} ({order_type})")
            click.echo(f"📈 Entry: {entry_price} | SL: {sl} | TP: {tp}")
            
            # Send Notification
            notifier.notify_trade(symbol, side, qty, entry_price)
        else:
            click.echo("❌ Trade failed. Check logs for details.")
            
    except Exception as e:
        logger.error(f"Trade command failed: {e}")
        click.echo(f"⚠️ Error: {e}")

if __name__ == "__main__":
    cli()
