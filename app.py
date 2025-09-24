"""
Blockchain Wallet Tracker - Main Flask Application
Author: Cascade
Description: A web application to validate cryptocurrency wallet addresses and display transaction history
"""

from flask import Flask, render_template, request, jsonify
from wallet_validator import WalletValidator
from blockchain_api import BlockchainAPI
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'your-secret-key-here-change-in-production')

# Initialize services
validator = WalletValidator()
blockchain_api = BlockchainAPI()

@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html')

@app.route('/validate', methods=['POST'])
def validate_address():
    """Validate a cryptocurrency wallet address"""
    try:
        data = request.get_json()
        address = data.get('address', '')
        crypto_type = data.get('crypto_type', 'auto')
        
        if not address:
            return jsonify({'valid': False, 'error': 'Address is required'}), 400
        
        result = validator.validate_address(address, crypto_type)
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'valid': False, 'error': str(e)}), 500

@app.route('/transactions', methods=['POST'])
def get_transactions():
    """Get transaction history for a wallet address"""
    try:
        data = request.get_json()
        address = data.get('address', '')
        crypto_type = data.get('crypto_type', 'btc')
        limit = data.get('limit', 10)
        
        if not address:
            return jsonify({'error': 'Address is required'}), 400
        
        # First validate the address
        validation = validator.validate_address(address, crypto_type)
        if not validation['valid']:
            return jsonify({'error': 'Invalid wallet address', 'details': validation}), 400
        
        # If auto-detected, use the detected crypto type
        if crypto_type == 'auto' and 'crypto_type' in validation:
            crypto_type = validation['crypto_type']
        
        # Get transaction history
        transactions = blockchain_api.get_transactions(address, crypto_type, limit)
        return jsonify(transactions)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/balance', methods=['POST'])
def get_balance():
    """Get balance for a wallet address"""
    try:
        data = request.get_json()
        address = data.get('address', '')
        crypto_type = data.get('crypto_type', 'btc')
        
        if not address:
            return jsonify({'error': 'Address is required'}), 400
        
        # First validate the address
        validation = validator.validate_address(address, crypto_type)
        if not validation['valid']:
            return jsonify({'error': 'Invalid wallet address', 'details': validation}), 400
        
        # If auto-detected, use the detected crypto type
        if crypto_type == 'auto' and 'crypto_type' in validation:
            crypto_type = validation['crypto_type']
        
        # Get balance
        balance = blockchain_api.get_balance(address, crypto_type)
        return jsonify(balance)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/supported-cryptos')
def get_supported_cryptos():
    """Get list of supported cryptocurrencies"""
    return jsonify({
        'cryptos': [
            {'code': 'btc', 'name': 'Bitcoin', 'symbol': 'BTC'},
            {'code': 'eth', 'name': 'Ethereum', 'symbol': 'ETH'},
            {'code': 'ltc', 'name': 'Litecoin', 'symbol': 'LTC'},
            {'code': 'doge', 'name': 'Dogecoin', 'symbol': 'DOGE'},
            {'code': 'bch', 'name': 'Bitcoin Cash', 'symbol': 'BCH'},
            {'code': 'xrp', 'name': 'Ripple', 'symbol': 'XRP'},
        ]
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
