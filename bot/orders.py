from binance.exceptions import BinanceAPIException, BinanceRequestException
from bot.client import get_binance_client
from bot.logging_config import logger
from typing import Optional

def place_order(symbol: str, side: str, order_type: str, quantity: float, price: Optional[float] = None, stop_price: Optional[float] = None) -> dict:
    """
    Places an order on Binance Futures Testnet.
    """
    client = get_binance_client()
    
    order_params = {
        'symbol': symbol,
        'side': side,
        'type': order_type,
        'quantity': quantity
    }
    
    if order_type in ['LIMIT', 'STOP']:
        order_params['price'] = price
        order_params['timeInForce'] = 'GTC'  # Good Till Cancelled
        
    if order_type in ['STOP', 'STOP_MARKET']:
        if stop_price is None:
            stop_price = price  # Default to price if stop_price isn't explicitly provided but required
        order_params['stopPrice'] = stop_price

    logger.info(f"Attempting to place {order_type} order: {order_params}")

    try:
        response = client.futures_create_order(**order_params)
        logger.info(f"Order successfully placed. Order ID: {response.get('orderId')}")
        logger.debug(f"Full response: {response}")
        return response
        
    except BinanceAPIException as e:
        logger.error(f"Binance API Exception occurred: Status Code: {e.status_code}, Message: {e.message}")
        raise
    except BinanceRequestException as e:
        logger.error(f"Binance Request Exception occurred: {e}")
        raise
    except Exception as e:
        logger.error(f"An unexpected error occurred: {e}")
        raise
