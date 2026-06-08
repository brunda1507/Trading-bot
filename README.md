<<<<<<< HEAD
# Trading Bot
A modular Python-based trading bot built for the Binance Futures Testnet, designed for automated trade execution with structured logging.

## Features
- **Modular Architecture:** Separate components for client connectivity, order management, and input validation.
- **Robust Logging:** Real-time tracking of bot activity for debugging and transparency.
- **Secure Configuration:** Designed to use environment variables for sensitive API keys.

## Setup Instructions
1. Clone the repository and navigate to the project root.
2. Create a virtual environment: `python -m venv venv`
3. Activate the environment:
   - Windows: `.\venv\Scripts\activate`
   - Linux/Mac: `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`

## How to Run
Execute trade commands via the CLI:
`python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001`

*Note: Please configure your `BINANCE_API_KEY` and `BINANCE_API_SECRET` environment variables before running.*
=======
# Trading-bot
A modular Python-based automated trading bot designed for Binance Futures Testnet, featuring secure API integration, robust error logging, and a CLI-based execution interface.
>>>>>>> f76ae402e7e8f391cfc70090bf0eedd9c9cfe677
