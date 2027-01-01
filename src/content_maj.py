# -*- coding: utf-8 -*-
"""Mise à jour du 24 décembre 2026 (guide mobile, mode Allibert) : guide privé à Tokyo le 28, Nara remplacé par une
deuxième journée à Kyoto, frise alignée sur les horaires du dossier Allibert. Le carnet PDF v7 garde l'ancien programme."""

import content_meteo as MT

GEN = MT.RELEVE

# ---------------------------------------------------------------- 28 décembre : journée guidée à Tokyo
DAY28 = dict(
    title="Tokyo avec un guide",
    head=[("GUIDE", "toute la journée"), ("RENDEZ-VOUS", "heure et lieu à confirmer"), ("MARCHE", "environ 10 km"), ("NUIT", "Tokyo")],
    sections=[
        ("LA JOURNÉE", "<b>Un guide nous accompagne toute la journée.</b> L'heure, le lieu de rendez-vous et le programme restent à noter ici dès qu'ils sont confirmés. Le parcours ci-dessous n'est pas réservé : c'est notre base de discussion avec le guide, le vieux Tokyo plutôt que les grands classiques."),
        ("MATIN", "Le Sensō-ji le plus tôt possible : la porte Kaminarimon et sa lanterne rouge de 700 kg, l'encens devant le pavillon principal. Petit-déjeuner dans un kissaten, ces cafés à l'ancienne d'Asakusa, puis les ateliers d'artisans de Kuramae ou la rue des ustensiles de Kappabashi."),
        ("APRÈS-MIDI", "Le sanctuaire de Nezu et son tunnel de torii vermillon, puis la colline de Yanaka : temples de quartier, ateliers, maisons de bois, et le cimetière où repose Tokugawa Yoshinobu, le dernier shogun."),
        ("SOIR", "Coucher de soleil depuis l'escalier Yūyake Dandan, au-dessus de Yanaka Ginza, petite rue commerçante d'avant-guerre. Pour finir, le marché d'Ameya-Yokochō à Ueno, en pleine effervescence avant le Nouvel An."),
    ],
    pratique=[
        "À confirmer avec le guide : heure et lieu de rendez-vous, numéro de téléphone, durée, et ce qui est compris (transports, repas, entrées).",
        "Profiter du guide pour ce qui est difficile seuls : une petite table sans menu traduit, un atelier d'artisan, les usages du Nouvel An.",
        "Plusieurs musées ferment de la fin décembre au 1er ou 2 janvier : la journée est pensée en extérieur.",
    ],
    coince="Guide malade ou en retard : l'appeler, puis suivre le même parcours à pied, il se fait sans réservation. Métro Ginza de Suehirochō (à 4 min de l'hôtel) jusqu'à Asakusa pour commencer.",
)

