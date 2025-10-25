import streamlit as st
from utils.viz import line_hour, bar_weekday

def render(tables: dict, media_filter: list[str]|None):
    st.header("When do we speak ? (hour & day)")
    hh = tables['by_hour'].copy()
    if media_filter:
        hh = hh[hh['media_type'].isin(media_filter)]
    st.subheader("By broadcast hour")
    st.altair_chart(line_hour(hh), use_container_width=True)
    st.markdown("""

This chart explores how women’s speaking time varies throughout the broadcast day across radio and television.

- **Morning hours (5–10 a.m.)** show relatively stable and moderate representation, around **28–30%**, reflecting the dominance of male hosts in early talk and news shows.  
- **Midday and early afternoon (12–15h)** mark the **peak of female presence**, reaching up to **35%**, likely due to lifestyle, culture, or magazine programs that feature more diverse presenters and guests.  
- **Evening prime time (18–22h)** sees a **notable decline** in women’s speaking time on both radio and TV, dropping to **25–28%**. This period corresponds to major news, sports, and political debates - traditionally male-dominated genres.  
- After 22h, representation rises slightly again, possibly reflecting entertainment or late-night cultural content.

> Overall, the daily rhythm reveals persistent gendered scheduling: **women speak more during daytime slots** but remain underrepresented during the most visible and high-audience evening programs.
""")


    wd = tables['by_weekday'].copy()
    if media_filter:
        wd = wd[wd['media_type'].isin(media_filter)]
    st.subheader("By week day")
    st.altair_chart(bar_weekday(wd), use_container_width=True)
    st.markdown("""

This chart explores how women’s speaking time is distributed across the days of the week on radio and television.

- **Weekdays (Monday–Friday)** show a **remarkably consistent pattern**, with women’s speaking time remaining close to **30%** on TV and slightly above that on radio.  
  This reflects the structured nature of weekday programming - dominated by news, talk shows, and entertainment formats with limited gender variation.  
- **Radio** maintains a **slightly higher share** of female voices throughout the week, possibly due to a greater diversity of formats (music, magazines, interviews).  
- **Television** stays fairly stable across all days, suggesting that representation is more influenced by program genre than by day of broadcast.  
- **Weekends (Saturday–Sunday)** show a **minor dip** in female presence, perhaps linked to a shift toward sports and commentary - traditionally male-dominated spaces.

> Overall, women’s speaking time remains **steady but persistently below parity** throughout the week, with **radio leading slightly** over television.
""")

