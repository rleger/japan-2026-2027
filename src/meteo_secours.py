# -*- coding: utf-8 -*-
"""Prévision de secours MET Norway (api.met.no) quand Open-Meteo est au quota : min, max, pluie en mm et temps par lieu et par jour.
Affiche seulement ; reporter à la main dans WX, COLD et NOTES de content_meteo.py."""
import json,urllib.request as u,datetime as d
from concurrent.futures import ThreadPoolExecutor as T
L=dict(Takayama=(36.14,137.25,560),Ise=(34.49,136.71,10),Kawayu=(33.83,135.75,90),Katsuura=(33.63,135.94,5),Koya=(34.21,135.58,820),Kyoto=(35.01,135.77,50),Kurama=(35.12,135.77,250),Tokyo=(35.69,139.77,10))
def f(k):
    a,b,h=L[k];r=u.Request(f'https://api.met.no/weatherapi/locationforecast/2.0/compact?lat={a}&lon={b}&altitude={h}',headers={'User-Agent':'weather-check/1.0'})
    return k,json.load(u.urlopen(r,timeout=30))
with T(4) as p:
  for k,j in p.map(f,L):
    print(k,j['properties']['meta']['updated_at']);D={}
    for t in j['properties']['timeseries']:
        x=d.datetime.fromisoformat(t['time'].replace('Z','+00:00'))+d.timedelta(hours=9);q=t['data'];n=q.get('next_1_hours') or q.get('next_6_hours')
        e=D.setdefault(x.strftime('%m-%d'),[[],0,[]]);i=q['instant']['details'];e[0].append(i['air_temperature'])
        if n:e[1]+=n['details'].get('precipitation_amount',0);e[2].append(f"{x.hour}:{n['summary']['symbol_code'].replace('_','')[:12]}")
    for z,e in D.items(): print(' ',z,min(e[0]),max(e[0]),round(e[1],1),' '.join(e[2][::3]))
