import streamlit as st

def create_layout():
    # ページ設定（wide レイアウト）
    st.set_page_config(page_title="Spotify YTM Trends", layout="wide")

    # ヘッダー / 説明（必要に応じて変更）
    st.header("Spotify YTM Trends")
    st.markdown("ダッシュボードへようこそ。左上にアカウント情報、右上に解析、中央にトレンドを表示します。")

    # 必要ならここでカラムやコンテナを準備（例）
    # top_left, top_right = st.columns([1, 2])
    # with top_left:
    #     st.empty()
    # with top_right:
    #     st.empty()

# Call the create_layout function in your main app file to render the layout
create_layout()