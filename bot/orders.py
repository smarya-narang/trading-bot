from binance.exceptions import BinanceAPIException, BinanceOrderException
from bot.client import get_binance_client
from bot.logging_config import setup_logger

logger = setup_logger()

def place_order(symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    try:
        client = get_binance_client()
        logger.info(f"Preparing {order_type} {side} order for {quantity} of {symbol.upper()}")
        
        # Base parameters required for all orders
        params = {
            'symbol': symbol.upper(),
            'side': side.upper(),
            'type': order_type.upper(),
            'quantity': quantity,
        }

        # LIMIT orders strictly require a price and a 'Time in Force' parameter
        if order_type.upper() == 'LIMIT':
            if not price:
                raise ValueError("A price must be provided for LIMIT orders.")
            params['price'] = price
            params['timeInForce'] = 'GTC'  # Good Till Cancelled

        # Log the exact payload being sent to Binance
        logger.info(f"Sending API Request: {params}")
        
        # Execute the order on the Futures Testnet
        response = client.futures_create_order(**params)
        
        logger.info(f"API Response Success: {response}")
        
        # Extract the specific details requested in the assignment
        order_details = {
            "orderId": response.get("orderId"),
            "status": response.get("status"),
            "executedQty": response.get("executedQty"),
            "avgPrice": response.get("avgPrice", "0.0") 
        }
        
        return True, order_details

    except BinanceAPIException as e:
        logger.error(f"Binance API Error: Status {e.status_code} - {e.message}")
        return False, e.message
    except BinanceOrderException as e:
        logger.error(f"Binance Order Error: Status {e.status_code} - {e.message}")
        return False, e.message
    except Exception as e:
        logger.error(f"Unexpected System Error: {str(e)}")
        return False, str(e)