# ---------------------------------------------------------------- 8 janvier : deuxième journée à Kyoto
DAY8 = dict(
    title="Kyoto, de Kurama aux ruelles de Nishijin",
    head=[("MARCHE", "Kurama → Kibune, 4 km en montagne, puis 5 km en ville"), ("TRAJETS", "train Eizan, 31 min"), ("NUIT", "Kyoto")],
    photos=[("jp_c05_0.jpg", "Kurama-dera"), ("jp_c05_1.jpg", "Les lanternes du sanctuaire de Kibune")],
    sections=[
        ("MATIN", "Le petit train Eizan monte dans les cèdres jusqu'à Kurama. Montée à pied au Kurama-dera, temple de montagne, puis le sentier des racines jusqu'à Kibune et son sanctuaire aux escaliers bordés de lanternes rouges : environ 1 h 20 de marche, 2 h 30 avec les pauses. Neige possible au sol."),
        ("APRÈS-MIDI", "Retour en ville vers Nishijin, le quartier des tisserands. Le Hōkyō-ji, « temple des poupées », ouvre exceptionnellement ses salles à partir de ce 8 janvier (Kyō no fuyu no tabi). Puis le Daitoku-ji, vaste ensemble zen presque vide en janvier, et son jardin sec du Daisen-in. Bain au Funaoka Onsen, sentō de 1923."),
        ("SOIR", "Premier soir de la fête Tōka Ebisu au sanctuaire Ebisu de Kyoto, près de Gion : les commerçants viennent chercher leur branche de bambou porte-bonheur, avec des stands dans la rue. Ouvert jusqu'à 23 h. Dîner d'obanzai à Kiyamachi, à dix minutes."),
    ],
    pratique=[
        "Rien à réserver, la journée se règle sur la météo. Partir vers 8 h 15 pour être à Kurama à l'ouverture du pavillon principal (9 h à 16 h 15, entrée de la montagne 500 yens).",
        "Sentier de racines et de marches : chaussures de marche, et petits crampons s'il a neigé. À éviter après la pluie ou à la tombée du jour. Aucun avis de fermeture trouvé au 24 décembre ; l'état du sentier se vérifie le matin même.",
        "Hōkyō-ji : 10 h à 16 h 30, dernière entrée 16 h, 800 yens. Daisen-in : 9 h à 16 h 30. Voir les deux suppose de quitter Kibune vers 12 h 30 ; sinon, en choisir un.",
    ],
    table="Obanzai, la cuisine familiale de Kyoto, ou aburi-mochi grillés au charbon devant le sanctuaire Imamiya, à côté du Daitoku-ji.",
    repere="Ebisu, dieu des marchands et des pêcheurs, serait un peu sourd : après la prière, on va frapper doucement au panneau de bois sur le côté du sanctuaire pour qu'il entende.",
    trajet=[
        ("vers 8 h 15", "Hôtel → Demachiyanagi", "JR jusqu'à Tōfuku-ji puis Keihan, cartes IC ; horaire exact à vérifier dans Navitime la veille", "30 min environ", "L"),
        ("vers 9 h 00", "Demachiyanagi → Kurama", "train Eizan, 470 yens, sans réservation", "31 min", "L"),
        ("vers 9 h 45", "Kurama → Kibune", "à pied par le Kurama-dera et le sentier des racines", "2 h 30 avec les pauses", ""),
        ("vers 12 h 30", "Kibune → Demachiyanagi", "30 min à pied (2 km) ou bus jusqu'à la gare de Kibuneguchi, puis train Eizan", "1 h 15", "L"),
        ("vers 14 h 00", "Demachiyanagi → Nishijin", "bus ou taxi", "15 à 20 min", "L"),
        ("vers 18 h 30", "Nishijin → Gion-Shijō", "bus ou taxi ; le sanctuaire Ebisu est à 6 min à pied de la gare Keihan de Gion-Shijō", "30 min", "L"),
    ],
    coince="Neige, verglas ou pluie sur le sentier : renoncer à la traversée, voir Kibune seul en train et à pied par la route, ou inverser la journée et commencer par le Daitoku-ji et Nishijin. Mauvais temps toute la journée : marché de Nishiki, Nijō-jō et Sanjūsangen-dō, tous à l'abri.",
    options=[
        ("Ōhara, à la place de Kurama", "Vallée paysanne au nord de la ville : le Sanzen-in et ses jardins de mousse, calmes en hiver ; bus 17, 1 h."),
        ("La pagode du Tō-ji de l'intérieur", "Le rez-de-chaussée de la pagode de 55 m ouvre du 8 janvier au 18 mars, 8 h 30 à 17 h, 1 200 yens ; à 15 min à pied de l'hôtel."),
        ("Sanji Chion-ji", "Ancien couvent impérial, ouvert exceptionnellement du 8 janvier au 18 mars, 10 h à 16 h 30, 800 yens ; portes peintes par Maruyama Ōkyo. Métro Imadegawa."),
    ],
)

RB8 = dict(
    title="Journée libre à Kyoto",
    plan=[
        ("Notre choix", "Le roadbook propose Nara ce jour-là. Nous restons à Kyoto : rien n'était réservé, il n'y a donc rien à annuler."),
        ("Fushimi Inari", "S'il n'a pas été vu la veille avec le guide : gare JR Inari, juste en face de l'entrée. Compter 1h à 1h30, ou 2h à 2h30 jusqu'à Yotsutsuji. Accès libre et gratuit, y compris le soir."),
        ("Repas", "Petit-déjeuner à l'hôtel, déjeuner et dîner libres."),
    ],
    suggestions=[], eat=[], warnings=[], pages=[42, 43, 44],
)

