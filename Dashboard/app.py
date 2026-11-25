
import streamlit as st
from styles import load_css

from views import (
    home,
    eda,
    statistical,
    sql_reports,
)

st.set_page_config(page_title = "Chicago Crime Analytics", page_icon = "C:\\Users\\omm.devgoswami\\OneDrive - Accenture\\Desktop\\Python Capstone\\Dashboard\\static\\icon\\analytics.png", layout = "wide", initial_sidebar_state = "expanded")
load_css()

with st.sidebar:
    st.title("Chicago Crime Analytical Dashboard")
    st.divider()
    st.markdown("##### NAVIGATION")
    selected_page = st.radio(
        "Select Page",
        [
            "Home",
            "Use Case 2: Exploratory Analysis",
            "Use Case 3: Statistical Insights",
            "Use Case 4: SQL Reports",
        ],
        label_visibility="collapsed"
    )

if selected_page == "Home":
    home.show()
elif selected_page == "Use Case 2: Exploratory Analysis":
    eda.show()
elif selected_page == "Use Case 3: Statistical Insights":
    statistical.show()
elif selected_page == "Use Case 4: SQL Reports":
    sql_reports.show()

st.divider()
st.caption("Python Capstone Project by omm.devgoswami")
