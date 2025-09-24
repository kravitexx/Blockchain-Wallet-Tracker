"""
Wallet Address Validator for Multiple Cryptocurrencies
Supports: Bitcoin, Ethereum, Litecoin, Dogecoin, Bitcoin Cash, Ripple
"""

import re
import hashlib
import base58
from eth_utils import is_address as is_eth_address

class WalletValidator:
    """Validate cryptocurrency wallet addresses"""
    
    def __init__(self):
        self.validators = {
            'btc': self.validate_bitcoin,
            'eth': self.validate_ethereum,
            'ltc': self.validate_litecoin,
            'doge': self.validate_dogecoin,
            'bch': self.validate_bitcoin_cash,
            'xrp': self.validate_ripple,
        }
        
    def validate_address(self, address, crypto_type='auto'):
        """
        Validate a cryptocurrency address
        
        Args:
            address (str): The wallet address to validate
            crypto_type (str): Type of cryptocurrency or 'auto' for auto-detection
            
        Returns:
            dict: Validation result with details
        """
        if not address:
            return {'valid': False, 'error': 'Address cannot be empty'}
        
        # Clean the address
        address = address.strip()
        
        if crypto_type == 'auto':
            return self.auto_detect_and_validate(address)
        
        crypto_type = crypto_type.lower()
        if crypto_type not in self.validators:
            return {'valid': False, 'error': f'Unsupported cryptocurrency type: {crypto_type}'}
        
        validator = self.validators[crypto_type]
        result = validator(address)
        result['crypto_type'] = crypto_type
        return result
    
    def auto_detect_and_validate(self, address):
        """Auto-detect cryptocurrency type and validate"""
        # Try each validator
        for crypto_type, validator in self.validators.items():
            result = validator(address)
            if result['valid']:
                result['crypto_type'] = crypto_type
                result['auto_detected'] = True
                return result
        
        return {
            'valid': False,
            'error': 'Could not validate address for any supported cryptocurrency',
            'auto_detected': True
        }
    
    def validate_bitcoin(self, address):
        """Validate Bitcoin address (Legacy, SegWit)"""
        try:
            # P2PKH addresses start with 1
            if address[0] == '1' and 26 <= len(address) <= 35:
                if self._validate_base58_checksum(address):
                    return {'valid': True, 'type': 'P2PKH (Legacy)', 'cryptocurrency': 'Bitcoin'}
            
            # P2SH addresses start with 3
            elif address[0] == '3' and 26 <= len(address) <= 35:
                if self._validate_base58_checksum(address):
                    return {'valid': True, 'type': 'P2SH', 'cryptocurrency': 'Bitcoin'}
            
            # Bech32 addresses start with bc1 (SegWit)
            elif address.startswith('bc1') and 42 <= len(address) <= 62:
                if self._validate_bech32(address, 'bc'):
                    return {'valid': True, 'type': 'Bech32 (SegWit)', 'cryptocurrency': 'Bitcoin'}
            
            return {'valid': False, 'error': 'Invalid Bitcoin address format'}
        
        except Exception as e:
            return {'valid': False, 'error': f'Bitcoin validation error: {str(e)}'}
    
    def validate_ethereum(self, address):
        """Validate Ethereum address"""
        try:
            # Remove 0x prefix if present
            if address.startswith('0x'):
                address_check = address
            else:
                address_check = '0x' + address
            
            if is_eth_address(address_check):
                return {'valid': True, 'type': 'Ethereum Address', 'cryptocurrency': 'Ethereum'}
            
            return {'valid': False, 'error': 'Invalid Ethereum address'}
        
        except Exception as e:
            return {'valid': False, 'error': f'Ethereum validation error: {str(e)}'}
    
    def validate_litecoin(self, address):
        """Validate Litecoin address"""
        try:
            # Legacy addresses start with L or M
            if address[0] in ['L', 'M'] and 26 <= len(address) <= 35:
                if self._validate_base58_checksum(address):
                    return {'valid': True, 'type': 'Legacy', 'cryptocurrency': 'Litecoin'}
            
            # P2SH addresses start with 3 or M
            elif address[0] == '3' and 26 <= len(address) <= 35:
                if self._validate_base58_checksum(address):
                    return {'valid': True, 'type': 'P2SH', 'cryptocurrency': 'Litecoin'}
            
            # Bech32 addresses start with ltc1
            elif address.startswith('ltc1') and 42 <= len(address) <= 62:
                if self._validate_bech32(address, 'ltc'):
                    return {'valid': True, 'type': 'Bech32 (SegWit)', 'cryptocurrency': 'Litecoin'}
            
            return {'valid': False, 'error': 'Invalid Litecoin address format'}
        
        except Exception as e:
            return {'valid': False, 'error': f'Litecoin validation error: {str(e)}'}
    
    def validate_dogecoin(self, address):
        """Validate Dogecoin address"""
        try:
            # Dogecoin addresses start with D or 9/A
            if address[0] in ['D', '9', 'A'] and 26 <= len(address) <= 35:
                if self._validate_base58_checksum(address):
                    return {'valid': True, 'type': 'Dogecoin Address', 'cryptocurrency': 'Dogecoin'}
            
            return {'valid': False, 'error': 'Invalid Dogecoin address format'}
        
        except Exception as e:
            return {'valid': False, 'error': f'Dogecoin validation error: {str(e)}'}
    
    def validate_bitcoin_cash(self, address):
        """Validate Bitcoin Cash address"""
        try:
            # Legacy format (same as Bitcoin)
            if address[0] in ['1', '3'] and 26 <= len(address) <= 35:
                if self._validate_base58_checksum(address):
                    return {'valid': True, 'type': 'Legacy', 'cryptocurrency': 'Bitcoin Cash'}
            
            # CashAddr format starts with 'bitcoincash:' or 'q'/'p'
            if address.startswith('bitcoincash:'):
                address = address[12:]
            
            if address[0] in ['q', 'p'] and 42 <= len(address) <= 54:
                # Basic validation for CashAddr format
                return {'valid': True, 'type': 'CashAddr', 'cryptocurrency': 'Bitcoin Cash'}
            
            return {'valid': False, 'error': 'Invalid Bitcoin Cash address format'}
        
        except Exception as e:
            return {'valid': False, 'error': f'Bitcoin Cash validation error: {str(e)}'}
    
    def validate_ripple(self, address):
        """Validate Ripple (XRP) address"""
        try:
            # Ripple addresses are 25-35 characters and start with 'r'
            if address[0] == 'r' and 25 <= len(address) <= 35:
                # Check if it contains only valid base58 characters for Ripple
                ripple_alphabet = 'rpshnaf39wBUDNEGHJKLM4PQRST7VWXYZ2bcdeCg65jkm8oFqi1tuvAxyz'
                if all(c in ripple_alphabet for c in address):
                    return {'valid': True, 'type': 'Ripple Address', 'cryptocurrency': 'Ripple (XRP)'}
            
            return {'valid': False, 'error': 'Invalid Ripple address format'}
        
        except Exception as e:
            return {'valid': False, 'error': f'Ripple validation error: {str(e)}'}
    
    def _validate_base58_checksum(self, address):
        """Validate Base58Check encoding"""
        try:
            decoded = base58.b58decode(address)
            if len(decoded) != 25:
                return False
            
            # Verify checksum
            payload = decoded[:-4]
            checksum = decoded[-4:]
            hash_result = hashlib.sha256(hashlib.sha256(payload).digest()).digest()
            
            return hash_result[:4] == checksum
        
        except Exception:
            return False
    
    def _validate_bech32(self, address, hrp):
        """Basic Bech32 validation"""
        try:
            # Basic format check for Bech32
            if not address.startswith(hrp + '1'):
                return False
            
            # Check allowed characters
            allowed_chars = 'qpzry9x8gf2tvdw0s3jn54khce6mua7l'
            address_data = address[len(hrp) + 1:]
            
            return all(c in allowed_chars for c in address_data.lower())
        
        except Exception:
            return False
