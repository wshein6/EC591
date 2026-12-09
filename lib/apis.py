"""Live data: World Bank API (WDI, WGI, country metadata) and IMF DataMapper.

Each call is cached for 24 hours. On success the result is also saved to
data/snapshot/; if a later call fails, the saved copy is used and a notice is
recorded so the page can say so.
"""
from __future__ import annotations

import datetime as dt
import json
import os

import pandas as pd
import requests

from .config import SNAPSHOT

WB = "https://api.worldbank.org/v2"
IMF = "https://www.imf.org/external/datamapper/api/v1"
TTL = 24 * 3600
TIMEOUT = 30

# Pages read these to show 'using saved copy' notices.
NOTICES: list[str] = []   # plain-language notes shown to viewers (never raw API errors)
ERRORS: dict[str, str] = {}  # technical detail, shown only on the Data checks page
# code -> {"updated": ..., "accessed": ..., "live": bool}
META: dict[str, dict] = {}


def _cache(fn):
    try:
        import streamlit as st
        from streamlit.runtime import exists
        if exists():
            return st.cache_data(ttl=TTL, show_spinner=False)(fn)
    except Exception:
        pass
    import functools
    return functools.lru_cache(maxsize=None)(fn)


def _snap_path(kind: str, code: str):
    p = SNAPSHOT / kind
    p.mkdir(parents=True, exist_ok=True)
    return p / f"{code.replace('/', '_')}.csv", p / f"{code.replace('/', '_')}.meta.json"


def _save(kind, code, df, meta):
    try:
        csv, mj = _snap_path(kind, code)
        df.to_csv(csv, index=False)
        mj.write_text(json.dumps(meta))
    except Exception:
        pass  # read-only deploys: snapshot is optional


def _load(kind, code):
    csv, mj = _snap_path(kind, code)
    if csv.exists():
        meta = json.loads(mj.read_text()) if mj.exists() else {}
        return pd.read_csv(csv), meta
    return None, {}


def _offline() -> bool:
    return os.environ.get("VN_APP_OFFLINE") == "1"


# ---------------------------------------------------------------- World Bank
def _wb_get(path: str, params: dict):
    params = {"format": "json", "per_page": 20000, **params}
    out, page, meta = [], 1, {}
    while True:
        r = requests.get(f"{WB}/{path}", params={**params, "page": page}, timeout=TIMEOUT)
        r.raise_for_status()
        js = r.json()
        if not isinstance(js, list) or len(js) < 2 or js[1] is None:
            msg = js[0].get("message") if isinstance(js, list) and js and isinstance(js[0], dict) else js
            raise ValueError(f"World Bank API returned no data: {msg}")
        meta = js[0]
        out.extend(js[1])
        if page >= int(meta.get("pages", 1)):
            break
        page += 1
    return out, meta


@_cache
def _wdi_fetch(code: str, source: str | None, start: int, end: int):
    params = {"date": f"{start}:{end}"}
    if source:
        params["source"] = source
    rows, meta = _wb_get(f"country/all/indicator/{code}", params)
    df = pd.DataFrame(
        {
            "iso3": [r["countryiso3code"] or r["country"]["id"] for r in rows],
            "country": [r["country"]["value"] for r in rows],
            "year": [int(r["date"]) for r in rows],
            "value": [r["value"] for r in rows],
        }
    ).dropna(subset=["value"])
    return df, meta.get("lastupdated", "")


def wdi(code: str, start: int = 1960, end: int | None = None, source: str | None = None,
        alt_codes: tuple = ()) -> pd.DataFrame:
    """All economies + aggregates for one indicator: iso3, country, year, value."""
    end = end or dt.date.today().year
    tried = [(code, source)] + [(c, s) for c, s in alt_codes]
    last_err = None
    if not _offline():
        for c, s in tried:
            try:
                df, updated = _wdi_fetch(c, s, start, end)
                meta = {"updated": updated, "accessed": dt.date.today().isoformat(), "code": c, "live": True}
                _save("wb", code, df, meta)
                META[code] = meta
                return df
            except Exception as e:  # try next code / fall back
                last_err = e
    df, meta = _load("wb", code)
    if df is not None:
        meta["live"] = False
        META[code] = meta
        NOTICES.append(f"World Bank {code}: live update unavailable; showing data saved on {meta.get('accessed', '?')}.")
        if last_err is not None:
            ERRORS[f"World Bank {code}"] = str(last_err)[:300]
        return df
    META[code] = {"live": False, "missing": True}
    NOTICES.append(f"World Bank {code}: live update unavailable and no saved copy yet.")
    if last_err is not None:
        ERRORS[f"World Bank {code}"] = str(last_err)[:300]
    return pd.DataFrame(columns=["iso3", "country", "year", "value"])


