import streamlit as st
from utils.viz import bar_channels

def render(tables: dict, media_filter: list[str]|None, only_public: str|None, topn:int=25):
    st.header("Channels & stations")
    ch = tables['by_channel'].copy()
    if media_filter:
        ch = ch[ch['media_type'].isin(media_filter)]
    if only_public == "Public":
        ch = ch[ch['is_public_channel'] == True]
    elif only_public == "Privé":
        ch = ch[ch['is_public_channel'] == False]

    st.altair_chart(bar_channels(ch, topn=topn), use_container_width=True)
    st.markdown("""

This chart compares how different TV channels and radio stations perform in terms of women’s speaking time.

- **Radio stations** such as **Chérie FM** and **Nostalgie** appear among the **top performers**, with women representing close to **50%** of total speaking time.  
  These results are likely influenced by music programming, where presenter speaking time is shorter and more balanced across genders.  
- On the television side, **M6** and **TF1** rank near the top, suggesting a relatively higher presence of female hosts or contributors in entertainment and magazine-style programs.  
- In contrast, **news-oriented channels** like **I-Télé/CNews** and **France 3** display lower percentages, reflecting the persistent gender imbalance in political or current affairs content.  
- **TV5 Monde** and **Comédie+** also remain below the 30% mark, reinforcing how genre and editorial focus strongly influence representation levels.

> Overall, the disparities between channels highlight that **gender equality varies more by content type than by medium**, with **music and entertainment outlets leading**, while **news and commentary remain predominantly male spaces**.
""")

