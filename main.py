"""
Main script to fetch stock data, calculate moving averages, and detect crossovers.
"""

import os
from data_fetcher import DataFetcher
from crossover_analyzer import CrossoverAnalyzer


def main():
    """
    Main function to run the crossover analysis pipeline.
    """
    # Get user input
    symbol = input("Enter stock ticker symbol (e.g., AAPL): ").strip().upper()
    start_date = input("Enter start date (YYYY-MM-DD): ").strip()
    end_date = input("Enter end date (YYYY-MM-DD): ").strip()
    
    # Optional: Get MA periods
    fast_input = input("Enter fast MA period [default: 50]: ").strip()
    slow_input = input("Enter slow MA period [default: 200]: ").strip()
    
    fast_period = int(fast_input) if fast_input else 50
    slow_period = int(slow_input) if slow_input else 200
    
    # Optional: Get output filename
    output_filename = input("Enter output CSV filename [default: crossovers.csv]: ").strip()
    if not output_filename:
        output_filename = 'crossovers.csv'
    
    print("\n" + "="*50)
    print("Starting Crossover Analysis")
    print("="*50 + "\n")
    
    # Step 1: Fetch data
    print("Step 1: Fetching daily data...")
    try:
        fetcher = DataFetcher()
        df = fetcher.fetch_daily_data(symbol, start_date, end_date)
        
        if df.empty:
            print("No data retrieved. Exiting.")
            return
        
        print(f"Successfully fetched {len(df)} days of data.\n")
        
    except Exception as e:
        print(f"Error fetching data: {e}")
        return
    
    # Step 2: Analyze for crossovers
    print(f"Step 2: Analyzing crossovers (Fast MA: {fast_period}, Slow MA: {slow_period})...")
    try:
        analyzer = CrossoverAnalyzer(fast_period=fast_period, slow_period=slow_period)
        crossovers = analyzer.analyze(df)
        
        if crossovers.empty:
            print("No crossovers found in the specified date range.\n")
        else:
            print(f"Found {len(crossovers)} crossover(s):")
            print(crossovers.to_string(index=False))
            print()
        
    except Exception as e:
        print(f"Error analyzing crossovers: {e}")
        return
    
    # Step 3: Save to CSV
    print(f"Step 3: Saving results to {output_filename}...")
    try:
        analyzer.save_to_csv(crossovers, output_filename)
        print("\nAnalysis complete!")
        
    except Exception as e:
        print(f"Error saving CSV: {e}")


if __name__ == "__main__":
    main()


