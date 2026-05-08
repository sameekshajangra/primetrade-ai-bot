# 🚀 PrimeTrade AI: Binance Futures Trading Bot

[![Python 3.11](https://img.shields.io/badge/python-3.11-blue.svg)](https://www.python.org/downloads/release/python-3110/)
[![Binance](https://img.shields.io/badge/Exchange-Binance%20Futures-orange)](https://www.binance.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**PrimeTrade AI** is a high-performance, modular Binance Futures trading bot built with Python. It features advanced risk management, real-time Telegram notifications, and a professional CLI. Designed for the Binance Testnet, it serves as a robust foundation for automated trading strategies.

## ✨ Features

-   **🎯 Precise Execution**: Support for Market and Limit orders on Binance Futures.
-   **🛡️ Advanced Risk Management**:
    -   Dynamic Position Sizing (Risk % of balance).
    -   Automatic Stop-Loss (SL) and Take-Profit (TP) calculation.
-   **📢 Real-time Alerts**: Integrated Telegram Bot for instant trade execution and error notifications.
-   **📊 Strategy Template**: Built-in RSI strategy template using `pandas`.
-   **💻 Professional CLI**: User-friendly command-line interface powered by `click`.
-   **🐳 Docker Ready**: Fully containerized for easy deployment.
-   **📝 Robust Logging**: Detailed logs with file rotation.

## 🛠️ Tech Stack

-   **Language**: Python 3.11
-   **API**: `python-binance`
-   **Logic**: `pandas`, `requests`
-   **CLI**: `click`
-   **DevOps**: Docker, `python-dotenv`

## 🚀 Getting Started

### 1. Prerequisites
-   Binance Testnet API Key & Secret ([Get them here](https://testnet.binancefuture.com/))
-   Telegram Bot Token & Chat ID (Optional for alerts)

### 2. Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/primetradeai.git
cd primetradeai

# Install dependencies
pip install -r requirements.txt
```

### 3. Configuration
Create a `.env` file in the root directory:

```env
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_api_secret
TELEGRAM_BOT_TOKEN=your_bot_token
TELEGRAM_CHAT_ID=your_chat_id
```

### 4. Usage

Check account status:
```bash
python main.py status --symbol BTCUSDT
```

Place a trade:
```bash
python main.py trade --symbol BTCUSDT --side BUY --qty 0.001
```

## 🐳 Docker Deployment

```bash
docker build -t primetradeai .
docker run --env-file .env primetradeai status --symbol BTCUSDT
```

## 📈 Architecture

```mermaid
graph TD
    A[CLI / main.py] --> B[BinanceFuturesClient]
    A --> C[RiskManager]
    A --> D[TelegramNotifier]
    B --> E[Binance Testnet API]
    C --> F[SL/TP Logic]
    D --> G[Telegram API]
    H[Strategy.py] --> B
```

---

## ⚠️ Disclaimer
*Trading cryptocurrencies involves significant risk. This bot is for educational purposes only. The authors are not responsible for any financial losses.*

## 📄 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