@_cache
def _countries_fetch():
    rows, _ = _wb_get("country", {})
    return pd.DataFrame(
        {
            "iso3": [r["id"] for r in rows],
            "name": [r["name"] for r in rows],
            "region": [r["region"]["value"] for r in rows],
            "region_id": [r["region"]["id"] for r in rows],
            "income": [r["incomeLevel"]["value"] for r in rows],
            "capital": [r["capitalCity"] for r in rows],
        }
    )


def countries() -> pd.DataFrame:
    """World Bank country metadata. Real economies have region_id != 'NA'."""
    if not _offline():
        try:
            df = _countries_fetch()
            _save("wb", "_countries", df, {"accessed": dt.date.today().isoformat()})
            return df
        except Exception:
            pass
    df, _ = _load("wb", "_countries")
    if df is not None:
        return df
    return pd.DataFrame(columns=["iso3", "name", "region", "region_id", "income", "capital"])


def economies() -> set[str]:
    c = countries()
    return set(c.loc[c["region_id"] != "NA", "iso3"])


# ---------------------------------------------------------------- IMF WEO
@_cache
def _imf_fetch(code: str, isos: tuple):
    r = requests.get(f"{IMF}/{code}/{'/'.join(isos)}", timeout=TIMEOUT)
    r.raise_for_status()
    vals = r.json().get("values", {}).get(code, {})
    rows = [(iso, int(y), v) for iso, d in vals.items() for y, v in d.items() if v is not None]
    return pd.DataFrame(rows, columns=["iso3", "year", "value"])


def imf(code: str, isos: list[str]) -> pd.DataFrame:
    key = f"{code}_{'_'.join(isos)}"
    if not _offline():
        try:
            df = _imf_fetch(code, tuple(isos))
            meta = {"accessed": dt.date.today().isoformat(), "live": True}
            _save("imf", key, df, meta)
            META[f"IMF:{code}"] = meta
            return df
        except Exception:
            pass
    df, meta = _load("imf", key)
    if df is not None:
        META[f"IMF:{code}"] = {**meta, "live": False}
        NOTICES.append(f"IMF {code}: live update unavailable; showing data saved on {meta.get('accessed', '?')}.")
        return df
    NOTICES.append(f"IMF {code}: live update unavailable and no saved copy yet.")
    return pd.DataFrame(columns=["iso3", "year", "value"])


def stamp(code: str, label: str = "World Bank WDI") -> str:
    """Source caption: 'Source: World Bank WDI, CODE; updated X; accessed Y'."""
    m = META.get(code) or META.get(f"IMF:{code}") or {}
    bits = [f"Source: {label}, {m.get('code', code)}"]
    if m.get("updated"):
        bits.append(f"updated {m['updated']}")
    if m.get("accessed") and not m.get("note"):
        bits.append(f"accessed {m['accessed']}")
    if m and not m.get("live", True):
        bits.append(m.get("note") or "saved copy")
    return "; ".join(bits)


# ---------------------------------------------------------------- World Bank PIP
PIP = "https://api.worldbank.org/pip/v1/pip"


@_cache
def _pip_fetch(isos: tuple, povline: float, ppp: int):
    r = requests.get(PIP, params={"country": ",".join(isos), "year": "all", "povline": povline,
                                  "ppp_version": ppp, "format": "json"}, timeout=60)
    r.raise_for_status()
    df = pd.DataFrame(r.json())
    keep = [c for c in ["country_code", "country_name", "reporting_year", "reporting_level", "welfare_type",
                        "headcount", "gini", "survey_comparability"] if c in df.columns]
    return df[keep].rename(columns={"country_code": "iso3", "reporting_year": "year"})


def pip(isos: list[str], povline: float = 2.15, ppp: int = 2017) -> pd.DataFrame:
    """Poverty headcount by survey year (no interpolation)."""
    key = f"pip_{povline}_{ppp}_{'_'.join(isos)}"
    if not _offline():
        try:
            df = _pip_fetch(tuple(isos), povline, ppp)
            meta = {"accessed": dt.date.today().isoformat(), "live": True}
            _save("pip", key, df, meta)
            META[key] = meta
            return df
        except Exception:
            pass
    df, meta = _load("pip", key)
    if df is not None:
        META[key] = {**meta, "live": False}
        NOTICES.append(f"World Bank PIP: live update unavailable; showing data saved on {meta.get('accessed', '?')}.")
        return df
    NOTICES.append("World Bank PIP: live update unavailable and no saved copy yet.")
    return pd.DataFrame(columns=["iso3", "year", "headcount"])
