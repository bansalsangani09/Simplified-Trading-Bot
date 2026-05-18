import os
from binance.client import Client
from dotenv import load_dotenv
from bot.logging_config import logger

def get_binance_client() -> Client:
    """
    Initializes and returns the Binance Client configured for the testnet.
    """
    load_dotenv()
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_SECRET_KEY")

    if not api_key or not api_secret:
        logger.error("Binance API keys not found in environment variables.")
        raise ValueError("BINANCE_API_KEY and BINANCE_SECRET_KEY must be set in .env")

    logger.debug("Initializing Binance Client (Testnet)")
    client = Client(api_key, api_secret, testnet=True)
    return client
