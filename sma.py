"""
Simple Moving Average (SMA) calculation class.
"""

import pandas as pd


class SMA:
    """
    A class to calculate Simple Moving Averages from a dataframe.
    """
    
    @staticmethod
    def calculate(dataframe, column_name, period):
        """
        Calculate Simple Moving Average for a specified column.
        
        Parameters:
        -----------
        dataframe : pandas.DataFrame
            Dataframe containing the price data
        column_name : str
            Name of the column to calculate SMA for (e.g., 'Close')
        period : int
            Number of periods for the moving average (e.g., 50 for 50-day SMA)
        
        Returns:
        --------
        pandas.Series
            Series containing the SMA values with the same index as the input dataframe
        """
        if column_name not in dataframe.columns:
            raise ValueError(f"Column '{column_name}' not found in dataframe")
        
        if period <= 0:
            raise ValueError("Period must be greater than 0")
        
        return dataframe[column_name].rolling(window=period, min_periods=period).mean()


