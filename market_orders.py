# [your_name]_binance_bot/src/market_orders.py
import argparse
from utils import get_binance_client, logger, validate_inputs

def place_market_order(symbol, side, quantity):
    client = get_binance_client()
    if not client:
        return

    # Validation
    if not validate_inputs(symbol, quantity):
        return

    try:
        logger.info(f"Attempting Market Order: {side} {quantity} {symbol}")
        
        # 'market' type use kara
        order = client.create_order(
            symbol=symbol,
            type='market',
            side=side,
            amount=quantity
        )
        
        logger.info(f"SUCCESS: Market Order placed. ID: {order['id']}")
        print(f"Market Order Executed: {order['id']}")

    except Exception as e:
        logger.error(f"ERROR placing market order: {str(e)}", exc_info=True)

if __name__ == "__main__":
    # CLI arguments sathi setup
    parser = argparse.ArgumentParser(description='Place a Market Order on Binance Futures')
    parser.add_argument('symbol', type=str, help='Trading Symbol (e.g., BTC/USDT)')
    parser.add_argument('side', type=str, choices=['buy', 'sell'], help='Order side (buy/sell)')
    parser.add_argument('quantity', type=float, help='Quantity to trade')

    args = parser.parse_args()
    place_market_order(args.symbol, args.side, args.quantity)

# Running Example: python src/market_orders.py BTC/USDT buy 0.001