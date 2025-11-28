# [your_name]_binance_bot/src/advanced/stop_limit.py
import argparse
from utils import get_binance_client, logger, validate_inputs

def place_stop_limit_order(symbol, side, quantity, limit_price, stop_price):
    client = get_binance_client()
    if not client:
        return

    # Validation
    if not validate_inputs(symbol, quantity, limit_price) or not validate_inputs(symbol, 1, stop_price):
        return

    try:
        logger.info(
            f"Attempting Stop-Limit Order: {side} {quantity} {symbol}. "
            f"Stop Price: {stop_price}, Limit Price: {limit_price}"
        )

        # ccxt madhe 'limit' type vapartat ani params madhye 'stopPrice' detat.
        order = client.create_order(
            symbol=symbol,
            type='limit', 
            side=side,
            amount=quantity,
            price=limit_price, 
            params={
                'stopPrice': stop_price, # Ha price trigger sathi ahe
                'timeInForce': 'GTC'
            }
        )
        
        logger.info(f"SUCCESS: Stop-Limit Order placed. ID: {order['id']}")
        print(f"Stop-Limit Placed: Trigger at {stop_price}, Fill at {limit_price}")

    except Exception as e:
        logger.error(f"ERROR placing stop-limit order: {str(e)}", exc_info=True)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Place a Stop-Limit Order on Binance Futures')
    parser.add_argument('symbol', type=str, help='Trading Symbol (e.g., BTC/USDT)')
    parser.add_argument('side', type=str, choices=['buy', 'sell'], help='Order side (buy/sell)')
    parser.add_argument('quantity', type=float, help='Quantity to trade')
    parser.add_argument('limit_price', type=float, help='The price the order will fill at')
    parser.add_argument('stop_price', type=float, help='The price that triggers the order')

    args = parser.parse_args()
    place_stop_limit_order(args.symbol, args.side, args.quantity, args.limit_price, args.stop_price)

# Running Example: python src/advanced/stop_limit.py BTC/USDT sell 0.001 50000 50100