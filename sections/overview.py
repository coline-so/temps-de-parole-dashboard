import streamlit as st
import pandas as pd
from utils.viz import line_date_media, bar_pub, small_multiples_date_media

def render(tables: dict, media_filter: list[str] | None, date_range: tuple | None, public_only: str | None, metric_choice: str):
    st.header("Overview")

    dm = tables['date_media'].copy()
    dm['date'] = pd.to_datetime(dm['date'], errors='coerce')

    if metric_choice.startswith("WST%"):
        y_field, y_title = "wst_pct", "% of women voices (WST%)"
    else:
        y_field, y_title = "music_pct", "% of music"

    if media_filter:
        dm = dm[dm['media_type'].isin(media_filter)]

    if date_range and all(date_range):
        date_from = pd.Timestamp(date_range[0])
        date_to   = pd.Timestamp(date_range[1])
        dm = dm[(dm['date'] >= date_from) & (dm['date'] <= date_to)]

    dm_for_line = dm.copy()
    if y_field != "wst_pct":
        dm_for_line["wst_pct"] = dm_for_line[y_field]

    st.subheader("Evolution (global)")
    st.altair_chart(line_date_media(dm_for_line), use_container_width=True)
    st.write("""The chart shows a gradual upward trend in the percentage of women’s speaking time (WST%) across French radio and television between 1995 and 2019.
    However, several key patterns stand out:

Radio: women’s voices consistently represent less than 30% of total speaking time for most of the period, with strong fluctuations. This likely reflects the dominance of male hosts and commentators in talk programs.

Television: from the early 2010s onward, TV shows a slight but clearer increase, often reaching or exceeding 35%. This coincides with the diversity and gender representation initiatives launched by the French media regulator (CSA, now Arcom).

Overall comparison: despite progress, gender parity is still far from achieved by the end of the period, women account for only about one third of total speaking time on average.

Variability: short-term spikes might correspond to special events (elections, social debates, major news coverage) that temporarily shift airtime distribution.

In summary, the data suggests a slow but steady improvement in women’s visibility in French broadcast media, with television slightly ahead of radio in achieving more balanced representation.""")

    st.subheader("Evolution")
    st.altair_chart(small_multiples_date_media(dm, y_field=y_field, y_title=y_title), use_container_width=True)

    st.subheader("Public vs Private")
    pb = tables['by_pub'].copy()
    if media_filter:
        pb = pb[pb['media_type'].isin(media_filter)]
    

    chart_pub, sel_pub = bar_pub(pb)
    st.altair_chart(chart_pub, use_container_width=True)

    c1, c2, c3 = st.columns(3)
    if not dm.empty and dm['date'].notna().any():
        last_ts = dm['date'].max()  
        snap = dm[dm['date'] == last_ts] 

        radio_val = snap[snap['media_type'] == 'radio'][y_field].mean()
        tv_val    = snap[snap['media_type'] == 'tv'][y_field].mean()
        gap       = (tv_val - radio_val) if pd.notna(tv_val) and pd.notna(radio_val) else None

        label = "WST%" if y_field == "wst_pct" else "% music"
        c1.metric(
            f"Radio - last date",
            f"{radio_val:.1f}%" if pd.notna(radio_val) else "-",
            help=f"{label} - {str(last_ts.date())}"
        )
        c2.metric(
            f"TV - last date",
            f"{tv_val:.1f}%" if pd.notna(tv_val) else "-",
            help=f"{label} - {str(last_ts.date())}"
        )
        c3.metric(
            "Difference TV - Radio",
            f"{gap:+.1f} pts" if gap is not None else "-"
        )
    else:
        c1.metric("Radio - last date", "-")
        c2.metric("TV - last date", "-")
        c3.metric("Difference TV - Radio", "-")
    st.markdown("""The comparison between **public** and **private** broadcasters highlights distinct patterns in gender representation:

- **Public media** (France Télévisions, Radio France, etc.) consistently show **higher percentages of women’s speaking time**, often exceeding 30–35%.  
  This aligns with the public service mission to promote diversity and gender balance on air.  
- **Private media** tend to have **slightly lower shares**, particularly on television, where commercial programming often favors male-dominated genres (sports, political debates, talk shows).  
- On the most recent data, the **radio sector performs slightly better** than TV in terms of female voice share (31% vs. 29.9%), although both remain below parity.  
- The small gap (about **1 percentage point**) shows that **progress toward equality is broadly similar** across both ownership types, but still incomplete.

> In short, **public broadcasters lead modestly in gender representation**, reflecting institutional commitments to equality, while private outlets still lag slightly behind.
""")

