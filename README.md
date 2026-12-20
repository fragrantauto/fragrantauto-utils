# fragrantauto-utils
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A high-performance Python toolkit designed for automated interactions with EVM-compatible blockchains and decentralized finance protocols. It provides developers with the essential building blocks for execution optimization, gas management, and wallet orchestration in competitive crypto environments.

### Key Features
*   **Asynchronous Execution:** Built on top of `web3.py` and `aiohttp` for non-blocking transaction broadcasting and real-time event monitoring.
*   **Smart Gas Strategy:** Real-time EIP-1559 gas price modeling that balances inclusion speed with cost efficiency during high network congestion.
*   **DEX Aggregator Utilities:** Simplified interfaces for multi-hop pathfinding and price impact calculation across Uniswap V3 and legacy V2 forks.
*   **Atomic Transaction Batching:** Support for multicall contracts to reduce gas overhead and ensure state consistency during complex arbitrage sequences.

### Installation

Install the package via pip:

```bash
pip install fragrantauto-utils
```

### Quick Start

Execute a token swap with optimized gas parameters using the following pattern:

```python
import asyncio
from fragrantauto_utils import DexClient, WalletManager

async def run_swap():
    # Initialize the client
    client = DexClient(rpc_url="https://eth-mainnet.example.com")
    wallet = WalletManager(private_key="0x...")
    
    # Execute a swap on Uniswap V3
    tx_receipt = await client.swap_tokens(
        account=wallet,
        token_in="0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2",  # WETH
        token_out="0xdAC17F958D2ee523a2206206994597C13D831ec7", # USDT
        amount