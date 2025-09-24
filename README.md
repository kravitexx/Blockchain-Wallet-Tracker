# Blockchain Wallet Tracker 🔗💰

A powerful Python-based blockchain application that validates cryptocurrency wallet addresses and displays their transaction history. Built with Flask and modern web technologies.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ✨ Features

- **Multi-Cryptocurrency Support**: Validates addresses for Bitcoin, Ethereum, Litecoin, Dogecoin, Bitcoin Cash, and Ripple
- **Address Validation**: Advanced validation algorithms for different address formats (Legacy, SegWit, Bech32, etc.)
- **Transaction History**: View recent transactions with details like amount, type, and confirmations
- **Balance Checking**: Get current balance and transaction statistics
- **Auto-Detection**: Automatically detects cryptocurrency type from address format
- **Modern UI**: Beautiful, responsive web interface with dark theme
- **Real-time API Integration**: Connects to live blockchain explorers

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. Clone or navigate to the project directory:
```bash
cd blockchain_wallet_tracker
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python app.py
```

4. Open your browser and navigate to:
```
http://localhost:5000
```

## 📋 Supported Cryptocurrencies

| Cryptocurrency | Symbol | Address Types |
|---------------|--------|---------------|
| Bitcoin | BTC | Legacy (1...), P2SH (3...), Bech32 (bc1...) |
| Ethereum | ETH | Standard (0x...) |
| Litecoin | LTC | Legacy (L/M...), P2SH (3...), Bech32 (ltc1...) |
| Dogecoin | DOGE | Standard (D/9/A...) |
| Bitcoin Cash | BCH | Legacy, CashAddr (q/p...) |
| Ripple | XRP | Standard (r...) |

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the project root for configuration:

```env
SECRET_KEY=your-secret-key-here
FLASK_ENV=development
```

### API Limitations

This application uses free-tier blockchain APIs:
- **Bitcoin**: blockchain.info and BlockCypher
- **Other cryptos**: BlockCypher API

For production use, consider:
- Registering for API keys (Etherscan, BlockCypher Pro)
- Implementing rate limiting
- Adding caching mechanisms

## 📁 Project Structure

```
blockchain_wallet_tracker/
├── app.py                 # Main Flask application
├── wallet_validator.py    # Address validation logic
├── blockchain_api.py      # Blockchain API integration
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Frontend interface
└── README.md             # Documentation
```

## 🎯 Usage Examples

### Validating an Address

1. Enter a wallet address in the input field
2. Select cryptocurrency type or use "Auto-Detect"
3. Click "Validate Address"
4. View validation results including address type and format

### Checking Balance

1. Enter a valid wallet address
2. Click "Check Balance"
3. View current balance, total received/sent, and transaction count

### Viewing Transaction History

1. Enter a valid wallet address
2. Click "View Transactions"
3. Browse recent transactions with details

## 🧪 Testing

### Sample Addresses for Testing

- **Bitcoin**: `1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa` (Genesis Block)
- **Ethereum**: `0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb`
- **Litecoin**: `LQTpS3VaYTjCr4s9Y1t5zbeY26zevf7Fb3`

## 🔒 Security Considerations

- Never store private keys in the application
- Use environment variables for sensitive data
- Implement rate limiting for production
- Add CORS protection if deploying publicly
- Consider adding authentication for sensitive features

## 🚧 Known Limitations

1. **API Rate Limits**: Free-tier APIs have request limits
2. **Limited Transaction Data**: Some cryptocurrencies show demo data due to API key requirements
3. **No WebSocket Support**: Real-time updates not implemented

## 🛠️ Development

### Adding New Cryptocurrencies

1. Add validation logic in `wallet_validator.py`
2. Implement API integration in `blockchain_api.py`
3. Update frontend in `templates/index.html`

### Improving API Integration

For production use:
1. Register for API keys (Etherscan, Infura, etc.)
2. Implement proper error handling
3. Add retry logic and timeout handling
4. Cache frequently requested data

## 📝 Future Enhancements

- [ ] WebSocket support for real-time updates
- [ ] QR code scanning for addresses
- [ ] Export transaction history (CSV/PDF)
- [ ] Multi-wallet portfolio tracking
- [ ] Price charts and market data
- [ ] Mobile app version
- [ ] Blockchain network statistics
- [ ] Support for more cryptocurrencies

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## ⚠️ Disclaimer

This application is for educational and informational purposes only. Always verify wallet addresses independently before making any transactions. The developers are not responsible for any losses incurred from using this application.

## 🙏 Acknowledgments

- Flask framework
- BlockCypher API
- Blockchain.info API
- Bootstrap for UI components
- Font Awesome for icons

---

**Built with ❤️ by Cascade**
