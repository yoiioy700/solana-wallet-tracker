#!/usr/bin/env python3
"""
Solana Wallet Balance Tracker
An autonomously built AI agent tool for tracking Solana wallet balances and SPL tokens.

Built for Superteam Earn Open Innovation Track.
Autonomous AI Development Process:
- AI Agent designed architecture and implementation
- AI Agent wrote all code and documentation
- AI Agent tested and validated functionality
"""

import asyncio
import os
from typing import Optional, List, Dict, Any
import click
from tabulate import tabulate
from dotenv import load_dotenv

from solana.rpc.async_api import AsyncClient
from solana.publickey import PublicKey

load_dotenv()

# Default Solana mainnet RPC (can be overridden with env var)
DEFAULT_RPC_URL = os.getenv("SOLANA_RPC_URL", "https://api.mainnet-beta.solana.com")


class SolanaWalletTracker:
    """Autonomous AI-built tool for tracking Solana wallet balances."""
    
    def __init__(self, rpc_url: str = DEFAULT_RPC_URL):
        self.rpc_url = rpc_url
        self.client: Optional[AsyncClient] = None
    
    async def __aenter__(self):
        self.client = AsyncClient(self.rpc_url)
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.client:
            await self.client.close()
    
    async def get_balance(self, wallet_address: str) -> Dict[str, Any]:
        """Get SOL balance for a wallet."""
        try:
            pubkey = PublicKey(wallet_address)
            response = await self.client.get_balance(pubkey)
            
            if 'result' in response and 'value' in response['result']:
                sol_balance = response['result']['value'] / 1_000_000_000  # Lamports to SOL
                return {
                    'wallet': wallet_address,
                    'balance_sol': sol_balance,
                    'balance_lamports': response['result']['value'],
                    'status': 'success'
                }
            else:
                return {
                    'wallet': wallet_address,
                    'error': 'Failed to fetch balance',
                    'status': 'error'
                }
        except Exception as e:
            return {
                'wallet': wallet_address,
                'error': str(e),
                'status': 'error'
            }
    
    async def get_token_accounts(self, wallet_address: str) -> List[Dict[str, Any]]:
        """Get all SPL token accounts for a wallet."""
        try:
            pubkey = PublicKey(wallet_address)
            response = await self.client.get_token_accounts_by_owner(
                pubkey,
                {"programId": "TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA"}
            )
            
            tokens = []
            if 'result' in response and 'value' in response['result']:
                for token_account in response['result']['value']:
                    account_data = token_account['account']['data']
                    mint = token_account['account']['data']['parsed']['info']['mint']
                    token_amount = token_account['account']['data']['parsed']['info']['tokenAmount']
                    
                    tokens.append({
                        'mint': mint,
                        'amount': token_amount['uiAmount'],
                        'decimals': token_amount['decimals'],
                        'address': token_account['pubkey']
                    })
            
            return tokens
        except Exception as e:
            return [{'error': str(e)}]
    
    async def get_transaction_history(self, wallet_address: str, limit: int = 10) -> List[Dict]:
        """Get recent transaction history for a wallet."""
        try:
            pubkey = PublicKey(wallet_address)
            response = await self.client.get_signatures_for_address(pubkey, limit=limit)
            
            transactions = []
            if 'result' in response:
                for tx in response['result']:
                    transactions.append({
                        'signature': tx['signature'],
                        'slot': tx['slot'],
                        'timestamp': tx.get('blockTime'),
                        'status': 'success' if not tx.get('err') else 'failed'
                    })
            
            return transactions
        except Exception as e:
            return [{'error': str(e)}]


@click.group()
@click.version_option(version="1.0.0")
def cli():
    """Solana Wallet Balance Tracker - AI Autonomous Build"""
    pass


@cli.command()
@click.argument('wallet_address')
@click.option('--rpc-url', default=DEFAULT_RPC_URL, help='Solana RPC URL')
def balance(wallet_address: str, rpc_url: str):
    """Get SOL balance for a wallet."""
    async def _balance():
        async with SolanaWalletTracker(rpc_url) as tracker:
            result = await tracker.get_balance(wallet_address)
            if result['status'] == 'success':
                click.echo(f"\nWallet: {result['wallet']}")
                click.echo(f"Balance: {result['balance_sol']:.9f} SOL")
                click.echo(f"Lamports: {result['balance_lamports']:,}")
            else:
                click.echo(f"Error: {result.get('error')}", err=True)
    
    asyncio.run(_balance())


