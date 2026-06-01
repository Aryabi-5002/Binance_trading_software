from binance.exceptions import (
    BinanceAPIException,
    BinanceRequestException
)

from app.client import client
from app.logger import (
    market_logger,
    limit_logger
)


def place_market_order(
        symbol,
        side,
        quantity):

    try:

        market_logger.info(
            f"""
MARKET REQUEST
Symbol={symbol}
Side={side}
Quantity={quantity}
"""
        )

        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        market_logger.info(
            f"""
MARKET RESPONSE
OrderId={response.get('orderId')}
Status={response.get('status')}
ExecutedQty={response.get('executedQty')}
AvgPrice={response.get('avgPrice')}
"""
        )

        return response

    except (
        BinanceAPIException,
        BinanceRequestException
    ) as e:

        market_logger.error(
            f"MARKET ORDER ERROR: {str(e)}"
        )
        raise


def place_limit_order(
        symbol,
        side,
        quantity,
        price):

    try:

        limit_logger.info(
            f"""
LIMIT REQUEST
Symbol={symbol}
Side={side}
Quantity={quantity}
Price={price}
"""
        )

        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )

        limit_logger.info(
            f"""
LIMIT RESPONSE
OrderId={response.get('orderId')}
Status={response.get('status')}
ExecutedQty={response.get('executedQty')}
Price={price}
"""
        )

        return response

    except (
        BinanceAPIException,
        BinanceRequestException
    ) as e:

        logger.error(
            f"LIMIT ORDER ERROR: {str(e)}"
        )
        raise


def place_stop_market_order(
        symbol,
        side,
        quantity,
        stop_price):

    try:

        logger.info(
            f"""
STOP MARKET REQUEST
Symbol={symbol}
Side={side}
Quantity={quantity}
StopPrice={stop_price}
"""
        )

        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="STOP_MARKET",
            stopPrice=stop_price,
            quantity=quantity
        )

        logger.info(
            f"""
STOP MARKET RESPONSE
OrderId={response.get('orderId')}
Status={response.get('status')}
ExecutedQty={response.get('executedQty')}
"""
        )

        return response

    except (
        BinanceAPIException,
        BinanceRequestException
    ) as e:

        limit_logger.error(
            f"STOP MARKET ERROR: {str(e)}"
        )
        raise