import typer

from rich import print

from app.order import (
    place_market_order,
    place_limit_order,
    place_stop_market_order
)

from app.validators import (
    validate_side,
    validate_quantity
)

app = typer.Typer(
    help="Binance Futures Testnet Trading Bot"
)


@app.command()
def market(
    symbol: str,
    side: str,
    quantity: float
):

    try:

        side = validate_side(side)
        validate_quantity(quantity)

        print("\n[cyan]ORDER REQUEST[/cyan]")
        print(f"Symbol: {symbol}")
        print(f"Side: {side}")
        print(f"Quantity: {quantity}")

        response = place_market_order(
            symbol=symbol.upper(),
            side=side,
            quantity=quantity
        )

        print(
            "\n[green]MARKET ORDER SUCCESS[/green]"
        )

        display_response(response)

    except Exception as e:

        print(
            f"[red]ERROR:[/red] {e}"
        )


@app.command()
def limit(
    symbol: str,
    side: str,
    quantity: float,
    price: float
):

    try:

        side = validate_side(side)
        validate_quantity(quantity)

        response = place_limit_order(
            symbol=symbol.upper(),
            side=side,
            quantity=quantity,
            price=price
        )

        print(
            "\n[green]LIMIT ORDER SUCCESS[/green]"
        )

        display_response(response)

    except Exception as e:

        print(
            f"[red]ERROR:[/red] {e}"
        )


@app.command()
def stop(
    symbol: str,
    side: str,
    quantity: float,
    stop_price: float
):

    try:

        side = validate_side(side)
        validate_quantity(quantity)

        response = place_stop_market_order(
            symbol=symbol.upper(),
            side=side,
            quantity=quantity,
            stop_price=stop_price
        )

        print(
            "\n[green]STOP ORDER SUCCESS[/green]"
        )

        display_response(response)

    except Exception as e:

        print(
            f"[red]ERROR:[/red] {e}"
        )


def display_response(response):

    print("\n[yellow]ORDER RESPONSE[/yellow]")

    print(
        f"Order ID: "
        f"{response.get('orderId')}"
    )

    print(
        f"Status: "
        f"{response.get('status')}"
    )

    print(
        f"Executed Qty: "
        f"{response.get('executedQty')}"
    )

    if "avgPrice" in response:

        print(
            f"Average Price: "
            f"{response.get('avgPrice')}"
        )


if __name__ == "__main__":
    app()