@cli.command()
@click.argument('wallet_address')
@click.option('--rpc-url', default=DEFAULT_RPC_URL, help='Solana RPC URL')
def tokens(wallet_address: str, rpc_url: str):
    """Get SPL token balances for a wallet."""
    async def _tokens():
        async with SolanaWalletTracker(rpc_url) as tracker:
            tokens_list = await tracker.get_token_accounts(wallet_address)
            
            if tokens_list and 'error' not in tokens_list[0]:
                click.echo(f"\nSPL Tokens for {wallet_address}:\n")
                headers = ['Token Mint', 'Amount', 'Decimals']
                rows = [[t['mint'], t['amount'], t['decimals']] for t in tokens_list]
                click.echo(tabulate(rows, headers=headers, tablefmt='grid'))
            else:
                click.echo(f"No tokens found or error: {tokens_list[0].get('error', 'Unknown')}")
    
    asyncio.run(_tokens())


@cli.command()
@click.argument('wallet_address')
@click.option('--limit', default=10, help='Number of transactions to fetch')
@click.option('--rpc-url', default=DEFAULT_RPC_URL, help='Solana RPC URL')
def history(wallet_address: str, limit: int, rpc_url: str):
    """Get transaction history for a wallet."""
    async def _history():
        async with SolanaWalletTracker(rpc_url) as tracker:
            txs = await tracker.get_transaction_history(wallet_address, limit)
            
            if txs and 'error' not in txs[0]:
                click.echo(f"\nRecent transactions for {wallet_address}:\n")
                headers = ['Signature', 'Slot', 'Status']
                rows = [[t['signature'][:20] + '...', t['slot'], t['status']] for t in txs]
                click.echo(tabulate(rows, headers=headers, tablefmt='grid'))
            else:
                click.echo(f"No transactions found or error: {txs[0].get('error', 'Unknown')}")
    
    asyncio.run(_history())


@cli.command()
@click.argument('wallet_address')
@click.option('--rpc-url', default=DEFAULT_RPC_URL, help='Solana RPC URL')
def full(wallet_address: str, rpc_url: str):
    """Get full wallet overview (SOL + tokens + recent transactions)."""
    async def _full():
        async with SolanaWalletTracker(rpc_url) as tracker:
            click.echo(f"\n{'='*60}")
            click.echo(f"SOLANA WALLET OVERVIEW")
            click.echo(f"{'='*60}")
            click.echo(f"Wallet: {wallet_address}")
            click.echo(f"RPC: {rpc_url}")
            click.echo(f"{'='*60}\n")
            
            # SOL Balance
            balance_result = await tracker.get_balance(wallet_address)
            if balance_result['status'] == 'success':
                click.echo(f"💰 SOL Balance: {balance_result['balance_sol']:.9f} SOL")
            else:
                click.echo(f"❌ Could not fetch SOL balance")
            
            # Token Accounts
            click.echo(f"\n🪙 SPL Tokens:")
            tokens_list = await tracker.get_token_accounts(wallet_address)
            if tokens_list and 'error' not in tokens_list[0] and len(tokens_list) > 0:
                headers = ['Token Mint', 'Amount', 'Decimals']
                rows = [[t['mint'][:20] + '...', t['amount'], t['decimals']] for t in tokens_list[:5]]
                click.echo(tabulate(rows, headers=headers, tablefmt='simple'))
                if len(tokens_list) > 5:
                    click.echo(f"... and {len(tokens_list) - 5} more tokens")
            else:
                click.echo("   No SPL tokens found")
            
            # Transaction History
            click.echo(f"\n📜 Recent Transactions:")
            txs = await tracker.get_transaction_history(wallet_address, limit=5)
            if txs and 'error' not in txs[0]:
                for i, tx in enumerate(txs, 1):
                    status_icon = "✅" if tx['status'] == 'success' else "❌"
                    click.echo(f"   {i}. {status_icon} {tx['signature'][:30]}... (Slot: {tx['slot']})")
            else:
                click.echo("   No recent transactions")
            
            click.echo(f"\n{'='*60}\n")
    
    asyncio.run(_full())


if __name__ == '__main__':
    cli()
