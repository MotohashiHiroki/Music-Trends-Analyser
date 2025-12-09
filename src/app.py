import streamlit as st
from components.layout import create_layout
from pages.top_left_account import display_account_info
from pages.top_right_analysis import display_trend_analysis
from pages.middle_trends import display_middle_trends
from pages.bottom_trend_evolution import display_trend_evolution

def main():
    create_layout()

    # Display account information in the top left
    with st.container():
        display_account_info()

    # Display trend analysis in the top right
    with st.container():
        display_trend_analysis()

    # Display middle trends
    with st.container():
        display_middle_trends()

    # Display trend evolution at the bottom
    with st.container():
        display_trend_evolution()

if __name__ == "__main__":
    main()