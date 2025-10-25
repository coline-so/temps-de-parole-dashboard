# EFREI — Temps de musique & de parole (Femmes/Hommes) — TV & Radio (France)

Projet **Streamlit** basé **exclusivement** sur la ressource détaillée (\~110 Mo) :
**« Temps de musique et temps de parole des hommes et des femmes à la TV et à la radio »**.

- Source : data.gouv.fr — INA (Licence Ouverte 2.0)
- Colonnes : media_type, channel_code, channel_name, is_public_channel, date, week_day, school_holiday_zones, civil_holiday, hour, male_duration, female_duration, music_duration

## Lancer
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

> Au premier lancement, l'app télécharge **un seul CSV** via `/datasets/r/db598503-d6e5-4e89-8214-167bd239d9e9` et construit des **agrégations** en streaming (chunks) pour assurer des performances confortables.

## Structure
```
app.py
utils/
  io.py        # téléchargement + lecture en chunks
  agg.py       # agrégations par date, heure, service, statut public/privé, etc.
  viz.py       # graphiques Altair
sections/
  intro.py
  overview.py
  time_of_day.py
  channels.py
  holidays.py
  conclusions.py
requirements.txt
```

## Métriques clés
- **WST%** = female_duration / (female_duration + male_duration) × 100
- **Part musique** = music_duration / (female+male+music) × 100
- KPIs et graphiques filtrables par **média** (radio/tv), **période**, **public/privé**, **chaîne**, **jour de semaine**, **heure**.

