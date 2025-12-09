# filepath: spotify-ytm-trends/src/analysis/genre_analysis.py

import pandas as pd

def analyze_genre_trends(data: pd.DataFrame, genre: str) -> pd.DataFrame:
    """
    ジャンルに基づいてトレンドを分析する関数。

    Parameters:
    data (pd.DataFrame): トレンドデータを含むデータフレーム。
    genre (str): 分析対象のジャンル。

    Returns:
    pd.DataFrame: 指定したジャンルに関するトレンドデータ。
    """
    genre_data = data[data['genre'] == genre]
    trend_summary = genre_data.groupby('date').agg({'popularity': 'mean'}).reset_index()
    return trend_summary

def get_top_genres(data: pd.DataFrame, top_n: int = 5) -> pd.DataFrame:
    """
    人気のあるジャンルを取得する関数。

    Parameters:
    data (pd.DataFrame): トレンドデータを含むデータフレーム。
    top_n (int): 取得するジャンルの数。

    Returns:
    pd.DataFrame: 人気のあるジャンルのデータ。
    """
    top_genres = data.groupby('genre').agg({'popularity': 'mean'}).nlargest(top_n, 'popularity').reset_index()
    return top_genres