import click
from bot.orders import place_order

@click.command()
@click.option('--symbol', required=True, help='Trading pair symbol (e.g., BTCUSDT)')
@click.option('--side', type=click.Choice(['BUY', 'SELL'], case_sensitive=False), required=True, help='Order side (BUY or SELL)')
@click.option('--type', 'order_type', type=click.Choice(['MARKET', 'LIMIT'], case_sensitive=False), required=True, help='Order type (MARKET or LIMIT)')
@click.option('--quantity', type=float, required=True, help='Quantity to trade')
@click.option('--price', type=float, help='Price (strictly required for LIMIT orders)')
def main(symbol, side, order_type, quantity, price):
    """Simplified Trading Bot for Binance Futures Testnet."""
    
    # Validation: Ensure price is provided if it's a LIMIT order
    if order_type.upper() == 'LIMIT' and price is None:
        click.secho("Error: You must provide a --price for LIMIT orders.", fg="red", err=True)
        return

    # Print the clean output summary
    click.secho("\n--- Order Request Summary ---", fg="cyan")
    click.echo(f"Symbol:   {symbol.upper()}")
    click.echo(f"Side:     {side.upper()}")
    click.echo(f"Type:     {order_type.upper()}")
    click.echo(f"Quantity: {quantity}")
    if price:
        click.echo(f"Price:    {price}")
    click.echo("-----------------------------\n")

    click.echo("Sending request to Binance...")
    
    # Call the logic from bot/orders.py
    success, result = place_order(symbol, side, order_type, quantity, price)

    # Print the final success or failure message
    if success:
        click.secho("\n✅ Order Placed Successfully!", fg="green", bold=True)
        click.echo("--- Order Details ---")
        for key, value in result.items():
            click.echo(f"{key}: {value}")
        click.echo("---------------------\n")
    else:
        click.secho("\n❌ Order Failed!", fg="red", bold=True)
        click.echo(f"Reason: {result}\n")

if __name__ == '__main__':
    main()