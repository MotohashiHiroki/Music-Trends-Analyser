from typing import List, Dict
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns

def plot_trend(data: List[Dict[str, float]], title: str):
    """
    トレンドデータをプロットする関数
    :param data: トレンドデータのリスト
    :param title: グラフのタイトル
    """
    df = pd.DataFrame(data)
    plt.figure(figsize=(10, 5))
    sns.lineplot(data=df, x='date', y='value', hue='category')
    plt.title(title)
    plt.xlabel('日付')
    plt.ylabel('値')
    plt.xticks(rotation=45)
    plt.tight_layout()
    st.pyplot(plt)

def plot_genre_distribution(data: List[Dict[str, float]], title: str):
    """
    ジャンルの分布をプロットする関数
    :param data: ジャンルデータのリスト
    :param title: グラフのタイトル
    """
    df = pd.DataFrame(data)
    plt.figure(figsize=(10, 5))
    sns.barplot(data=df, x='genre', y='popularity')
    plt.title(title)
    plt.xlabel('ジャンル')
    plt.ylabel('人気度')
    plt.xticks(rotation=45)
    plt.tight_layout()
    st.pyplot(plt)