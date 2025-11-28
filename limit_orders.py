# Kunal_binance_bot/src/limit_orders.py
import argparse
from utils import get_binance_client, logger, validate_inputs

def place_limit_order(symbol, side, quantity, price):
    client = get_binance_client()
    if not client:
        return

    # Validation
    if not validate_inputs(symbol, quantity, price):
        return

    try:
        logger.info(f"Attempting Limit Order: {side} {quantity} {symbol} at price {price}")
        
        # 'limit' type use kara
        order = client.create_order(
            symbol=symbol,
            type='limit',
            side=side,
            amount=quantity,
            price=price,
            params={
                'timeInForce': 'GTC' # Order bhareparyant chalel
            }
        )
        
        logger.info(f"SUCCESS: Limit Order placed. ID: {order['id']}")
        print(f"Limit Order Placed: {order['id']} at {price}")

    except Exception as e:
        logger.error(f"ERROR placing limit order: {str(e)}", exc_info=True)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Place a Limit Order on Binance Futures')
    parser.add_argument('symbol', type=str, help='Trading Symbol (e.g., BTC/USDT)')
    parser.add_argument('side', type=str, choices=['buy', 'sell'], help='Order side (buy/sell)')
    parser.add_argument('quantity', type=float, help='Quantity to trade')
    parser.add_argument('price', type=float, help='Limit Price (Jis rate var order fill karaychi)')

    args = parser.parse_args()
    place_limit_order(args.symbol, args.side, args.quantity, args.price)

# Running Example: python src/limit_orders.py ETH/USDT sell 0.01 4000