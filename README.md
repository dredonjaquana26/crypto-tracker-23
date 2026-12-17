# crypto-tracker-23

Crypto-tracker-23 is a lightweight Python command-line utility designed to monitor real-time cryptocurrency price fluctuations. It provides users with automated price alerts and historical data snapshots for top-performing digital assets.

### Features
*   **Live Price Streaming:** Fetches real-time price data using the CoinGecko API with sub-second latency.
*   **Threshold Alerts:** Automatically notifies users via terminal output when a tracked coin hits a predefined price target.
*   **Portfolio Snapshot:** Calculates total wallet value by aggregating multiple asset holdings against current market rates.
*   **Data Export:** Supports automatic logging of price history to local CSV files for trend analysis.

### Installation

Ensure you have Python 3.9+ installed. Clone the repository and install the required dependencies:

```bash
git clone https://github.com/Developer/crypto-tracker-23.git
cd crypto-tracker-23
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Basic Usage

To track Bitcoin and Ethereum with a 5-second polling interval, run the following command:

```bash
python tracker.py --symbols BTC,ETH --interval 5
```

For setting an alert threshold for a specific asset:

```bash
python tracker.py --monitor BTC --threshold 65000
```

### Configuration

You can manage your asset list and API settings in the `config.json` file located in the root directory.

### License
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Distributed under the MIT License. See `LICENSE` for more information.