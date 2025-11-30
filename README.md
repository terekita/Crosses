# Moving Average Crossover Analyzer

A modular Python application to fetch stock data, calculate moving averages, and detect crossovers.

## Setup

1. Create and activate a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set your Polygon API key as an environment variable:
```bash
export POLYGON_API_KEY="your_api_key_here"
```

## Usage

### Running the main script:
```bash
source venv/bin/activate  # If not already activated
python3 main.py
```

### Using as a module:
```python
from data_fetcher import DataFetcher
from crossover_analyzer import CrossoverAnalyzer

# Fetch data
fetcher = DataFetcher()
df = fetcher.fetch_daily_data('AAPL', '2023-01-01', '2024-01-01')

# Analyze crossovers
analyzer = CrossoverAnalyzer(fast_period=50, slow_period=200)
crossovers = analyzer.analyze(df)
analyzer.save_to_csv(crossovers, 'output.csv')
```

## Files

- `data_fetcher.py` - DataFetcher class for fetching daily stock data
- `sma.py` - SMA class for calculating simple moving averages
- `crossover_analyzer.py` - CrossoverAnalyzer class for detecting MA crossovers
- `main.py` - Interactive main script


