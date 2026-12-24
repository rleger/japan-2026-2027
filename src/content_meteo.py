# -*- coding: utf-8 -*-
"""Pictogrammes météo du programme. Valeurs de départ, visibles hors ligne ; le guide les remplace par la prévision
Open-Meteo dès qu'il y a du réseau.

Sources : JMA, prévision à 7 jours (Tokyo, publiée le 23 déc. à 17 h ; Nagano/Matsumoto, le 24 à 11 h, heure du Japon)
jusqu'au 31 décembre ; au-delà, normales de janvier 1991-2020 (JMA : Takayama, Shirakawa, Obata pour Ise, Shingū pour
Kumano et Katsuura, Kōya-san, Kyoto, Tokyo)."""

# date -> (pictogramme, min °C, max °C, "prev" ou "norm")
WX = {
    "2026-12-27": ("partly", 1, 8, "prev"), "2026-12-28": ("partly", 1, 10, "prev"), "2026-12-29": ("partly", 2, 12, "prev"),
    "2026-12-30": ("cloud", -3, 4, "prev"),
    "2026-12-31": ("snow", -5, 3, "norm"), "2027-01-01": ("snow", -4, 3, "norm"), "2027-01-02": ("partly", 0, 10, "norm"),
    "2027-01-03": ("partly", 4, 12, "norm"), "2027-01-04": ("partly", 4, 12, "norm"), "2027-01-05": ("partly", 4, 12, "norm"),
    "2027-01-06": ("cloud", -4, 3, "norm"), "2027-01-07": ("partly", 2, 9, "norm"), "2027-01-08": ("partly", 2, 9, "norm"),
    "2027-01-09": ("partly", 2, 9, "norm"), "2027-01-10": ("partly", 1, 10, "norm"),
}
# endroits plus froids que le reste du voyage : date -> (niveau, mention)
COLD = {
    "2026-12-30": (1, "Froid : gel la nuit"),
    "2026-12-31": (2, "Grand froid : neige, -10 °C la nuit"),
    "2027-01-01": (2, "Grand froid : neige, -10 °C la nuit"),
    "2027-01-02": (1, "Matin glacial à Takayama"),
    "2027-01-04": (1, "Sentier gelé par endroits"),
    "2027-01-06": (1, "Kōya-san : froid, verglas possible"),
    "2027-01-08": (1, "Plus froid à Kurama"),
}
LABEL = dict(sun="ciel clair", partly="soleil et nuages", cloud="nuageux", fog="brouillard", rain="pluie", snow="neige", storm="orage")
_C = '<path class="wc" d="M7 19a4.2 4.2 0 0 1-.5-8.4 5.6 5.6 0 0 1 10.8-1.2A4.8 4.8 0 0 1 17 19z"/>'
_CU = '<path class="wc" d="M7 15.5a4.2 4.2 0 0 1-.5-8.4 5.6 5.6 0 0 1 10.8-1.2 4.8 4.8 0 0 1-.3 9.6z"/>'
SYMBOLS = dict(
    sun='<circle class="ws" cx="12" cy="12" r="4.6"/><path class="wr" d="M12 2.5v2.4M12 19.1v2.4M2.5 12h2.4M19.1 12h2.4M5.3 5.3 7 7M17 17l1.7 1.7M18.7 5.3 17 7M7 17l-1.7 1.7"/>',
    partly='<circle class="ws" cx="9" cy="8.5" r="3.8"/><path class="wr" d="M9 1.6v1.6M2.1 8.5h1.6M4.1 3.6l1.2 1.2M13.9 3.6l-1.2 1.2"/><path class="wc" d="M9.5 20.5a3.7 3.7 0 0 1-.4-7.4 4.9 4.9 0 0 1 9.4-1 4.2 4.2 0 0 1-.3 8.4z"/>',
    cloud=_C,
    fog=_CU + '<path class="wd" d="M5 18.6h14M8 21.6h8"/>',
    rain=_CU + '<path class="wd" d="m8.5 18-1 3M12.7 18l-1 3M16.9 18l-1 3"/>',
    snow=_CU + '<path class="wf" d="M7.8 19h.01M12 18.4h.01M16.2 19h.01M9.9 21.8h.01M14.1 21.8h.01"/>',
    storm=_CU + '<path class="wr" d="m12.8 15.5-2.6 3.6h3.4L11 22.6"/>',
)
