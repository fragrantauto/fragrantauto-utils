# fragrantauto-utils

`fragrantauto-utils` is a high-performance Python toolkit designed for automated crypto trading and decentralized finance (DeFi) data processing. It provides robust abstractions for interacting with EVM-compatible chains and optimizing order execution logic.

### Features

*   **Async Web3 Interface:** Built-in connection pooling and robust retry logic for `web3.py` to ensure zero-downtime interaction with RPC nodes.
*   **Gas Optimization Engine:** Automated Gwei estimation and dynamic transaction replacement (RBF) for optimal gas pricing during network congestion.
*   **On-chain Data Aggregator:** Streamlined utilities to batch fetch ERC-20 token balances, liquidity pool reserves, and historical event logs.
*   **Secure Key Management:** Environment-based wallet orchestration with encrypted local storage support for sensitive private key handling.

### Installation

Ensure you have Python 3.10+ installed. Install the package via pip:

```bash
pip install fragrantauto-utils
```

For local development or custom middleware support:

```bash
git clone https://github.com/Developer/fragrantauto-utils.git
cd fragrantauto-utils
poetry install
```

### Usage Example

```python
from fragrantauto_utils import ChainClient, GasManager

# Initialize client for Mainnet
client = ChainClient(rpc_url="https://eth.llamarpc.com")

# Estimate optimal gas for a swap
gas_manager = GasManager(client)
priority_fee = gas_manager.get_optimized_fee()

print(f"Recommended Priority Fee: {priority_fee} Gwei")

# Execute a contract interaction
tx_hash = client.send_transaction(
    to="0x...",
    value=1000000000000000,
    gas_price=priority_fee
)
print(f"Transaction submitted: {tx_hash}")
```

### License

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.