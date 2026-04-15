# Binance Testnet Trading Bot 🤖

## 📌 Overview

This is a Python-based Binance Testnet Trading Bot that executes automated BUY/SELL market orders using CLI arguments. It is designed for learning algorithmic trading, API integration, and basic bot development.

---

## ⚙️ Features

* Binance Testnet API integration
* CLI-based order execution
* Market BUY / SELL orders
* Logging support (bot.log)
* Beginner-friendly structure

---

## 🧰 Requirements

* Python 3.8+
* Binance Testnet account
* API Key + API Secret

Install dependencies:

```bash
pip install python-binance python-dotenv
```

---

## 🔐 Setup (.env file)

Create a `.env` file in project root:

```
API_KEY=your_testnet_api_key
API_SECRET=your_testnet_api_secret
```

⚠️ Never upload `.env` to GitHub

---

## 🚀 How to Run

Run the bot using CLI arguments:

```bash
python cli_mainfile.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Example:

* BUY BTC:

```bash
python cli_mainfile.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

* SELL BTC:

```bash
python cli_mainfile.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.001
```

---

## 📊 Output Example

```
Placing order...
Order Success
Order ID: 13037988315
Status: NEW
Executed Qty: 0.0000
```

---

## 🧠 How It Works

1. User CLI input deta hai
2. Bot Binance Testnet API ko request bhejta hai
3. Order place hota hai (BUY/SELL)
4. Response terminal me show hota hai
5. Logs bot.log me save hotay hain

---

## ⚠️ Safety Warning

* Ye sirf Testnet ke liye hai
* Real money use na karein jab tak fully understand na ho
* API keys ko public repo me expose na karein

---

## 🚀 Future Improvements

* Auto trading system
* Stop loss / take profit
* Strategy-based signals
* Live price tracking

---

## 👨‍💻 Author : Asfa Shamim

Built for learning purposes – Python + Binance API Trading Bot Project
