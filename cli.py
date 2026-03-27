import click
import questionary
from rich.console import Console
from rich.table import Table
from bot.orders import place_order

# Initialize Rich console for beautiful output
console = Console()

def validate_number(text):
    """Ensure the user inputs a valid positive number."""
    try:
        val = float(text)
        if val <= 0:
            return "Value must be greater than 0."
        return True
    except ValueError:
        return "Please enter a valid numeric value."

@click.command()
def main():
    """Interactive Binance Futures Trading Bot"""
    
    # Clear the terminal and print a nice header
    console.clear()
    console.print("\n[bold cyan]🚀 Welcome to the Binance Futures Trading Bot[/bold cyan]\n")

    # Interactive Prompts using Questionary
    symbol = questionary.text(
        "Enter trading pair symbol:", 
        default="BTCUSDT",
        validate=lambda text: len(text) > 3 or "Symbol is too short."
    ).ask().upper()

    side = questionary.select(
        "Select Order Side:",
        choices=["BUY", "SELL"]
    ).ask()

    order_type = questionary.select(
        "Select Order Type:",
        choices=["MARKET", "LIMIT"]
    ).ask()

    quantity = float(questionary.text(
        "Enter quantity to trade:",
        validate=validate_number
    ).ask())

    # Only ask for price if it's a LIMIT order
    price = None
    if order_type == 'LIMIT':
        price = float(questionary.text(
            f"Enter LIMIT price for {symbol}:",
            validate=validate_number
        ).ask())

    # Build a beautiful summary table using Rich
    console.print("\n")
    table = Table(title="📋 Order Request Summary", title_style="bold magenta")
    table.add_column("Parameter", style="cyan", justify="right")
    table.add_column("Value", style="green", justify="left")

    table.add_row("Symbol", symbol)
    table.add_row("Side", side)
    table.add_row("Type", order_type)
    table.add_row("Quantity", str(quantity))
    if price:
        table.add_row("Price", str(price))

    console.print(table)
    console.print("\n")

    # Final Confirmation Prompt
    confirm = questionary.confirm("Do you want to execute this order on the Testnet?").ask()

    if not confirm:
        console.print("[bold red]❌ Order cancelled by user.[/bold red]\n")
        return

    console.print("[bold yellow]⏳ Sending request to Binance...[/bold yellow]")
    
    # Execute the order logic
    success, result = place_order(symbol, side, order_type, quantity, price)

    # Print the final success or failure message
    if success:
        console.print("\n[bold green]✅ Order Placed Successfully![/bold green]")
        
        # Display details in a clean way
        details_table = Table(show_header=False, box=None)
        details_table.add_column("Key", style="cyan")
        details_table.add_column("Value", style="white")
        for key, value in result.items():
            details_table.add_row(f"{key}:", str(value))
        console.print(details_table)
        console.print("\n")
    else:
        console.print(f"\n[bold red]❌ Order Failed![/bold red]")
        console.print(f"[white]Reason:[/white] {result}\n")

if __name__ == '__main__':
    main()