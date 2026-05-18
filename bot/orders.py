from bot.client import get_client
from bot.logging_config import logger

client = get_client()

def place_order(
    symbol,
    side,
    order_type,
    quantity,
    price=None
):

    try:

        order_type = order_type.upper()

        payload = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "quantity": float(quantity)
        }

        if order_type == "MARKET":

            payload["type"] = "MARKET"

        elif order_type == "LIMIT":

            payload["type"] = "LIMIT"
            payload["price"] = float(price)
            payload["timeInForce"] = "GTC"

        logger.info(f"Request: {payload}")

        response = client.futures_create_order(
            **payload
        )

        logger.info(f"Response: {response}")

        return response

    except Exception as e:

        logger.error(f"Error: {str(e)}")
        raise