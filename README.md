# Crypto Tracker 23

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/)

Crypto Tracker 23 is a lightweight, high-performance command-line utility designed for real-time cryptocurrency portfolio monitoring. It interfaces directly with public exchange APIs to fetch live pricing data, calculate profit and loss margins, and alert users to significant market volatility.

## Features

- **Live Price Streaming:** Polls top-tier exchange endpoints to fetch sub-second spot prices for over 500 digital assets.
- **Portfolio Valuation:** Calculates aggregate net worth, total unrealized gains, and asset allocation percentages based on local CSV transaction logs.
- **Custom Price Alerts:** Triggers desktop notifications or webhook alerts when a specified coin breaches upper or lower price thresholds.
- **Historical CSV Export:** Dumps session data and historical pricing trends into structured CSV files for offline technical analysis.

## Installation

Ensure you have Python 3.9 or higher installed on your system. Clone the repository and install the required dependencies:

```bash
git clone https://github.com/Developer/crypto-tracker-23.git
cd crypto-tracker-23
pip install -r requirements.txt
```

## Usage

Configure your portfolio holdings in `portfolio.csv`, specifying the asset ticker, quantity owned, and average purchase price. Run the application from the terminal:

```bash
python main.py --portfolio portfolio.csv --currency USD --interval 60
```

To run a one-time check of specific assets without a portfolio file, use the `-t` flag:

```bash
python main.py -t BTC,ETH,SOL --currency USD
```

Press `Ctrl+C` at any time to safely terminate the live tracking loop and export the session summary.

## License

This project is licensed under the terms of the [MIT License](LICENSE).