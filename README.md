# crypto-tracker-23

Crypto-tracker-23 is a lightweight Python-based CLI tool designed for real-time cryptocurrency market monitoring and portfolio value tracking. It leverages the CoinGecko API to provide instant price updates and automated performance analysis for your digital asset holdings.

## Features

*   **Real-time Market Feeds:** Fetch live pricing data for top 100+ cryptocurrencies directly from the terminal.
*   **Portfolio Tracking:** Calculate current holdings value by parsing a local `portfolio.json` configuration.
*   **Performance Alerts:** Configure threshold-based price alerts to get notified of significant market fluctuations.
*   **Data Visualization:** Generate simple ASCII trend charts to visualize price history for selected assets.

## Installation

Ensure you have Python 3.9+ installed. Clone the repository and install the dependencies:

```bash
git clone https://github.com/Developer/crypto-tracker-23.git
cd crypto-tracker-23
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

Create a `portfolio.json` file in the root directory to define your assets, then run the tracker:

```json
{
  "BTC": 0.5,
  "ETH": 2.0
}
```

Execute the script to view your dashboard:

```bash
python main.py --track
```

To fetch the latest market trends for specific assets:

```bash
python main.py --price BTC,ETH,SOL
```

## License

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Distributed under the MIT License. See `LICENSE` for more information.