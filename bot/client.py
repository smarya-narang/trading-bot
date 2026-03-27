import os
from binance.client import Client
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()

def get_binance_client():
    api_key = os.getenv("BINANCE_TESTNET_API_KEY")
    api_secret = os.getenv("BINANCE_TESTNET_SECRET_KEY")

    if not api_key or not api_secret:
        raise ValueError("API keys not found. Please check your .env file.")

    # Initialize the client with testnet enabled
    client = Client(api_key, api_secret, testnet=True)
    
    return client

if __name__ == "__main__":
    try:
        client = get_binance_client()
        # Ping the futures testnet to verify connection
        client.futures_ping()
        print("Successfully connected to Binance Futures Testnet!")
    except Exception as e:
        print(f"Connection failed: {e}")