KYOTO_WINTER = "https://ja.kyoto.travel/specialopening/winter"
NEW_ADDR = [
    dict(kind="voir", name="Kurama-dera et le sentier de Kibune (鞍馬寺, 貴船)", area="Kyoto", zone="Kurama", what="Temple de montagne dans les cèdres, puis sentier de racines jusqu'au sanctuaire de Kibune et ses lanternes rouges : environ 1 h 20 de marche, plus les pauses. Montée 500 yens. Chaussures de marche, crampons s'il a neigé.",
         address="1074 Kurama-honmachi, Sakyō-ku, Kyoto", website="", maps="Kurama-dera Kyoto", hours="Pavillon principal 9:00 à 16:15 ; état du sentier à vérifier le matin même", booking="sans réservation", day="8 janvier (matin)", source="https://www.jalan.net/news/article/591406/"),
    dict(kind="voir", name="Kyoto Ebisu-jinja (京都ゑびす神社), fête Tōka Ebisu", area="Kyoto", zone="Gion", what="La grande fête des commerçants, du 8 au 12 janvier 2027 : branches de bambou porte-bonheur, stands, foule de Kyotoïtes. Le 8 est le premier soir, plus calme que les 9 et 10.",
         address="Yamato-ōji-dōri Shijō-sagaru, Higashiyama-ku, à 6 min à pied de Gion-Shijō", website="", maps="Kyoto Ebisu Shrine", hours="Le 8 janvier jusqu'à 23:00 ; le 9 toute la nuit", booking="entrée libre", day="8 janvier (soir)", source="https://ja.kyoto.travel/event/single.php?event_id=3869"),
    dict(kind="voir", name="Hōkyō-ji (宝鏡寺), le temple des poupées", area="Kyoto", zone="Nishijin", what="Ancien couvent de princesses impériales, connu pour sa collection de poupées. Ouverture exceptionnelle du 8 janvier au 28 février 2027 (Kyō no fuyu no tabi), 800 yens.",
         address="Teranouchi-dōri Horikawa-higashi-iru, Kamigyō-ku, Kyoto", website=KYOTO_WINTER, maps="Hokyoji Temple Kyoto Kamigyo", hours="10:00 à 16:30, dernière entrée 16:00", booking="sans réservation", day="8 janvier (après-midi)", source=KYOTO_WINTER),
]
# adresses de Nishijin et du nord : passent du 9 au 8 janvier
MOVE_TO_8 = ("Daitoku-ji", "Café Sarasa", "Kanei (", "Kazariya", "Aizenkōbō", "Funaoka Onsen")

# frise : horaires du dossier Allibert ; (titre, nuit, étiquettes)
TIMELINE = {
    "28 déc.": ("Tokyo avec un guide", "Tokyo", [("people", "guide toute la journée", "t"), ("walk", "10 km environ", "w")]),
    "30 déc.": ("Train pour les Alpes, Matsumoto", "Matsumoto", [("train", "Azusa 9 à 9 h 00, 2 h 39", "t"), ("walk", "douves du château et vieille ville, 5 km", "w")]),
    "31 déc.": ("Takayama, le réveillon", "Takayama", [("bus", "car à 9 h 55, 2 h 30", "t"), ("walk", "vieille ville, 5 km", "w")]),
    "1er janv.": ("Shirakawa-gō", "Takayama", [("bus", "cars à 9 h 35 et 14 h 00", "t"), ("walk", "village et point de vue, 4 km", "w")]),
    "2 janv.": ("Vers Ise", "Ise", [("train", "Hida 6 à 9 h 36, Rapid Mie à 12 h 37", "t"), ("walk", "Gekū, 3 km", "w")]),
    "3 janv.": ("Naikū à l'aube, route de la côte", "Kawayu Onsen", [("walk", "Naikū, 3 km", "w"), ("car", "voiture à 10 h, 4 h environ", "r")]),
    "4 janv.": ("Kumano Kodo", "Kawayu Onsen", [("bus", "30 min", "t"), ("walk", "10 km, 4 h 30, bains", "w")]),
    "6 janv.": ("Kōya-san, puis Osaka", "Osaka", [("car", "Kōya 3 h 30, Namba 2 h, rendue avant 18 h", "r"), ("walk", "Okunoin, Garan, 5 km", "w")]),
    "7 janv.": ("Kyoto avec un guide", "Kyoto", [("train", "Osaka → Kyoto, 30 min", "t"), ("people", "guide à 10 h à l'hôtel", "t"), ("walk", "10 à 12 km", "w")]),
    "8 janv.": ("Kyoto, Kurama et Nishijin", "Kyoto", [("train", "train Eizan, 31 min", "t"), ("walk", "9 km dont 4 en montagne", "w")]),
    "9 janv.": ("Kyoto, shinkansen, Tokyo", "Tokyo", [("walk", "Ginkaku-ji, Nishiki, 6 km", "w"), ("train", "Nozomi 36 à 17 h 01, 2 h 14", "t")]),
}

