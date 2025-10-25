import streamlit as st
import pandas as pd

from utils.agg import aggregate_all
from sections import intro, overview, time_of_day, channels, holidays, conclusions, data_quality

st.set_page_config(page_title="Speaking time", layout="wide")


@st.cache_data(show_spinner=True)
def get_tables():
    return aggregate_all()


tables = get_tables()
meta = tables.get("meta", {})


default_from = (
    pd.to_datetime(meta.get("date_min")).date()
    if meta.get("date_min")
    else pd.Timestamp.today().date()
)
default_to = (
    pd.to_datetime(meta.get("date_max")).date()
    if meta.get("date_max")
    else pd.Timestamp.today().date()
)

with st.sidebar:
    st.header("Filtres")
    media = st.multiselect("Média", ["radio", "tv"], default=["radio", "tv"])

    
    date_from = st.date_input("Date min", value=default_from)
    date_to = st.date_input("Date max", value=default_to)

    pub = st.selectbox("Type de chaîne", ["Toutes", "Public", "Privé"], index=0)

    
    metric_choice = st.selectbox(
        "Variable",
        ["WST% (parole femmes)", "Part musique"],
        index=0,
    )

    st.caption("Source : INA via data.gouv")


intro.render(meta)

overview.render(
    tables,
    media,
    (date_from, date_to),
    pub if pub != "Toutes" else None,
    metric_choice,
)

time_of_day.render(tables, media)
channels.render(tables, media, pub if pub != "Toutes" else None, topn=30)
holidays.render()
conclusions.render()

# Data Quality (exigence du sujet)
data_quality.render(tables.get("quality", {}))

st.markdown("---")
st.markdown(
    "**Quality & limitations**: automatic detection, global aggregations; possible bias by voice gender, "
    "program type, and time slot. Loading in chunks for good performance."
)
