import streamlit as st

def render():
    st.header("Holidays (note)")
    st.markdown(
        """
        The resource includes :
        - **school_holiday_zones** : academic zones (A/B/C) if holidays.
        - **civil_holiday** : indicates civil holidays

        In this version, these fields are not yet cross-referenced with WST% in the graphs.
        """
    )
