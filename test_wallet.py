#!/usr/bin/env python3
"""
Test script for Solana Wallet Tracker
Tests against live Solana mainnet
"""

import asyncio
import sys
from solana_wallet_tracker import SolanaWalletTracker

# Test wallet (Solana Foundation treasury - public knowledge)
TEST_WALLET = "7xKXtg2CW87d97TXJSDpbD5jBkheTqA83TZRuJosgAsU"


async def run_tests():
    """Run basic functionality tests."""
    print("🧪 Testing Solana Wallet Tracker\n")
    
    async with SolanaWalletTracker() as tracker:
        # Test 1: Balance fetch
        print("Test 1: Fetching SOL balance...")
        balance = await tracker.get_balance(TEST_WALLET)
        if balance['status'] == 'success':
            print(f"  ✅ Balance: {balance['balance_sol']:.4f} SOL")
        else:
            print(f"  ❌ Error: {balance.get('error')}")
            return False
        
        # Test 2: Token accounts
        print("\nTest 2: Fetching SPL token accounts...")
        tokens = await tracker.get_token_accounts(TEST_WALLET)
        if len(tokens) > 0 and 'error' not in tokens[0]:
            print(f"  ✅ Found {len(tokens)} token account(s)")
            for token in tokens[:3]:  # Show first 3
                print(f"     - {token['mint'][:20]}...: {token['amount']}")
        else:
            print(f"  ℹ️ No tokens found (or error: {tokens[0].get('error', 'Unknown')})")
        
        # Test 3: Transaction history
        print("\nTest 3: Fetching transaction history...")
        txs = await tracker.get_transaction_history(TEST_WALLET, limit=5)
        if len(txs) > 0 and 'error' not in txs[0]:
            print(f"  ✅ Found {len(txs)} transaction(s)")
            for tx in txs[:3]:
                icon = "✅" if tx['status'] == 'success' else "❌"
                print(f"     {icon} {tx['signature'][:30]}...")
        else:
            print(f"  ❌ Error: {txs[0].get('error', 'Unknown')}")
            return False
    
    print("\n✅ All tests completed successfully!")
    return True


if __name__ == '__main__':
    try:
        success = asyncio.run(run_tests())
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        sys.exit(1)
