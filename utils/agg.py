import pandas as pd
import numpy as np
from .io import read_chunks

USECOLS = [
    "media_type","channel_code","channel_name","is_public_channel",
    "date","week_day","school_holiday_zones","civil_holyday","hour",
    "male_duration","female_duration","music_duration"
]

def _ensure_col(df, name, default):
    if name not in df.columns:
        df[name] = default

def _to_bool_series(s):
    return (
        s.astype(str)
         .str.strip()
         .str.lower()
         .map({"true": True, "false": False})
         .fillna(False)
         .astype(bool)
    )

def _prep_chunk(df: pd.DataFrame) -> pd.DataFrame:
    d = df.copy()

    _ensure_col(d, "school_holiday_zones", "")
    _ensure_col(d, "civil_holyday", False)

    if "media_type" in d: d["media_type"] = d["media_type"].astype("category")
    if "channel_name" in d: d["channel_name"] = d["channel_name"].astype("category")

    if "is_public_channel" in d:
        d["is_public_channel"] = _to_bool_series(d["is_public_channel"])

    if "civil_holiday" in d:
        d["civil_holyday"] = _to_bool_series(d["civil_holyday"])

    if "hour" in d:
        d["hour"] = pd.to_numeric(d["hour"], errors="coerce").astype("Int64")

    d["date"] = pd.to_datetime(d.get("date"), errors="coerce")

    for c in ["male_duration","female_duration","music_duration"]:
        d[c] = pd.to_numeric(d.get(c), errors="coerce").fillna(0.0)

    d["spoken_total"] = d["male_duration"] + d["female_duration"]
    d["total_all"] = d["spoken_total"] + d["music_duration"]

    d["wst_pct"] = np.where(d["spoken_total"] > 0, d["female_duration"] / d["spoken_total"] * 100.0, np.nan)
    d["music_pct"] = np.where(d["total_all"] > 0, d["music_duration"] / d["total_all"] * 100.0, np.nan)

    d["date"] = d["date"].dt.date
    return d

def _finalize(df, keys):
    agg = (
        df.groupby(keys)  
          .agg(
              female_duration=("female_duration","sum"),
              male_duration=("male_duration","sum"),
              spoken_total=("spoken_total","sum"),
              music_duration=("music_duration","sum"),
              total_all=("total_all","sum"),
          )
          .reset_index() 
    )
    agg["wst_pct"] = np.where(agg["spoken_total"]>0, agg["female_duration"]/agg["spoken_total"]*100, np.nan)
    agg["music_pct"] = np.where(agg["total_all"]>0, agg["music_duration"]/agg["total_all"]*100, np.nan)
    return agg

def aggregate_all():
    g_date_media = []
    g_hour = []
    g_channel = []
    g_pub = []
    g_weekday = []

    date_min, date_max = None, None

    for chunk in read_chunks(usecols=USECOLS, chunksize=250_000):
        d = _prep_chunk(chunk)

        if d["date"].notna().any():
            cmin, cmax = d["date"].min(), d["date"].max()
            date_min = cmin if date_min is None else min(date_min, cmin)
            date_max = cmax if date_max is None else max(date_max, cmax)

        p = d.groupby(["date","media_type"]).agg(
            female_duration=("female_duration","sum"),
            male_duration=("male_duration","sum"),
            spoken_total=("spoken_total","sum"),
            music_duration=("music_duration","sum"),
            total_all=("total_all","sum"),
        ).reset_index()
        p["wst_pct"] = np.where(p["spoken_total"]>0, p["female_duration"]/p["spoken_total"]*100, np.nan)
        p["music_pct"] = np.where(p["total_all"]>0, p["music_duration"]/p["total_all"]*100, np.nan)
        g_date_media.append(p)

        h = d.groupby(["hour","media_type"]).agg(
            female_duration=("female_duration","sum"),
            male_duration=("male_duration","sum"),
            spoken_total=("spoken_total","sum"),
            music_duration=("music_duration","sum"),
            total_all=("total_all","sum"),
        ).reset_index()
        h["wst_pct"] = np.where(h["spoken_total"]>0, h["female_duration"]/h["spoken_total"]*100, np.nan)
        h["music_pct"] = np.where(h["total_all"]>0, h["music_duration"]/h["total_all"]*100, np.nan)
        g_hour.append(h)

        c = d.groupby(["channel_name","media_type","is_public_channel"]).agg(
            female_duration=("female_duration","sum"),
            male_duration=("male_duration","sum"),
            spoken_total=("spoken_total","sum"),
            music_duration=("music_duration","sum"),
            total_all=("total_all","sum"),
        ).reset_index()
        c["wst_pct"] = np.where(c["spoken_total"]>0, c["female_duration"]/c["spoken_total"]*100, np.nan)
        c["music_pct"] = np.where(c["total_all"]>0, c["music_duration"]/c["total_all"]*100, np.nan)
        g_channel.append(c)

        pb = d.groupby(["is_public_channel","media_type"]).agg(
            female_duration=("female_duration","sum"),
            male_duration=("male_duration","sum"),
            spoken_total=("spoken_total","sum"),
            music_duration=("music_duration","sum"),
            total_all=("total_all","sum"),
        ).reset_index()
        pb["wst_pct"] = np.where(pb["spoken_total"]>0, pb["female_duration"]/pb["spoken_total"]*100, np.nan)
        g_pub.append(pb)

        wd = d.groupby(["week_day","media_type"]).agg(
            female_duration=("female_duration","sum"),
            male_duration=("male_duration","sum"),
            spoken_total=("spoken_total","sum"),
            music_duration=("music_duration","sum"),
            total_all=("total_all","sum"),
        ).reset_index()
        wd["wst_pct"] = np.where(wd["spoken_total"]>0, wd["female_duration"]/wd["spoken_total"]*100, np.nan)
        g_weekday.append(wd)

    dm = pd.concat(g_date_media, ignore_index=True)
    by_hour = pd.concat(g_hour, ignore_index=True)
    by_channel = pd.concat(g_channel, ignore_index=True)
    by_pub = pd.concat(g_pub, ignore_index=True)
    by_weekday = pd.concat(g_weekday, ignore_index=True)

    date_media = _finalize(dm, ["date","media_type"]).sort_values(["date","media_type"])
    by_hour = _finalize(by_hour, ["hour","media_type"]).sort_values(["media_type","hour"])
    by_channel = _finalize(by_channel, ["channel_name","media_type","is_public_channel"]).sort_values("wst_pct", ascending=False)
    by_pub = _finalize(by_pub, ["is_public_channel","media_type"])
    by_weekday = _finalize(by_weekday, ["week_day","media_type"])

    meta = {"date_min": str(date_min) if date_min else None, "date_max": str(date_max) if date_max else None}
    return {
        "date_media": date_media,
        "by_hour": by_hour,
        "by_channel": by_channel,
        "by_pub": by_pub,
        "by_weekday": by_weekday,
        "meta": meta
    }
