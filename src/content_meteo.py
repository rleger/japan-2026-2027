# -*- coding: utf-8 -*-
"""Pictogrammes météo du programme. Valeurs de départ, visibles hors ligne ; le guide les remplace par la prévision
Open-Meteo dès qu'il y a du réseau.

Source : Open-Meteo, relevé chaque matin du voyage par meteo.py."""

# date du dernier relevé
RELEVE = "31 décembre 2026"

# date -> (pictogramme, min °C, max °C, "prev" ou "norm")
WX = {
    "2026-12-27": ("partly", 0, 8, "prev"),
    "2026-12-28": ("sun", 0, 10, "prev"),
    "2026-12-29": ("partly", 2, 11, "prev"),
    "2026-12-30": ("partly", -3, 4, "prev"),
    "2026-12-31": ("rain", -3, 5, "prev"),
    "2027-01-01": ("snow", -4, 4, "prev"),
    "2027-01-02": ("partly", 2, 7, "prev"),
    "2027-01-03": ("rain", 1, 6, "prev"),
    "2027-01-04": ("partly", 1, 9, "prev"),
    "2027-01-05": ("cloud", 3, 9, "prev"),
    "2027-01-06": ("snow", -7, 0, "prev"),
    "2027-01-07": ("rain", -3, 6, "prev"),
    "2027-01-08": ("cloud", -3, 6, "prev"),
    "2027-01-09": ("sun", -2, 10, "prev"),
    "2027-01-10": ("partly", 0, 9, "prev"),
}
# endroits plus froids que le reste du voyage : date -> (niveau, mention)
COLD = {
    "2026-12-30": (1, "Froid : -3 °C la nuit"),
    "2026-12-31": (2, "Gel le matin, -3 °C ; pluie dès 15 h environ"),
    "2027-01-01": (2, "Pluie tôt le matin, puis forte neige"),
    "2027-01-02": (2, "Neige à Takayama : vérifier le train"),
    "2027-01-04": (1, "Sentier gelé par endroits"),
    "2027-01-06": (2, "Kōya-san : gel toute la journée, -7 °C le matin"),
    "2027-01-08": (1, "Gel à Kurama : -6 °C le matin"),
}
# consignes liées à la prévision, en tête de « Pratique » : (chapitre, jour) -> texte
NOTES = {
    ("alpes", "31"): "Temps sec jusqu'en milieu d'après-midi, quelques gouttes dès 15 h environ, puis pluie continue le soir : prendre un parapluie dès la sortie en vieille ville. Sol gelé possible le matin.",
    ("alpes", "1<sup>er</sup>"): "<b>Pluie tôt le matin, qui tourne à la neige entre 9 h et midi, puis forte neige</b> : 15 à 20 cm attendus dans la journée, sur 40 à 55 cm déjà au sol, avec des rafales à 70 ou 80 km/h. Veste et chaussures imperméables, être en avance au car du retour de 14 h, et vérifier le matin auprès de Nohi Bus que les cars circulent.",
    ("alpes", "2"): "<b>Neige à Takayama dans la nuit du 1er au 2 et le matin du 2</b>, 5 à 8 cm en ville, davantage en montagne. La veille au soir, demander à la gare ou à l'hôtel si le Hida 6 circule ; s'il est supprimé, appeler Takada Travel avant de quitter l'hôtel.",
    ("koya", "6"): "Kōya-san le 6 : gel toute la journée (-7 à 0 °C), quelques flocons possibles.",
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
