"""
Crossover analyzer class for detecting moving average crossovers.
"""

import pandas as pd
from sma import SMA


class CrossoverAnalyzer:
    """
    A class to analyze daily data and detect moving average crossovers.
    """
    
    def __init__(self, fast_period=50, slow_period=200):
        """
        Initialize the CrossoverAnalyzer with moving average periods.
        
        Parameters:
        -----------
        fast_period : int, default=50
            Period for the faster moving average
        slow_period : int, default=200
            Period for the slower moving average
        """
        if fast_period >= slow_period:
            raise ValueError(
                f"Fast period ({fast_period}) must be less than slow period ({slow_period})"
            )
        
        self.fast_period = fast_period
        self.slow_period = slow_period
    
    def analyze(self, dataframe, price_column='Close'):
        """
        Analyze the dataframe and detect crossovers between fast and slow MAs.
        
        Parameters:
        -----------
        dataframe : pandas.DataFrame
            Dataframe containing daily price data with a Datetime column
        price_column : str, default='Close'
            Name of the column to use for calculating moving averages
        
        Returns:
        --------
        pandas.DataFrame
            Dataframe with columns:
            - Date: Date of the crossover
            - Crossover_Type: 'cross above' or 'cross below'
        """
        if dataframe.empty:
            return pd.DataFrame(columns=['Date', 'Crossover_Type'])
        
        if 'Datetime' not in dataframe.columns:
            raise ValueError("Dataframe must contain a 'Datetime' column")
        
        if price_column not in dataframe.columns:
            raise ValueError(f"Column '{price_column}' not found in dataframe")
        
        # Calculate moving averages
        fast_ma = SMA.calculate(dataframe, price_column, self.fast_period)
        slow_ma = SMA.calculate(dataframe, price_column, self.slow_period)
        
        # Create a temporary dataframe with MAs for easier analysis
        df_with_ma = dataframe.copy()
        df_with_ma['fast_ma'] = fast_ma
        df_with_ma['slow_ma'] = slow_ma
        
        # Remove rows where either MA is NaN (not enough data points)
        df_with_ma = df_with_ma.dropna(subset=['fast_ma', 'slow_ma'])
        
        if len(df_with_ma) < 2:
            return pd.DataFrame(columns=['Date', 'Crossover_Type'])
        
        # Detect crossovers
        crossovers = []
        
        for i in range(1, len(df_with_ma)):
            prev_fast = df_with_ma.iloc[i-1]['fast_ma']
            prev_slow = df_with_ma.iloc[i-1]['slow_ma']
            curr_fast = df_with_ma.iloc[i]['fast_ma']
            curr_slow = df_with_ma.iloc[i]['slow_ma']
            
            # Check for cross above (fast MA crosses above slow MA)
            if prev_fast <= prev_slow and curr_fast > curr_slow:
                crossovers.append({
                    'Date': df_with_ma.iloc[i]['Datetime'].strftime('%Y-%m-%d'),
                    'Crossover_Type': 'cross above'
                })
            
            # Check for cross below (fast MA crosses below slow MA)
            elif prev_fast >= prev_slow and curr_fast < curr_slow:
                crossovers.append({
                    'Date': df_with_ma.iloc[i]['Datetime'].strftime('%Y-%m-%d'),
                    'Crossover_Type': 'cross below'
                })
        
        return pd.DataFrame(crossovers)
    
    def save_to_csv(self, crossover_df, output_filename='crossovers.csv'):
        """
        Save crossover results to a CSV file.
        
        Parameters:
        -----------
        crossover_df : pandas.DataFrame
            Dataframe containing crossover data (from analyze method)
        output_filename : str, default='crossovers.csv'
            Name of the output CSV file
        """
        if crossover_df.empty:
            print("No crossovers found. CSV file not created.")
            return
        
        crossover_df.to_csv(output_filename, index=False)
        print(f"Crossover data saved to {output_filename}")

