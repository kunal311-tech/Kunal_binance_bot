# [your_name]_binance_bot/src/utils.py
import ccxt
import logging
import os
from dotenv import load_dotenv

# Load API keys from .env file
load_dotenv()

# --- 1. Logging Setup (bot.log sathi) ---
def setup_logger():
    # Logging configuration set kara. bot.log madhye time, level aani message save karel.
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler("bot.log"), # Log file
            logging.StreamHandler()         # Console output
        ]
    )
    return logging.getLogger()

logger = setup_logger()

# --- 2. Binance Connection (ccxt) ---
def get_binance_client():
    try:
        api_key = os.getenv('BINANCE_API_KEY')
        secret = os.getenv('BINANCE_SECRET')

        if not api_key or not secret:
            # Jar keys naslya tar error log kara
            raise ValueError("API Keys not found in .env file")

        # Binance Futures USDT-M connection. 'binanceusdm' use kara.
        exchange = ccxt.binanceusdm({
            'apiKey': api_key,
            'secret': secret,
            'enableRateLimit': True,
        })
        exchange.load_markets() # Markets data load kara
        return exchange
    except Exception as e:
        logger.error(f"Failed to connect to Binance: {e}", exc_info=True)
        return None

# --- 3. Input Validation (Input Parikshan) ---
def validate_inputs(symbol, quantity, price=None):
    # Quantity aani Price positive asavi
    if quantity <= 0:
        logger.error(f"Validation Error: Quantity must be positive ({quantity})")
        return False
    if price is not None and price <= 0:
        logger.error(f"Validation Error: Price must be positive ({price})")
        return False
    return True
