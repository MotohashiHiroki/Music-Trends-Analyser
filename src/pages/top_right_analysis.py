import streamlit as st
import pandas as pd
from src.analysis.trend_analysis import get_trend_analysis_data
from src.components.charts import plot_trend_analysis

def display_trend_analysis():
    st.title("トレンド分析")
    
    # データの取得
    trend_data = get_trend_analysis_data()
    
    # トレンド分析の結果を表示
    if trend_data is not None:
        st.subheader("トレンドの視覚化")
        plot_trend_analysis(trend_data)
    else:
        st.error("トレンドデータの取得に失敗しました。")

if __name__ == "__main__":
    display_trend_analysis()