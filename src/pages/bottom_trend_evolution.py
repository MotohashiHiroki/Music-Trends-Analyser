import streamlit as st
import pandas as pd
from src.components.charts import trend_evolution_chart

def load_trend_data():
    # ここでトレンドデータをロードするロジックを実装します
    # 例: データベースやAPIからデータを取得
    # 現在はダミーデータを使用
    data = {
        'date': pd.date_range(start='2023-01-01', periods=10, freq='D'),
        'trend_value': [10, 20, 15, 30, 25, 40, 35, 50, 45, 60]
    }
    return pd.DataFrame(data)

def display_trend_evolution():
    st.title("トレンドの傾向の推移")
    
    trend_data = load_trend_data()
    
    st.line_chart(trend_data.set_index('date'))

if __name__ == "__main__":
    display_trend_evolution()