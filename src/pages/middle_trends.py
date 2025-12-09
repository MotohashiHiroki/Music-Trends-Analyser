import streamlit as st
from src.components.charts import plot_trend_genres, plot_popularity_over_time
from src.services.spotify_client import get_spotify_trends
from src.services.ytm_client import get_ytm_trends

def display_middle_trends():
    st.header("トレンドのジャンルと曲の人気推移")

    # SpotifyとYouTube Musicのトレンドデータを取得
    spotify_trends = get_spotify_trends()
    ytm_trends = get_ytm_trends()

    # トレンドのジャンルを表示
    st.subheader("トレンドのジャンル")
    plot_trend_genres(spotify_trends, ytm_trends)

    # 人気の推移を表示
    st.subheader("人気の推移")
    plot_popularity_over_time(spotify_trends, ytm_trends)

if __name__ == "__main__":
    display_middle_trends()