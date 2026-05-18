import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from typing import Optional

from bot.validators import validate_symbol, validate_side, validate_order_type, validate_quantity, validate_price
from bot.orders import place_order

app = typer.Typer(help="Binance Futures Testnet Trading Bot CLI")
console = Console()

@app.command()
def order(
    symbol: str = typer.Argument(..., help="Trading symbol (e.g., BTCUSDT)"),
    side: str = typer.Argument(..., help="Order side: BUY or SELL"),
    order_type: str = typer.Argument(..., help="Order type: MARKET, LIMIT, STOP_MARKET, STOP"),
    quantity: float = typer.Argument(..., help="Quantity to trade"),
    price: Optional[float] = typer.Option(None, "--price", "-p", help="Price (Required for LIMIT/STOP)"),
    stop_price: Optional[float] = typer.Option(None, "--stop-price", "-sp", help="Stop Price (Optional for STOP/STOP_MARKET)")
):
    """
    Place a new order on Binance Futures Testnet.
    """
    try:
        # Validation
        v_symbol = validate_symbol(symbol)
        v_side = validate_side(side)
        v_type = validate_order_type(order_type)
        v_quantity = validate_quantity(quantity)
        v_price = validate_price(price, v_type)

        console.print(Panel.fit(
            f"[bold cyan]Order Request Summary[/bold cyan]\n"
            f"Symbol:   [bold]{v_symbol}[/bold]\n"
            f"Side:     [bold]{v_side}[/bold]\n"
            f"Type:     [bold]{v_type}[/bold]\n"
            f"Quantity: [bold]{v_quantity}[/bold]\n"
            f"Price:    [bold]{v_price if v_price else 'N/A'}[/bold]",
            title="Processing..."
        ))

        # Place Order
        response = place_order(
            symbol=v_symbol,
            side=v_side,
            order_type=v_type,
            quantity=v_quantity,
            price=v_price,
            stop_price=stop_price
        )

        # Output Details
        table = Table(title="Order Response Details", show_header=True, header_style="bold magenta")
        table.add_column("Field", style="dim", width=20)
        table.add_column("Value")

        table.add_row("Order ID", str(response.get('orderId', 'N/A')))
        table.add_row("Status", str(response.get('status', 'N/A')))
        table.add_row("Executed Qty", str(response.get('executedQty', 'N/A')))
        table.add_row("Avg Price", str(response.get('avgPrice', 'N/A')))

        console.print(table)
        console.print("[bold green]Order placed successfully![/bold green]")

    except ValueError as ve:
        console.print(f"[bold red]Validation Error:[/bold red] {ve}")
    except Exception as e:
        console.print(f"[bold red]Execution Error:[/bold red] {e}")
        console.print("[dim]Check trading_bot.log for detailed error logs.[/dim]")

if __name__ == "__main__":
    app()
