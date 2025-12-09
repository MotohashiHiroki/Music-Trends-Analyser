import pytest
from src.analysis.trend_analysis import analyze_trends
from src.analysis.genre_analysis import analyze_genres

def test_analyze_trends():
    # テストデータの準備
    test_data = [
        {'date': '2023-01-01', 'trend': 'Song A', 'popularity': 75},
        {'date': '2023-01-02', 'trend': 'Song B', 'popularity': 80},
        {'date': '2023-01-03', 'trend': 'Song A', 'popularity': 85},
    ]
    
    # トレンド分析の実行
    result = analyze_trends(test_data)
    
    # 結果の検証
    assert result['most_popular']['song'] == 'Song A'
    assert result['most_popular']['popularity'] == 85

def test_analyze_genres():
    # テストデータの準備
    test_data = [
        {'genre': 'Pop', 'popularity': 70},
        {'genre': 'Rock', 'popularity': 60},
        {'genre': 'Jazz', 'popularity': 80},
    ]
    
    # ジャンル分析の実行
    result = analyze_genres(test_data)
    
    # 結果の検証
    assert result['highest_popularity_genre'] == 'Jazz'
    assert result['highest_popularity'] == 80