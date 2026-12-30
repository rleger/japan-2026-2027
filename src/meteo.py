# -*- coding: utf-8 -*-
"""Relève la prévision Open-Meteo de chaque étape et met à jour les pictogrammes (WX) de content_meteo.py.

    python3 meteo.py            relève, compare à la dernière valeur du guide, affiche le détail horaire des 2 jours à venir
    python3 meteo.py --write    fait de même et réécrit WX et RELEVE

Les mentions de froid (COLD) et les consignes (NOTES) se relisent à la main, puis `python3 mobile.py` reconstruit le guide.
Les jours passés ne sont pas modifiés."""
import json, math, re, sys, time, urllib.error, urllib.request
from datetime import datetime, timedelta, timezone
import content_meteo as MT

PLACES = {
    "Tokyo": (35.70, 139.77), "Matsumoto": (36.24, 137.97), "Takayama": (36.14, 137.25), "Shirakawa-gō": (36.26, 136.91), "Ise": (34.49, 136.71),
    "Kumano": (33.84, 135.77), "Kii-Katsuura": (33.62, 135.94), "Kōya-san": (34.21, 135.59), "Kyoto": (35.00, 135.77), "Kurama": (35.12, 135.77),
}
# étape affichée par jour, puis les autres lieux traversés ce jour-là
STAGES = {
    "2026-12-30": ["Matsumoto"], "2026-12-31": ["Takayama", "Matsumoto"], "2027-01-01": ["Shirakawa-gō", "Takayama"], "2027-01-02": ["Ise", "Takayama"],
    "2027-01-03": ["Kumano", "Ise"], "2027-01-04": ["Kumano"], "2027-01-05": ["Kii-Katsuura", "Kumano"], "2027-01-06": ["Kōya-san", "Kii-Katsuura"],
    "2027-01-07": ["Kyoto"], "2027-01-08": ["Kyoto", "Kurama"], "2027-01-09": ["Kyoto", "Tokyo"], "2027-01-10": ["Tokyo"],
}
MONTHS = {12: "décembre", 1: "janvier"}


def icon(c):
    if c <= 0: return "sun"
    if c <= 2: return "partly"
    if c == 3: return "cloud"
    if c <= 48: return "fog"
    if 71 <= c <= 77 or c in (85, 86): return "snow"
    return "storm" if c >= 95 else "rain"


def rnd(x): return math.floor(x + 0.5)


def fetch():
    lat, lon = (",".join(str(p[i]) for p in PLACES.values()) for i in (0, 1))
    url = (f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&timezone=Asia%2FTokyo&forecast_days=12"
           "&daily=temperature_2m_max,temperature_2m_min,precipitation_sum,snowfall_sum,weathercode"
           "&hourly=temperature_2m,precipitation,snowfall,snow_depth,weathercode,wind_gusts_10m")
    for n in range(6):
        try:
            with urllib.request.urlopen(url, timeout=12) as r: return dict(zip(PLACES, json.load(r)))
        except (urllib.error.URLError, OSError, ValueError) as e:
            print("essai", n + 1, e, file=sys.stderr); time.sleep(3)
    sys.exit("Open-Meteo injoignable : rien n'a été modifié.")


def main():
    data, now = fetch(), datetime.now(timezone(timedelta(hours=9)))
    today, new = now.date().isoformat(), dict(MT.WX)
    print("date        lieu           icône    min   max  pluie mm  neige cm  sol cm")
    for d, places in STAGES.items():
        for n, pl in enumerate(places):
            day = data[pl]["daily"]
            if d < today or d not in day["time"]: continue
            i, h = day["time"].index(d), data[pl]["hourly"]
            lo, hi, c = day["temperature_2m_min"][i], day["temperature_2m_max"][i], day["weathercode"][i]
            depth = h["snow_depth"][h["time"].index(d + "T12:00")] or 0
            old = MT.WX[d][:3] if n == 0 else ""
            print(f"{d}  {pl:13}  {icon(c):7} {lo:5} {hi:5}  {day['precipitation_sum'][i]:8} {day['snowfall_sum'][i]:9} {depth * 100:7.0f}  {'avant : ' + str(old) if old else ''}")
            if n == 0: new[d] = (icon(c), rnd(lo), rnd(hi), "prev")
    print("\nDétail par 3 h : heure, °C, mm, cm de neige, rafales km/h")
    for d in sorted(STAGES)[:]:
        if not today <= d <= (now.date() + timedelta(days=2)).isoformat(): continue
        for pl in STAGES[d]:
            h = data[pl]["hourly"]
            row = []
            for i, t in enumerate(h["time"]):
                if t.startswith(d) and int(t[11:13]) % 3 == 0 and int(t[11:13]) >= 6:
                    row.append(f"{t[11:13]}h {h['temperature_2m'][i]:.0f}° {sum(h['precipitation'][i:i + 3]):.1f}mm {sum(h['snowfall'][i:i + 3]):.1f}cm {h['wind_gusts_10m'][i]:.0f}")
            print(d, pl, "|", " | ".join(row))
    if "--write" in sys.argv:
        src = open(MT.__file__, encoding="utf-8").read()
        body = "".join(f'    "{d}": ("{v[0]}", {v[1]}, {v[2]}, "{v[3]}"),\n' for d, v in new.items())
        src = re.sub(r"^WX = \{\n.*?^\}\n", lambda m: "WX = {\n" + body + "}\n", src, count=1, flags=re.S | re.M)
        label = f"{'1er' if now.day == 1 else now.day} {MONTHS[now.month]} {now.year}"
        src = re.sub(r'^RELEVE = ".*"$', f'RELEVE = "{label}"', src, count=1, flags=re.M)
        open(MT.__file__, "w", encoding="utf-8").write(src)
        print("\ncontent_meteo.py mis à jour,", label)


if __name__ == "__main__":
    main()
