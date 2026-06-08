import argparse
from bot.client import BinanceFuturesClient
from bot.orders import place_order

def main():
    parser = argparse.ArgumentParser(description="Trading Bot CLI")
    parser.add_argument("--symbol", required=True, help="Trading pair (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", default="MARKET", help="Order type")
    parser.add_argument("--quantity", required=True, type=float, help="Quantity to trade")
    
    args = parser.parse_args()
    
    # Initialize connection
    bot_client = BinanceFuturesClient().get_client()
    
    # Place the order
    place_order(bot_client, args.symbol, args.side, args.type, args.quantity)

if __name__ == "__main__":
    main()