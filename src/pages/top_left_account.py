import streamlit as st

def display_account_info(username):
    st.header("アカウント情報")
    st.write(f"ユーザー名: {username}")

def main():
    # ユーザー名をここで設定
    username = "ユーザー名を入力"  # ここを実際のユーザー名に置き換える
    display_account_info(username)

if __name__ == "__main__":
    main()