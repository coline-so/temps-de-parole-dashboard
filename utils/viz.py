import altair as alt
import pandas as pd

def _chart(df: pd.DataFrame):
    return alt.Chart(df).properties(width='container', height=330)


def line_date_media(df: pd.DataFrame):
    base = _chart(df)

    hover = alt.selection_point(on='mouseover', fields=['date'], nearest=True, empty='none')

    line = (
        base
        .mark_line()
        .encode(
            x=alt.X('date:T', title='Date'),
            y=alt.Y('wst_pct:Q', title='% of women voices(WST%)'),
            color=alt.Color('media_type:N', title='Media'),
            tooltip=['date:T', 'media_type:N', alt.Tooltip('wst_pct:Q', title='%')]
        )
    )

    points = (
        base
        .mark_circle(size=60)
        .encode(
            x='date:T',
            y='wst_pct:Q',
            color='media_type:N',
            opacity=alt.condition(hover, alt.value(1), alt.value(0))
        )
    )

    rule = (
        base
        .mark_rule()
        .encode(x='date:T')
        .transform_filter(hover)
    )

    return (line + points + rule).add_params(hover).interactive()

def small_multiples_date_media(df: pd.DataFrame, y_field: str, y_title: str):
    base = alt.Chart(df).properties(width=280, height=200)
    chart = (
        base
        .mark_line()
        .encode(
            x=alt.X('date:T', title='Date'),
            y=alt.Y(f'{y_field}:Q', title=y_title),
            color=alt.Color('media_type:N', legend=None)
        )
        .facet(column=alt.Column('media_type:N', title=None))
        .resolve_scale(y='independent')
        .interactive()
    )
    return chart


def bar_channels(df: pd.DataFrame, topn: int = 25):
    d = df.sort_values('wst_pct', ascending=False).head(topn)
    return (
        _chart(d)
        .mark_bar()
        .encode(
            x=alt.X('wst_pct:Q', title='% of women voices'),
            y=alt.Y('channel_name:N', sort='-x', title='Channel / Station'),
            color=alt.Color('media_type:N', title='Media'),
            tooltip=['channel_name:N', 'media_type:N',
                     alt.Tooltip('wst_pct:Q', title='% women'),
                     alt.Tooltip('music_pct:Q', title='% music')]
        )
        .interactive()
    )

def bar_pub(df: pd.DataFrame):
    df = df.copy()
    if 'is_public_channel' in df.columns:
        df['is_public_channel'] = df['is_public_channel'].map({True: 'Public', False: 'Privé'}).astype('category')

    sel = alt.selection_point(fields=['is_public_channel'], name='select_pub', empty='all')

    chart = (
        alt.Chart(df)
        .add_params(sel)
        .mark_bar()
        .encode(
            x=alt.X('wst_pct:Q', title='% of women voices'),
            y=alt.Y('is_public_channel:N', title='Service'),
            color=alt.condition(sel, 'media_type:N', alt.value('lightgray'), title='Media'),
            opacity=alt.condition(sel, alt.value(1), alt.value(0.5)),
            tooltip=['is_public_channel:N', 'media_type:N', alt.Tooltip('wst_pct:Q', title='% women')]
        )
        .properties(width='container', height=300)
        .interactive()
    )

    return chart, sel


def line_hour(df: pd.DataFrame):
    return (
        _chart(df)
        .mark_line(point=True)
        .encode(
            x=alt.X('hour:O', title='Broadcast time'),
            y=alt.Y('wst_pct:Q', title='% of women voices'),
            color=alt.Color('media_type:N', title='Media'),
            tooltip=['hour:O', 'media_type:N', alt.Tooltip('wst_pct:Q', title='%')]
        )
        .interactive()
    )

def bar_weekday(df: pd.DataFrame):
    order = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
    return (
        _chart(df)
        .mark_bar()
        .encode(
            x=alt.X('week_day:N', sort=order, title='Day of the week'),
            y=alt.Y('wst_pct:Q', title='% of women voices'),
            color=alt.Color('media_type:N', title='Media'),
            tooltip=['week_day:N', 'media_type:N', alt.Tooltip('wst_pct:Q', title='%')]
        )
        .interactive()
    )
