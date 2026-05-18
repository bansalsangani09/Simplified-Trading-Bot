# Binance Futures Testnet Trading Bot

This is a simplified Trading Bot built in Python that allows placing Market and Limit orders on the Binance Futures Testnet (USDT-M) via a modern, clean Command Line Interface (CLI).

## Features
- **Place Orders**: Supports Market, Limit, Stop, and Stop-Market orders.
- **Enhanced CLI**: Built with `typer` and `rich` for a colorful, user-friendly command line experience.
- **Validation**: Strict input validation before API calls.
- **Logging**: Detailed API requests, responses, and errors are logged to `trading_bot.log`.
- **Structured Code**: Modular design separating the client API layer and the CLI layer.

## Project Structure
```text
trading_bot/
│── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│── cli.py
│── requirements.txt
│── README.md
│── .env.example
│── trading_bot.log
```

## Setup Instructions

### 1. Prerequisites
- Python 3.8+
- A Binance Futures Testnet account. You can register [here](https://testnet.binancefuture.com/).

### 2. Environment Setup
1. Clone or download this project.
2. Ensure you have `pip` installed.
3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   **Dependencies used:**
   - `python-binance`
   - `python-dotenv`
   - `typer`
   - `rich`
4. Copy `.env.example` to `.env` in the root directory and add your Binance Testnet API credentials:
   ```env
   BINANCE_API_KEY=your_testnet_api_key_here
   BINANCE_SECRET_KEY=your_testnet_secret_key_here
   BASE_URL=https://testnet.binancefuture.com
   ```

## How to Run Examples

Use the CLI script `cli.py` to place orders. You can view the help menu by running:
```bash
python cli.py --help
```

### 1. Market Order
To place a MARKET order to BUY 0.01 BTCUSDT:
```bash
python cli.py BTCUSDT BUY MARKET 0.01
```

To place a MARKET order to SELL 0.01 BTCUSDT:
```bash
python cli.py BTCUSDT SELL MARKET 0.01
```

### 2. Limit Order
To place a LIMIT order to BUY 0.01 BTCUSDT at a specific price (e.g., $60,000) (requires `--price`):
```bash
python cli.py BTCUSDT BUY LIMIT 0.01 --price 60000
```

### 3. Stop-Market Order (Bonus)
To place a STOP_MARKET order to BUY 0.01 BTCUSDT with a stop price (requires `--stop-price`):
```bash
python cli.py BTCUSDT BUY STOP_MARKET 0.01 --stop-price 65000
```

## Sample Output

**Example:**

```text
+---- Processing... ----+
| Order Request Summary |
| Symbol:   BTCUSDT     |
| Side:     BUY         |
| Type:     MARKET      |
| Quantity: 0.01        |
| Price:    N/A         |
+-----------------------+

        Order Response Details        
+------------------------------------+
| Field                | Value       |
|----------------------+-------------|
| Order ID             | 13156491362 |
| Status               | NEW         |
| Executed Qty         | 0.0000      |
| Avg Price            | 0.00        |
+------------------------------------+
Order placed successfully!
```

## Error Handling
The application handles:
- Invalid symbols
- Invalid order types
- Missing required arguments
- Binance API exceptions
- Network/API failures

## Logs
All API requests and responses are logged to `trading_bot.log` in the project root directory.

## Assumptions & Notes
- The bot assumes orders are made on the USDT-M futures market on the testnet.
- Testnet symbols and balances are different from the mainnet. Ensure your testnet account is funded (Binance usually provides test funds upon account creation).
- Limit orders are placed with the `Time In Force` parameter set to `GTC` (Good Till Cancelled).
