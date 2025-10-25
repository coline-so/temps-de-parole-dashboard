# sections/data_quality.py
import streamlit as st
import pandas as pd
import altair as alt

def render(quality: dict):
    st.header("Data Quality")

    total = quality.get("total_rows", 0)
    missing = quality.get("missing", {})
    invalid = quality.get("invalid", {})
    dups = quality.get("duplicates_intra_chunk", 0)

    st.subheader("Overview")
    c1, c2, c3 = st.columns(3)
    c1.metric("Lignes traitées", f"{total:,}".replace(",", " "))
    c2.metric("Doublons (intra-chunk)", f"{dups:,}".replace(",", " "))
    c3.metric("Règles invalides (total)", f"{sum(invalid.values()):,}".replace(",", " "))

    st.subheader("Missing values (%)")
    if total > 0 and missing:
        miss_df = pd.DataFrame(
            [{"col": k, "missing_pct": (v / total) * 100.0} for k, v in missing.items()]
        ).sort_values("missing_pct", ascending=False)

        chart = alt.Chart(miss_df).mark_bar().encode(
            x=alt.X("missing_pct:Q", title="% missing"),
            y=alt.Y("col:N", sort='-x', title="Colonne"),
            tooltip=["col", "missing_pct"]
        ).properties(width='container', height=300)
        st.altair_chart(chart, use_container_width=True)
    else:
        st.write("—")

    st.subheader("Validation control")
    st.write(
        "- **Negative duration** : values < 0 detected\n"
        "- **Hours outside the interval [0–23]** : invalid hour\n"
        "- **Authorized radio hours [5–23]** ; **TV [10–23]** (based on dataset description)"
    )
    st.json(invalid, expanded=False)

    st.caption("NB : Duplicates are counted **intra-chunk** (estimate). Global deduplication would require a dedicated pass that is more memory-intensive.")
