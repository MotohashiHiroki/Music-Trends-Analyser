import pandas as pd
import numpy as np

def analyze_trends(data):
    """
    Analyze trends in the provided data.

    Parameters:
    data (pd.DataFrame): DataFrame containing trend data with columns like 'date', 'genre', 'popularity'.

    Returns:
    pd.DataFrame: A DataFrame with analyzed trends.
    """
    # Ensure the date column is in datetime format
    data['date'] = pd.to_datetime(data['date'])

    # Group by date and genre, then calculate the mean popularity
    trend_analysis = data.groupby(['date', 'genre']).agg({'popularity': 'mean'}).reset_index()

    # Pivot the data for easier analysis
    trend_pivot = trend_analysis.pivot(index='date', columns='genre', values='popularity')

    return trend_pivot

def calculate_moving_average(data, window=7):
    """
    Calculate the moving average of the popularity trends.

    Parameters:
    data (pd.DataFrame): DataFrame containing trend data with a 'popularity' column.
    window (int): The window size for the moving average.

    Returns:
    pd.DataFrame: A DataFrame with moving averages added.
    """
    return data.rolling(window=window).mean()

def get_top_trends(data, n=10):
    """
    Get the top N trends based on popularity.

    Parameters:
    data (pd.DataFrame): DataFrame containing trend data with a 'popularity' column.
    n (int): The number of top trends to return.

    Returns:
    pd.DataFrame: A DataFrame with the top N trends.
    """
    return data.nlargest(n, 'popularity')