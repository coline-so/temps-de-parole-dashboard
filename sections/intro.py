import streamlit as st

def render(meta: dict):
    st.title("Music & Talk Time - Women/Men (TV & Radio)")
    st.caption("Source : INA via data.gouv.fr")
    st.info("Time window detected : **{} → {}**".format(meta.get("date_min","?"), meta.get("date_max","?")))
    st.write(
        """
        **Why is this important?**  
        Talk time is a simple indicator of **representation** and **pluralism**
        in the media landscape. Here, we track the share of talk time given to **women** (WST%)
        on radio and television.

        **WST%** = female_duration / (female_duration + male_duration).  
        **Part music** = music_duration / (female+male+music).
        Aggregate measurements from 1,078,801 hours of programming. Data provided **per hour**, **by channel/station**, **by media** (radio, tv).

        """
    )
