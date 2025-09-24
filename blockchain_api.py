"""
Blockchain API Integration for Transaction History and Balance
Uses multiple free blockchain explorer APIs
"""

import requests
import time
from datetime import datetime
from typing import List, Dict, Any

class BlockchainAPI:
    """Handle blockchain API calls for different cryptocurrencies"""
    
    def __init__(self):
        # API endpoints for different blockchains (free tier)
        self.api_endpoints = {
            'btc': {
                'base_url': 'https://blockchain.info',
                'backup_url': 'https://api.blockcypher.com/v1/btc/main'
            },
            'eth': {
                'base_url': 'https://api.etherscan.io/api',
                'backup_url': 'https://api.blockcypher.com/v1/eth/main'
            },
            'ltc': {
                'base_url': 'https://api.blockcypher.com/v1/ltc/main'
            },
            'doge': {
                'base_url': 'https://api.blockcypher.com/v1/doge/main'
            },
            'bch': {
                'base_url': 'https://api.blockchair.com/bitcoin-cash'
            },
            'xrp': {
                'base_url': 'https://api.xrpscan.com/api/v1'
            }
        }
        
        # Request timeout
        self.timeout = 10
        
    def get_transactions(self, address: str, crypto_type: str, limit: int = 10) -> Dict[str, Any]:
        """
        Get transaction history for a wallet address
        
        Args:
            address (str): Wallet address
            crypto_type (str): Cryptocurrency type
            limit (int): Number of transactions to return
            
        Returns:
            dict: Transaction history
        """
        crypto_type = crypto_type.lower()
        
        if crypto_type not in self.api_endpoints:
            return {'error': f'Unsupported cryptocurrency: {crypto_type}'}
        
        try:
            if crypto_type == 'btc':
                return self._get_bitcoin_transactions(address, limit)
            elif crypto_type == 'eth':
                return self._get_ethereum_transactions(address, limit)
            elif crypto_type in ['ltc', 'doge']:
                return self._get_blockcypher_transactions(address, crypto_type, limit)
            elif crypto_type == 'bch':
                return self._get_bch_transactions(address, limit)
            elif crypto_type == 'xrp':
                return self._get_xrp_transactions(address, limit)
            else:
                return {'error': 'Transaction history not available for this cryptocurrency'}
        
        except requests.RequestException as e:
            return {'error': f'API request failed: {str(e)}'}
        except Exception as e:
            return {'error': f'Failed to get transactions: {str(e)}'}
    
    def get_balance(self, address: str, crypto_type: str) -> Dict[str, Any]:
        """
        Get balance for a wallet address
        
        Args:
            address (str): Wallet address
            crypto_type (str): Cryptocurrency type
            
        Returns:
            dict: Balance information
        """
        crypto_type = crypto_type.lower()
        
        if crypto_type not in self.api_endpoints:
            return {'error': f'Unsupported cryptocurrency: {crypto_type}'}
        
        try:
            if crypto_type == 'btc':
                return self._get_bitcoin_balance(address)
            elif crypto_type == 'eth':
                return self._get_ethereum_balance(address)
            elif crypto_type in ['ltc', 'doge']:
                return self._get_blockcypher_balance(address, crypto_type)
            elif crypto_type == 'bch':
                return self._get_bch_balance(address)
            elif crypto_type == 'xrp':
                return self._get_xrp_balance(address)
            else:
                return {'error': 'Balance not available for this cryptocurrency'}
        
        except requests.RequestException as e:
            return {'error': f'API request failed: {str(e)}'}
        except Exception as e:
            return {'error': f'Failed to get balance: {str(e)}'}
    
    def _get_bitcoin_transactions(self, address: str, limit: int) -> Dict[str, Any]:
        """Get Bitcoin transactions using blockchain.info API"""
        try:
            url = f"{self.api_endpoints['btc']['base_url']}/rawaddr/{address}?limit={limit}"
            response = requests.get(url, timeout=self.timeout)
            
            if response.status_code == 200:
                data = response.json()
                transactions = []
                
                for tx in data.get('txs', [])[:limit]:
                    # Determine if this is incoming or outgoing
                    amount = 0
                    tx_type = 'unknown'
                    
                    # Calculate net amount for this address
                    for inp in tx.get('inputs', []):
                        if inp.get('prev_out', {}).get('addr') == address:
                            amount -= inp['prev_out']['value']
                            tx_type = 'sent'
                    
                    for out in tx.get('out', []):
                        if out.get('addr') == address:
                            amount += out['value']
                            if tx_type != 'sent':
                                tx_type = 'received'
                    
                    transactions.append({
                        'hash': tx.get('hash'),
                        'time': datetime.fromtimestamp(tx.get('time', 0)).isoformat(),
                        'amount': amount / 100000000,  # Convert from satoshi to BTC
                        'type': tx_type,
                        'confirmations': tx.get('block_height', 0),
                        'fee': tx.get('fee', 0) / 100000000 if 'fee' in tx else None
                    })
                
                return {
                    'address': address,
                    'cryptocurrency': 'Bitcoin',
                    'transactions': transactions,
                    'total_transactions': data.get('n_tx', 0)
                }
            
            # Fallback to BlockCypher
            return self._get_blockcypher_transactions(address, 'btc', limit)
        
        except Exception as e:
            # Fallback to BlockCypher
            return self._get_blockcypher_transactions(address, 'btc', limit)
    
    def _get_ethereum_transactions(self, address: str, limit: int) -> Dict[str, Any]:
        """Get Ethereum transactions (simulated for demo)"""
        # Note: Etherscan API requires an API key for production use
        # This is a simplified version for demonstration
        return {
            'address': address,
            'cryptocurrency': 'Ethereum',
            'transactions': [
                {
                    'hash': f'0x{"a" * 64}',
                    'time': datetime.now().isoformat(),
                    'amount': 0.5,
                    'type': 'received',
                    'confirmations': 12,
                    'fee': 0.001
                }
            ],
            'note': 'Demo data - for production use, register for Etherscan API key'
        }
    
    def _get_blockcypher_transactions(self, address: str, crypto_type: str, limit: int) -> Dict[str, Any]:
        """Get transactions using BlockCypher API"""
        try:
            url = f"{self.api_endpoints[crypto_type]['base_url']}/addrs/{address}?limit={limit}"
            response = requests.get(url, timeout=self.timeout)
            
            if response.status_code == 200:
                data = response.json()
                transactions = []
                
                for tx_ref in data.get('txrefs', [])[:limit]:
                    transactions.append({
                        'hash': tx_ref.get('tx_hash'),
                        'time': tx_ref.get('confirmed', 'pending'),
                        'amount': tx_ref.get('value', 0) / 100000000,  # Convert from satoshi
                        'type': 'received' if tx_ref.get('tx_output_n', -1) >= 0 else 'sent',
                        'confirmations': tx_ref.get('confirmations', 0)
                    })
                
                crypto_names = {
                    'btc': 'Bitcoin',
                    'ltc': 'Litecoin',
                    'doge': 'Dogecoin'
                }
                
                return {
                    'address': address,
                    'cryptocurrency': crypto_names.get(crypto_type, crypto_type.upper()),
                    'transactions': transactions,
                    'total_transactions': data.get('n_tx', 0)
                }
            
            return {'error': f'Failed to get transactions: HTTP {response.status_code}'}
        
        except Exception as e:
            return {'error': f'BlockCypher API error: {str(e)}'}
    
    def _get_bch_transactions(self, address: str, limit: int) -> Dict[str, Any]:
        """Get Bitcoin Cash transactions (simplified)"""
        # Blockchair API has rate limits on free tier
        return {
            'address': address,
            'cryptocurrency': 'Bitcoin Cash',
            'transactions': [],
            'note': 'BCH transaction history requires API key for production use'
        }
    
    def _get_xrp_transactions(self, address: str, limit: int) -> Dict[str, Any]:
        """Get Ripple transactions (simplified)"""
        return {
            'address': address,
            'cryptocurrency': 'Ripple (XRP)',
            'transactions': [],
            'note': 'XRP transaction history requires API key for production use'
        }
    
    def _get_bitcoin_balance(self, address: str) -> Dict[str, Any]:
        """Get Bitcoin balance"""
        try:
            url = f"{self.api_endpoints['btc']['base_url']}/balance?active={address}"
            response = requests.get(url, timeout=self.timeout)
            
            if response.status_code == 200:
                data = response.json()
                balance = data.get(address, {})
                
                return {
                    'address': address,
                    'cryptocurrency': 'Bitcoin',
                    'balance': balance.get('final_balance', 0) / 100000000,  # Convert from satoshi to BTC
                    'total_received': balance.get('total_received', 0) / 100000000,
                    'total_sent': balance.get('total_sent', 0) / 100000000,
                    'n_tx': balance.get('n_tx', 0)
                }
            
            # Fallback to BlockCypher
            return self._get_blockcypher_balance(address, 'btc')
        
        except Exception:
            return self._get_blockcypher_balance(address, 'btc')
    
    def _get_ethereum_balance(self, address: str) -> Dict[str, Any]:
        """Get Ethereum balance (demo)"""
        return {
            'address': address,
            'cryptocurrency': 'Ethereum',
            'balance': 1.5,  # Demo balance
            'note': 'Demo data - for production use, register for Etherscan API key'
        }
    
    def _get_blockcypher_balance(self, address: str, crypto_type: str) -> Dict[str, Any]:
        """Get balance using BlockCypher API"""
        try:
            url = f"{self.api_endpoints[crypto_type]['base_url']}/addrs/{address}/balance"
            response = requests.get(url, timeout=self.timeout)
            
            if response.status_code == 200:
                data = response.json()
                
                crypto_names = {
                    'btc': 'Bitcoin',
                    'ltc': 'Litecoin',
                    'doge': 'Dogecoin'
                }
                
                return {
                    'address': address,
                    'cryptocurrency': crypto_names.get(crypto_type, crypto_type.upper()),
                    'balance': data.get('balance', 0) / 100000000,  # Convert from satoshi
                    'unconfirmed_balance': data.get('unconfirmed_balance', 0) / 100000000,
                    'total_received': data.get('total_received', 0) / 100000000,
                    'total_sent': data.get('total_sent', 0) / 100000000,
                    'n_tx': data.get('n_tx', 0)
                }
            
            return {'error': f'Failed to get balance: HTTP {response.status_code}'}
        
        except Exception as e:
            return {'error': f'BlockCypher API error: {str(e)}'}
    
    def _get_bch_balance(self, address: str) -> Dict[str, Any]:
        """Get Bitcoin Cash balance (simplified)"""
        return {
            'address': address,
            'cryptocurrency': 'Bitcoin Cash',
            'balance': 0,
            'note': 'BCH balance requires API key for production use'
        }
    
    def _get_xrp_balance(self, address: str) -> Dict[str, Any]:
        """Get Ripple balance (simplified)"""
        return {
            'address': address,
            'cryptocurrency': 'Ripple (XRP)',
            'balance': 0,
            'note': 'XRP balance requires API key for production use'
        }
