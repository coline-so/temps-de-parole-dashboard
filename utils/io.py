import requests, io, pandas as pd

RESOURCE_UUID = "db598503-d6e5-4e89-8214-167bd239d9e9"

def download_bytes() -> bytes:
    url = f"https://www.data.gouv.fr/fr/datasets/r/{RESOURCE_UUID}"
    r = requests.get(url, timeout=120)
    r.raise_for_status()
    return r.content

def read_chunks(usecols=None, chunksize: int = 250_000):
    raw = download_bytes()
    for enc in [None, "latin-1"]:
        try:
            return pd.read_csv(io.BytesIO(raw), usecols=usecols, chunksize=chunksize, encoding=enc)
        except UnicodeDecodeError:
            continue
    return pd.read_csv(io.BytesIO(raw), usecols=usecols, chunksize=chunksize)