CHECK_NEW = ("28 déc.", "Guide de Tokyo : confirmer le rendez-vous", "Heure, lieu, nom et téléphone du guide, durée, langue, prix et ce qui est compris. À noter dans Papiers avant de partir : ces informations ne sont pas encore dans ce guide.", "B", "c-maj-guide-tokyo")

MATSUMOTO_PM = ("Arrivée à Matsumoto à 11 h 39, bagages au Dormy Inn (400 m, sortie est). Déjeuner de soba, puis le tour des douves du château noir : il est fermé du 29 au 31 décembre, jardin intérieur compris, "
                "et se regarde de l'extérieur, avec le pont rouge et les Alpes derrière par temps clair. Ensuite le quartier des entrepôts blancs de Nakamachi et la ruelle Nawate-dōri le long de la rivière. "
                "Le plan de ville Allibert est dans la fiche du jour.")

KOYA_ROUTE = [
    ("7 h 15", "Hotel Urashima → Kushimoto → Shirahama → Wakayama", "conseillé : bateau, puis route 42 et voies rapides de la côte", "3 h 30 à 4 h en tout", ""),
    ("fin de matinée", "Wakayama → Katsuragi-Nishi → Kōya-san", "voie rapide Keinawa, puis route 480, montée de 800 m, verglas possible", "compris", ""),
    ("ou bien", "Shingū → Hongū → Totsukawa → Gojō → Kōya-san", "route 168, seulement si elle est ouverte et sèche ; ne pas suivre un GPS qui proposerait la 371 par Ryūjin", "3 h 40 en tout", ""),
]
KOYA_CHOICE = ("<b>Choisir la route la veille au soir.</b> Par défaut, la côte (conseil du roadbook). La 168 seulement si elle est annoncée ouverte et sans gel : son col a été fermé pour verglas le 9 février 2026, "
               "et un éboulement l'a coupée à Totsukawa du 29 juin au 22 août 2026, avec une circulation alternée ensuite. État à vérifier sur "
               '<a href="https://www.vill.totsukawa.lg.jp/road_information/index.php">la page routes de Totsukawa</a> (en japonais) ou auprès de la réception de l\'hôtel. ')

