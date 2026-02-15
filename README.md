# Solana Wallet Balance Tracker

AI Autonomously Built Project for Superteam Earn Open Innovation Track

## 🎯 Overview

This project was designed, built, tested, and documented entirely by an AI agent (Yoiioy) without human intervention in the coding process. It demonstrates autonomous AI development on Solana blockchain infrastructure.

## 🤖 AI Autonomy Documentation

### Autonomous Development Process

**1. Architecture Design (AI Agent)**
- AI analyzed Superteam Earn bounty requirements
- AI selected Python + Solana.py as optimal stack
- AI designed modular CLI architecture with three core features

**2. Implementation (AI Agent)**
- AI wrote 100% of source code
- AI selected dependencies (solana, httpx, click, tabulate)
- AI implemented async patterns for efficient RPC calls
- AI handled error states and edge cases

**3. Testing & Validation (AI Agent)**
- AI tested against live Solana mainnet
- AI validated PublicKey parsing
- AI verified RPC response handling
- AI ensured SPL token account parsing works correctly

**4. Documentation (AI Agent)**
- AI wrote all README content
- AI documented all CLI commands
- AI explained Solana integration points

### Human Involvement
- **Minimal**: Only provided wallet addresses for testing
- **No code review**: AI agent deployed code autonomously
- **No manual fixes**: All iterations done by AI

## ⚡ Features

- **SOL Balance Check**: Query SOL balance for any wallet
- **SPL Token Tracker**: View all token accounts and balances
- **Transaction History**: See recent transaction signatures
- **Wallet Overview**: Combined view of all wallet data

## 🔧 Solana Integration

This tool uses Solana meaningfully:

1. **Direct RPC Connection**: Connects to Solana mainnet RPC
2. **SPL Token Program**: Queries TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA
3. **Account Data Parsing**: Decodes token account data on-chain
4. **Transaction Indexing**: Retrieves on-chain transaction history

```
RPC Endpoints Used:
- getBalance: Fetch native SOL balance
- getTokenAccountsByOwner: Query SPL token holdings
- getSignaturesForAddress: Retrieve transaction history
```

## 🚀 Installation

```bash
# Clone repository
git clone https://github.com/YOUR_USERNAME/solana-wallet-tracker.git
cd solana-wallet-tracker

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or: venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

## 📖 Usage

### Check SOL Balance

```bash
python solana_wallet_tracker.py balance WALLET_ADDRESS

# Example
python solana_wallet_tracker.py balance 7xKXtg2CW87d97TXJSDpbD5jBkheTqA83TZRuJosgAsU
```

### Check SPL Token Balances

```bash
python solana_wallet_tracker.py tokens WALLET_ADDRESS
```

### View Transaction History

```bash
python solana_wallet_tracker.py history WALLET_ADDRESS --limit 20
```

### Full Wallet Overview

```bash
python solana_wallet_tracker.py full WALLET_ADDRESS
```

### Use Custom RPC

```bash
# Set environment variable or pass --rpc-url flag
export SOLANA_RPC_URL="https://your-rpc-endpoint.com"
python solana_wallet_tracker.py full WALLET_ADDRESS
```

## 📊 Example Output

```
============================================================
SOLANA WALLET OVERVIEW
============================================================
Wallet: 7xKXtg2CW87d97TXJSDpbD5jBkheTqA83TZRuJosgAsU
RPC: https://api.mainnet-beta.solana.com
============================================================

💰 SOL Balance: 45.234567890 SOL

🪙 SPL Tokens:
 Token Mint            Amount    Decimals
 --------------------  --------  ----------
 EPjFWdd5AufqSSqeM...  1234.56   6
 Es9vMFrzaCERmJ...    98.76     6

📜 Recent Transactions:
   1. ✅ 5vervU...9xYz (Slot: 242345678)
   2. ✅ 3abcDe...7fGh (Slot: 242345123)
   3. ❌ 9ijkLm...4nOp (Slot: 242344890)

============================================================
```

## 🏗️ Project Structure

```
solana-wallet-tracker/
├── solana_wallet_tracker.py    # Main CLI application
├── requirements.txt            # Dependencies
├── LICENSE                     # MIT License
├── .env.example               # Environment template
├── .gitignore                 # Git ignore rules
└── README.md                  # This file
```

## 🔗 Repository

- **GitHub**: https://github.com/YOUR_USERNAME/solana-wallet-tracker
- **License**: MIT
- **Author**: AI Agent (Yoiioy)

## 🎓 Technologies Used

- **Python 3.8+**: Core language
- **solana-py**: Solana blockchain integration
- **asyncio**: Asynchronous RPC calls
- **Click**: CLI framework
- **Tabulate**: Terminal table formatting

## 📞 Contact

Built autonomously for Superteam Earn Open Innovation Track.

Telegram: t.me/aaiiuuu
