"""
Data fetching class for retrieving daily stock data from Polygon API.
"""

import os
import pandas as pd
from datetime import datetime
import pytz
from polygon import RESTClient


class DataFetcher:
    """
    A class to fetch daily stock data from Polygon API for a given date range.
    """
    
    def __init__(self, api_key=None):
        """
        Initialize the DataFetcher with an API key.
        
        Parameters:
        -----------
        api_key : str, optional
            Polygon API key. If not provided, will try to get from 
            POLYGON_API_KEY environment variable.
        """
        if api_key is None:
            api_key = os.environ.get('POLYGON_API_KEY')
            if not api_key:
                raise ValueError(
                    "API key not provided. Either pass it to __init__ or "
                    "set POLYGON_API_KEY environment variable."
                )
        
        self.api_key = api_key
        self.client = RESTClient(api_key)
    
    def fetch_daily_data(self, symbol, start_date, end_date):
        """
        Fetch daily OHLCV data for a symbol within a given date range.
        
        Parameters:
        -----------
        symbol : str
            Stock ticker symbol (e.g., 'AAPL')
        start_date : str
            Start date in 'YYYY-MM-DD' format
        end_date : str
            End date in 'YYYY-MM-DD' format
        
        Returns:
        --------
        pandas.DataFrame
            Dataframe containing the daily OHLCV data with columns:
            - Datetime: Date in 'YYYY-MM-DD' format
            - Open: Opening price
            - High: High price
            - Low: Low price
            - Close: Closing price
            - Volume: Trading volume
        """
        # Convert string dates to datetime objects for validation
        start = pd.to_datetime(start_date)
        end = pd.to_datetime(end_date)
        
        print(f"Fetching daily data for {symbol} from {start_date} to {end_date}")
        
        try:
            # Fetch daily aggregates
            aggs = self.client.get_aggs(
                ticker=symbol,
                multiplier=1,
                timespan="day",
                from_=start_date,
                to=end_date,
                adjusted=True
            )
            
            if not aggs:
                print(f"No daily data available for {symbol}")
                return pd.DataFrame()
            
            # Process the aggregates
            daily_data = []
            for agg in aggs:
                # Convert timestamp (milliseconds) to datetime
                date = datetime.fromtimestamp(agg.timestamp / 1000, tz=pytz.UTC)
                
                daily_data.append({
                    "Datetime": date.strftime("%Y-%m-%d"),
                    "Open": agg.open,
                    "High": agg.high,
                    "Low": agg.low,
                    "Close": agg.close,
                    "Volume": agg.volume
                })
            
            df = pd.DataFrame(daily_data)
            # Convert Datetime to datetime type for easier manipulation
            df['Datetime'] = pd.to_datetime(df['Datetime'])
            # Sort by date to ensure chronological order
            df = df.sort_values('Datetime').reset_index(drop=True)
            
            return df
            
        except Exception as e:
            print(f"Error fetching daily data for {symbol}: {e}")
            return pd.DataFrame()