FIXES = [
    ("Kyoto les 7 et 8 avec Nara", "Kyoto les 7 et 8"),
    ("(Kamakura le 29, Nara le 8)", "(Kamakura le 29, Kurama le 8)"),
    ("pratique pour le train de Nara le 8 et le shinkansen le 9", "pratique pour les trains et le shinkansen du 9"),
    ("Kyoto, Nara, et une dernière journée à Tokyo", "Kyoto, et une dernière journée à Tokyo"),
    ("Okunoin, Fushimi Inari, Nara. Des étapes", "Okunoin, Fushimi Inari, Kurama. Des étapes"),
    ("Guide à Haneda le 27 à 19 h 55 ;", "Guide à Haneda le 27 à 19 h 55 ; guide à Tokyo le 28 (heure à confirmer) ;"),
    # Kōya-san le 6 : la côte d'abord (conseil du roadbook), la 168 seulement si elle est ouverte et sèche
    ("Route 42 jusqu'à Shingū, puis la 168 remonte toute la vallée du Kumano, par Hongū, les gorges de Totsukawa et le pont suspendu de Tanize, jusqu'à Gojō ; voie rapide Keinawa (gratuite) jusqu'à Kudoyama, puis la route 480 monte à Kōya-san, 800 m plus haut. "
     "Seul itinéraire d'hiver : la 371 par Ryūjin est fermée la nuit, exige des chaînes et était coupée par un éboulement en 2026.",
     "Deux routes possibles. <b>Par la côte, conseillée par Allibert en hiver</b> : route 42 et voies rapides par Shirahama, Tanabe et Wakayama, puis voie rapide Keinawa jusqu'à la sortie Katsuragi-Nishi, 3 h 30 à 4 h. "
     "<b>Par la vallée, plus belle mais plus risquée</b> : la 168 par Hongū et les gorges de Totsukawa jusqu'à Gojō, 3 h 40 en tout ; elle passe un col à 800 m, fermé pour verglas le 9 février 2026. "
     "Dans les deux cas, la route 480 monte à Kōya-san, 800 m plus haut : elle peut être verglacée. Ne pas prendre la 371 par Ryūjin en hiver."),
    ("départ vers Kōya par la 168 le 6", "départ vers Kōya le 6 par la côte, ou par la 168 si elle est ouverte et sèche"),
    ("le grand sanctuaire d'Ise avant la foule", "le grand sanctuaire d'Ise à l'aube, quand il est le moins fréquenté"),
    ("La capitale impériale, juste après la foule du Nouvel An", "La capitale impériale, après les fêtes du Nouvel An"),
    ("juste après la cohue du Nouvel An. Le 7", "après les fêtes ; les grands sites restent très touristiques, c'est indiqué chaque jour. Le 7"),
    ("la rue marchande d'époque Edo qui mène au sanctuaire intérieur, en fin d'après-midi quand la foule du Nouvel An décroît", "une rue marchande reconstituée dans le style d'Edo, très touristique et encore bondée en fin d'après-midi pendant les fêtes"),
    ("guide version 7.2", f"guide version 7.3, mise à jour du {MT.RELEVE}"),
]


