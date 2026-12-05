# fragrantauto-utils

A robust Python toolkit designed to streamline automated crypto-trading workflows and on-chain data retrieval. This library provides high-performance abstractions for interacting with major exchange APIs and monitoring smart contract events.

## Features

*   **Exchange Aggregator:** Unified interface for spot and futures trading across Binance, OKX, and Bybit with built-in rate-limit handling.
*   **On-Chain Oracle Hooks:** Lightweight asynchronous listeners for tracking contract events and wallet balances via Web3.py.
*   **Execution Safety Layer:** Integrated slip-protection logic and automated order-validation schemas to prevent fat-finger execution errors.
*   **Log-to-Discord:** Seamless logging utilities to stream critical trade alerts or liquidation warnings directly to private Discord channels.

## Installation

Ensure you have Python 3.9+ installed. Install the package directly via pip:

```bash
pip install fragrantauto-utils
```

For developers requiring the latest cutting-edge patches, clone the repository:

```bash
git clone https://github.com/Developer/fragrantauto-utils.git
cd fragrantauto-utils
pip install -r requirements.txt
```

## Basic Usage

The following example demonstrates how to initialize the exchange client and execute a market order:

```python
from fragrantauto.client import AutoExchange

# Initialize with your API keys
client = AutoExchange(api_key='YOUR_KEY', api_secret='YOUR_SECRET', exchange='binance')

# Execute a buy order for 0.05 BTC
order = client.create_market_order(
    symbol='BTC/USDT',
    side='buy',
    amount=0.05
)

print(f"Order executed successfully: {order['id']}")
```

## License

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Distributed under the MIT License. See `LICENSE` for more information.