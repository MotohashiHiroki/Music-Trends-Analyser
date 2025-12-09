from streamlit import selectbox, slider, checkbox, multiselect

def genre_filter(genres):
    return multiselect("Select Genres", options=genres)

def popularity_slider():
    return slider("Select Popularity Range", min_value=0, max_value=100, value=(20, 80))

def account_info_widget(username):
    return f"Logged in as: {username}"

def trend_selection(trends):
    return selectbox("Select Trend", options=trends)

def create_widgets(genres, trends, username):
    selected_genres = genre_filter(genres)
    popularity_range = popularity_slider()
    account_info = account_info_widget(username)
    selected_trend = trend_selection(trends)
    
    return selected_genres, popularity_range, account_info, selected_trend