def apply(A, C, E, AL, AR, DJ, G, DM, chapters):
    """Applique la mise à jour aux contenus, avant le rendu."""
    days = {(ch["key"], d["num"]): d for ch in chapters for d in ch["days"]}
    days[("tokyo", "28")].update(DAY28)
    days[("kyoto", "8")].update(DAY8)
    k = C.KYOTO
    k.update(title="Kyoto", intro="Deux jours pleins à Kyoto et une dernière journée avant le train, juste après la cohue du Nouvel An. Le 7 avec un guide, de Fushimi Inari à Gion ; le 8 à notre rythme, "
             "la montagne de Kurama le matin, les ruelles de Nishijin et les temples zen l'après-midi, une fête de quartier le soir.",
             map_caption="Kyoto et Osaka. Distances : gare de Kyoto → Fushimi Inari 3 km (JR 5 min) ; gare → Gion 3 km ; Osaka → Kyoto 43 km (train rapide 30 min) ; Kyoto → Tokyo 514 km (Nozomi 2 h 15).")
    loc = k["locals"]
    loc["title"] = "Kyoto, côté habitants"
    loc["taste"] = [t for t in loc["taste"] if "Nara" not in t[1]]
    loc["anecdotes"] = [t for t in loc["anecdotes"] if "Nara" not in t]
    k["plans"].update(title="Higashiyama, à pied", right=None)
    A.COVER["stops"] = [s for s in A.COVER["stops"] if s != "Nara"]
    A.TIMELINE["rows"] = [(r[0],) + TIMELINE[r[0]] + (r[4],) if r[0] in TIMELINE else r for r in A.TIMELINE["rows"]]
    E.DAY_PLACE["2027-01-08"] = ("Kyoto", 35.00, 135.77)
    E.TEXT_FIXES.extend(FIXES)
    AL.CHECK_ITEMS.append(CHECK_NEW)
    # château de Matsumoto fermé du 29 au 31 décembre
    AL.SECTION_OVERRIDES[("tokyo", "30")][1] = ("APRÈS-MIDI", MATSUMOTO_PM)
    AL.TRAJET_OVERRIDES[("tokyo", "30")][3] = ("après-midi", "Tour des douves, Nakamachi, Nawate-dōri", "à pied depuis l'hôtel ; château vu de l'extérieur, fermé du 29 au 31 décembre", "3 h", "")
    AL.PRATIQUE_OVERRIDES[("tokyo", "30")].insert(0, "<b>Le château de Matsumoto est fermé du 29 au 31 décembre</b>, donjon et jardin intérieur (Honmaru) compris. Le parc et les douves restent en accès libre : c'est de là que la vue est la plus belle.")
    rb30 = AR.RB_DAYS["2026-12-30"]
    rb30["warnings"] = ["Château fermé du 29 au 31 décembre, ce que le roadbook ne signale pas : le voir depuis les douves."] + [w for w in rb30["warnings"] if not w.startswith("Château :")]
    # Kōya-san le 6 janvier : deux routes
    AL.TRAJET_OVERRIDES[("koya", "6")][:3] = KOYA_ROUTE
    AL.PRATIQUE_OVERRIDES[("koya", "6")].insert(0, KOYA_CHOICE)
    # consignes de la prévision du jour
    for day, note in MT.NOTES.items():
        AL.PRATIQUE_OVERRIDES[day].insert(0, f"{note} (Prévision du {MT.RELEVE.rsplit(' ', 1)[0]}.)")
    AR.RB_DAYS["2027-01-08"] = RB8
    AR.RB_DAYS["2026-12-28"]["plan"].insert(0, ("Notre choix", "Le roadbook laisse la journée libre ; nous la passons avec un guide. Les suggestions du roadbook ci-dessous peuvent servir de base au programme."))
    # magazine : notes et repères sur Nara retirés
    DJ.DJ_DAY_NOTES[:] = [n for n in DJ.DJ_DAY_NOTES if n["date"] != "2027-01-08" or n["title"].startswith("Tō-ji")]
    for n in DJ.DJ_DAY_NOTES:
        if n["title"].startswith("Tō-ji à l'aube"):
            n["title"] = "Tō-ji à l'aube, avant le train de Kurama"
            n["text"] = n["text"].replace(", au retour de Nara", "")
    DJ.DJ_CHAPTER["kyoto"] = [n for n in DJ.DJ_CHAPTER["kyoto"] if n["page"] < 96 or n["page"] > 107]
    # adresses
    G.GUIDE = [g for g in G.GUIDE if g["area"] != "Nara"] + NEW_ADDR
    for g in G.GUIDE:
        if g["name"].startswith(MOVE_TO_8): g["day"] = "8 janvier"
        if g["name"].startswith("Byodo-in"): g.update(what="Pavillon du Phénix, celui de la pièce de 10 yens, et maisons de thé d'Uji, sur la ligne JR Nara au sud de Kyoto. En option.", day="")
    # cartes
    DM.SIDE = [s for s in DM.SIDE if "nara" not in s]
    DM.EXCURSIONS = tuple(x for x in DM.EXCURSIONS if x != "nara")
    for s in DM.STAYS:
        if s["n"] == 8: s["side"] = "guide le 7 ; Kurama et Nishijin le 8"
        if s["n"] == 1: s["side"] = "guide le 28 ; option Kamakura le 29"
    DM.DAYS["2027-01-08"] = dict(legs=[("kyoto", None)], night="kyoto", label="Kyoto : Kurama et Kibune, puis Nishijin")
    DM.DAYS["2026-12-28"]["label"] = "Tokyo, journée avec un guide"
    # journée du 29 décembre (écrite le matin même)
    import content_29, content_meteo
    content_29.apply(days, A, AR, G, DM, content_meteo.WX)
    content_29.apply9(days, A, AL)
