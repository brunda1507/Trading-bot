from bot.logging_config import setup_logging

logger = setup_logging()

def place_order(client, symbol, side, order_type, quantity):
    try:
        logger.info(f"Placing {side} order for {symbol}: {quantity}")
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type=order_type,
            quantity=quantity
        )
        logger.info(f"Order successful: {order}")
        return order
    except Exception as e:
        logger.error(f"Order failed: {e}")
        return None