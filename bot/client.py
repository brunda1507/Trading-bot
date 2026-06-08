from binance.client import Client
import os

class BinanceFuturesClient:
    def __init__(self):
        # We use environment variables to keep your keys safe
        api_key = os.getenv("BINANCE_API_KEY", "YOUR_TESTNET_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET", "YOUR_TESTNET_API_SECRET")
        
        # Connect to the Testnet
        self.client = Client(api_key, api_secret, testnet=True)
        self.client.API_URL = 'https://testnet.binancefuture.com'

    def get_client(self):
        return self.client