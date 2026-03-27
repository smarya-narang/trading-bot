# Binance Futures Testnet Trading Bot

A simplified, command-line trading bot built in Python that executes Market and Limit orders on the Binance Futures Testnet (USDT-M).

This project was developed with a focus on clean architecture, robust error handling, and comprehensive logging, utilizing the python-binance wrapper for API interactions and click for a user-friendly CLI experience.

## 📁 Project Structure

The codebase is modularized to separate API connection, trading logic, and user interface:
```text
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py          # Handles secure initialization of the Binance Testnet client
│   ├── orders.py          # Core trading logic, payload formatting, and API error handling
│   └── logging_config.py  # Dual-handler logging (Console + File)
├── cli.py                 # Click-based Command Line Interface and input validation
├── .env                   # Local environment variables (NOT committed to version control)
├── requirements.txt       # Project dependencies
├── trading_bot.log        # Automatically generated log file tracking requests/responses
└── README.md              # Project documentation


⚙️ Prerequisites

Python: 3.8 or higher.

Binance Testnet Account: You must have an active account on the Binance Futures Testnet.

API Credentials: Generate an API Key and Secret Key from the testnet dashboard.

🚀 Setup Steps

1. Clone the repository (or extract the zip folder)

git clone <your-repository-url>
cd trading_bot


2. Create and activate a virtual environment

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate

# On Windows
python -m venv venv
venv\Scripts\activate


3. Install dependencies

pip install -r requirements.txt


4. Configure Environment Variables
Create a file named .env in the root directory of the project and add your testnet credentials:

BINANCE_TESTNET_API_KEY=your_api_key_here
BINANCE_TESTNET_SECRET_KEY=your_secret_key_here


(Note: A .gitignore file should be used to ensure .env is never uploaded to version control.)

💻 How to Run Examples

The bot is operated entirely via the command line using cli.py.

Required Arguments:

1. --symbol: The trading pair (e.g., BTCUSDT)

2. --side: BUY or SELL

3. --type: MARKET or LIMIT

4. --quantity: Amount to trade

5. --price: Strictly required if --type is set to LIMIT.

Example 1: Placing a MARKET Order

This command buys 0.01 BTC at the current market price.

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01


Example 2: Placing a LIMIT Order

This command places a limit order to buy 0.01 BTC at $60,000.

python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.01 --price 60000


📝 Assumptions Made During Development

1. Testnet Exclusive: The client is strictly hardcoded to route to testnet=True via the python-binance library. It will not execute trades on the live Binance exchange.

2. USDT-M Contracts: The bot is designed assuming standard USDT-Margined perpetual contracts (e.g., BTCUSDT).

3. Time In Force: All Limit orders default to a TimeInForce of GTC (Good Till Cancelled).

4. Environment Security: It is assumed that API keys will be securely managed locally via the .env file and python-dotenv rather than being passed as command-line arguments.

📊 Logging

1. All execution attempts are recorded. The logging_config.py module captures:

2. Prepared order details

3. Raw API request payloads sent to Binance

4. Raw API responses (Order ID, Status, Executed Qty, Average Price)

5. Network and API exceptions

Logs are output to the terminal in real-time and concurrently appended to trading_bot.log in the root directory.


## 💻 How to Run

As a bonus feature, this bot includes an **Enhanced CLI UX** featuring interactive menus, prompt validation, and color-coded terminal outputs using the `questionary` and `rich` libraries.

Simply run the script to launch the interactive interface:
```bash
python cli.py