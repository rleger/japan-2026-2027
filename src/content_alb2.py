# -*- coding: utf-8 -*-
"""Dossier de voyage Allibert reçu le 8 décembre 2026 (convocation du 1er décembre, liste des hébergements,
liste des prestations, liste des activités, plans annexes). Données saisies à la main depuis les PDF.
Les éléments remis sur place (enveloppe, vouchers, billets) font foi en cas de différence."""

RECEIVED = "dossier Allibert du 1er décembre 2026, reçu le 8 décembre"
DOSSIER = "T7J40LQCQ000"
DEPART_REF = "T7J40L, Le grand tour du Japon"

CONTACTS = [
    ("Takada Travel, partenaire local francophone", "+81 6-6195-9799", "du lundi au samedi, 9 h à 18 h (heure du Japon) ; aussi sur WhatsApp", "tel:+81661959799"),
    ("Urgence sur place, francophone, 24 h/24", "+81 80 3866 4265", "WhatsApp uniquement, urgences seulement", "https://wa.me/818038664265"),
    ("Allibert, urgence le jour du départ", "+33 4 76 45 50 10", "laisser sonner longtemps, les renvois d'appel mettent du temps", "tel:+33476455010"),
    ("Camille de Farcy, conseillère Allibert", "+33 5 34 44 55 73", "ou l'espace de discussion MyAllibert", "tel:+33534445573"),
    ("Allibert Trekking, standard", "+33 4 76 45 50 50", "Chapareillan, 255 rue de Longifan, 38530", "tel:+33476455050"),
]
ASSISTANCE = [
    ("Romain : La Médicale, contrat AV285896", "01 41 85 96 17", "assistance 24 h/24, 7 j/7 (assurance hors Allibert)", "tel:+33141859617"),
    ("Claudie : Helsana, contrat 100717251", "+41 58 340 16 11", "assistance 24 h/24, 7 j/7 (assurance hors Allibert)", "tel:+41583401611"),
]

ENVELOPE = [
    "Remise par le guide à l'arrivée à Haneda (hall des arrivées, pancarte à notre nom), le 27 décembre à 19 h 55.",
    "Deux cartes IC rechargeables créditées de 5 000 yens (29 €) chacune : métros, bus, trains locaux dans tout le Japon. Le solde n'est pas remboursé : le dépenser avant le départ (konbini, distributeurs).",
    "Un pocket wifi pour 15 jours, livré au premier hôtel.",
    "Les billets de train (Azusa 9, Hida 6, Rapid Mie 9, Nozomi 36), les réservations Alpico et Nohi Bus (fiche A4 à montrer aux chauffeurs), le voucher Toyota et la traduction officielle du permis.",
    "Les récapitulatifs d'hébergements et vouchers. En cas de perte des billets, il faut les racheter : les photographier dès réception.",
    "Les billets JR peuvent être modifiés une fois gratuitement, à un guichet JR.",
]

# (date, intitulé, départ, arrivée, détail)
PRESTATIONS = [
    ("27 déc.", "Accueil à Haneda par un guide francophone, transfert en transports en commun jusqu'au Nohga Hotel", "19 h 55", "", "hall des arrivées, pancarte à notre nom"),
    ("30 déc.", "Train Express Azusa 9, Shinjuku → Matsumoto", "9 h 00", "11 h 39", "billets dans l'enveloppe ; Dormy Inn à 400 m de la gare, sortie est (côté château)"),
    ("31 déc.", "Alpico Bus, Matsumoto → Takayama", "9 h 55", "12 h 28", "départ Matsumoto Bus Terminal ; eph Takayama à 280 m de la gare, sortie est"),
    ("1er janv.", "Nohi Bus, Takayama → Shirakawa-gō", "9 h 35", "10 h 25", "départ Nohi Bus Center Takayama ; fiche A4 de réservation à montrer au chauffeur"),
    ("1er janv.", "Nohi Bus, Shirakawa-gō → Takayama", "14 h 00", "14 h 50", "départ de l'arrêt de bus de Shirakawa-gō"),
    ("2 janv.", "Train Express Hida 6, Takayama → Nagoya", "9 h 36", "12 h 04", "correspondance à Nagoya"),
    ("2 janv.", "Train Rapid Mie 9, Nagoya → Ise-shi", "12 h 37", "14 h 05", "hôtel Experience Ise Miyamachi à 1,2 km de la gare, taxi recommandé"),
    ("3 janv.", "Voiture de location Toyota, catégorie C2, GPS anglais, réservation 99803989800", "10 h 00", "", "prise à Toyota Rent a Car Ise Ujiyamada Ekimae, 2-1-413-19 Iwabuchi, Ise"),
    ("6 janv.", "Restitution de la voiture", "", "18 h 00 au plus tard", "Toyota Rent a Car Namba Terminal Shop, 1-4-8 Motomachi, Naniwa-ku, Osaka ; plein fait, péages ETC à régler"),
    ("7 janv.", "Journée à Kyoto avec un guide francophone", "10 h 00", "18 h 00", "le guide attend à la réception du Richmond Hotel ; programme à composer avec lui ; entrées, repas et transports à notre charge"),
    ("9 janv.", "Shinkansen Nozomi 36, Kyoto → Tokyo", "17 h 01", "19 h 15", "billets dans l'enveloppe ; puis métro jusqu'à Kokuritsu-Kyōgijō (30 min) ou taxi (15 à 25 min)"),
    ("10 janv.", "Transfert vers Haneda en autonomie (cartes IC)", "", "vol 22 h 55", "métro Ōedo Kokuritsu-Kyōgijō → Daimon, puis monorail Hamamatsuchō → Haneda ; arriver 3 h avant"),
]

CAR = dict(
    resa="99803989800", cat="Toyota Rent a Car, catégorie C2, GPS en anglais",
    pickup=("dimanche 3 janvier, 10 h 00", "Toyota Rent a Car Ise Ujiyamada Ekimae", "2 Chome-1-413-19 Iwabuchi, Ise, Mie 516-0037", "Toyota Rent a Car Ise Ujiyamada Ekimae"),
    ret=("mercredi 6 janvier, 18 h 00 au plus tard", "Toyota Rent a Car Namba Terminal Shop", "1 Chome-4-8 Motomachi, Naniwa-ku, Osaka 556-0016", "Toyota Rent a Car Namba Terminal Shop"),
    docs=["Passeport original", "Permis de conduire original", "Traduction du permis (dans l'enveloppe)", "Voucher Toyota (dans l'enveloppe)"],
    notes=["Péages à régler sur place : demander une carte ETC à l'agence (de plus en plus de péages ne fonctionnent qu'avec), régler le cumul à la restitution ; garder des espèces pour les vieux péages.",
           "Rendre la voiture dans les temps, avec le plein. Pompes : rouge = regular (essence ordinaire), jaune = premium, vert = diesel. « Mantan de onegaishimasu » : le plein, s'il vous plaît.",
           "Règles de circulation (JAF) : https://english.jaf.or.jp/driving-in-japan/traffic-rules"],
)

# Par date : (n° de réservation, check-in, check-out, repas, téléphone, chambre, nom japonais)
HOTEL_RESA = {
    "2026-12-27": ("9104449315972", "à partir de 15 h", "avant 11 h", "petit-déjeuner compris", "03-6206-8580", "King room, 21 m²", "Nohga Hotel Akihabara Tokyo"),
    "2026-12-28": ("9104449315972", "", "avant 11 h le 30", "petit-déjeuner compris", "03-6206-8580", "King room, 21 m²", ""),
    "2026-12-29": ("9104449315972", "", "avant 11 h le 30", "petit-déjeuner compris", "03-6206-8580", "King room, 21 m²", ""),
    "2026-12-30": ("2026110636101589", "à partir de 15 h", "avant 11 h", "petit-déjeuner compris", "0263-33-5489", "Queen room, 16 m²", "天然温泉 あづみの湯 御宿 野乃松本"),
    "2026-12-31": ("9106193474081", "à partir de 15 h", "avant 11 h le 2", "petit-déjeuner compris", "0577-70-8410", "Hollywood twin, 22 m²", "eph 高山"),
    "2027-01-01": ("9106193474081", "", "avant 11 h le 2", "petit-déjeuner compris", "0577-70-8410", "Hollywood twin, 22 m²", ""),
    "2027-01-02": ("254385 (QR code d'enregistrement dans l'enveloppe)", "à partir de 15 h", "avant 11 h", "petit-déjeuner compris", "0596-24-0044", "chambre n° 0930, 28 m²", "Experience 伊勢宮町ホテル"),
    "2027-01-03": ("réservé par nous, hors Allibert", "à partir de 15 h", "avant 11 h le 5", "dîner et petit-déjeuner compris", "0735-42-0033", "", "川湯温泉 冨士屋"),
    "2027-01-04": ("réservé par nous, hors Allibert", "", "avant 11 h le 5", "dîner et petit-déjeuner compris", "0735-42-0033", "", ""),
    "2027-01-05": ("9104449076101", "à partir de 15 h, arriver avant 18 h pour le dîner", "avant 10 h", "dîner et petit-déjeuner compris", "0735-52-1011", "chambre japonaise, aile Sanjōkan, 40 m²", "ホテル浦島"),
    "2027-01-06": ("au nom de LEGER", "à partir de 15 h", "avant 11 h", "petit-déjeuner compris", "06-6136-6300", "Essential double, 24 m²", "The Gate Hotel 大阪"),
    "2027-01-07": ("9104449364227", "à partir de 14 h", "avant 11 h le 9", "petit-déjeuner compris", "075-354-3677", "Superior double, 24 m²", "リッチモンドホテルプレミア京都駅前"),
    "2027-01-08": ("9104449364227", "", "avant 11 h le 9", "petit-déjeuner compris", "075-354-3677", "Superior double, 24 m²", ""),
    "2027-01-09": ("9104449406402", "à partir de 15 h", "avant 11 h", "petit-déjeuner compris", "03-5786-1531", "Standard wide king, 24 m²", "三井ガーデンホテル神宮外苑の杜プレミア"),
}

# Plans remis par Allibert (dossier PLANS ANNEXES), par date : (fichier, légende)
MAPS = {
    "2026-12-30": [("allibert/maps/matsumoto_1.jpg", "Plan Allibert : Matsumoto, plan de ville (recto)"), ("allibert/maps/matsumoto_2.jpg", "Plan Allibert : Matsumoto, autour de la gare, bus et infos (verso)")],
    "2026-12-31": [("allibert/maps/takayama.jpg", "Plan Allibert : Takayama, carte en français")],
    "2027-01-01": [("allibert/maps/shirakawago.jpg", "Plan Allibert : Shirakawa-gō, village d'Ogimachi ; navette pour le point de vue toutes les 20 min de 9 h à 15 h 40, 200 yens (1 €), payable dans le bus")],
    "2027-01-02": [("allibert/maps/ise.jpg", "Plan Allibert : Futami et le rocher des mariés (Meoto Iwa), itinéraire à pied")],
    "2027-01-03": [("allibert/maps/hongu.jpg", "Plan Allibert : région de Hongū, Kumano Kodo")],
    "2027-01-04": [("allibert/maps/hongu.jpg", "Plan Allibert : région de Hongū, Kumano Kodo")],
    "2027-01-05": [("allibert/maps/nachi.jpg", "Plan Allibert : Nachi-san, sanctuaire, pagode, cascade, arrêts de bus et parkings")],
    "2027-01-06": [("allibert/maps/koyasan.jpg", "Plan Allibert : Kōya-san, Okunoin, Garan, Daimon")],
}

CONFLICTS = [
    ("Adresse du Nohga Hotel Akihabara", "La liste Allibert imprime « Kanda-Sakumachō 3-10-1 » ; l'adresse réelle de l'hôtel est 3-10-11 Sotokanda (code postal 101-0021, celui de Sotokanda). Même quartier, 400 m d'écart. Le guide garde Sotokanda."),
    ("Adresse de The Gate Hotel Osaka", "La liste Allibert imprime « Nakanoshima 2-3-18, Kita-ku » alors que la liste des prestations situe l'hôtel « près de la station Shinsaibashi, sortie 1 », comme notre fiche (3-12-14 Minamisenba). À vérifier sur le voucher remis à Haneda ; en cas de doute, appeler le 06-6136-6300."),
    ("Chambre à Hotel Urashima", "Allibert indique une chambre japonaise de 40 m² dans l'aile Sanjōkan (notre fiche disait Nagisakan) ; check-out à 10 h, pas 11 h."),
    ("Restitution de la voiture", "Namba Terminal (Osaka), 18 h au plus tard, et non l'aéroport du Kansai comme prévu dans le programme précédent : la route du 6 janvier a été refaite."),
    ("Dates d'en-tête", "La convocation annonce « du 26 décembre au 9 janvier » et la liste des hébergements « au 10/01/2026 » : coquilles, les prestations couvrent bien jusqu'au 10 janvier 2027."),
]

CHECK_ITEMS = [
    ("Avant le 26 déc.", "Photographier et imprimer la convocation Allibert, le permis et sa traduction", "La traduction officielle arrive dans l'enveloppe à Haneda, mais photographier le permis et le passeport avant de partir. Toyota exige les originaux du passeport et du permis.", "B"),
    ("Avant le 26 déc.", "Enregistrer les numéros Allibert dans les téléphones", "Takada Travel +81 6-6195-9799 (lun. au sam., 9 h à 18 h), urgence WhatsApp +81 80 3866 4265, Camille +33 5 34 44 55 73, assistance La Médicale 01 41 85 96 17 et Helsana +41 58 340 16 11.", "I"),
    ("27 déc.", "À Haneda : photographier chaque billet et voucher de l'enveloppe", "En cas de perte, les billets sont à racheter. Vérifier les horaires imprimés (ce sont eux qui font foi) et le solde des deux cartes IC (5 000 yens chacune).", "B"),
    ("3 janv.", "Agence Toyota à 10 h : passeport, permis, traduction, voucher ; demander une carte ETC", "Toyota Rent a Car Ise Ujiyamada Ekimae, réservation 99803989800. Prévoir des espèces pour les péages anciens.", "B"),
    ("5 janv.", "Arriver à Hotel Urashima avant 18 h", "Dîner compris : au-delà de 18 h, le repas peut être manqué. Check-out le 6 avant 10 h.", "I"),
    ("6 janv.", "Rendre la voiture à Namba Terminal avant 18 h, plein fait", "1-4-8 Motomachi, Naniwa-ku ; régler les péages ETC à l'agence. Quitter Kōya-san avant 15 h.", "B"),
    ("10 janv.", "Vider les cartes IC et poster le pocket wifi avant la sécurité", "Solde des cartes IC non remboursable : konbini, distributeurs ou boutiques de l'aéroport. Le pocket wifi se renvoie dans sa pochette prépayée, à poster avant les contrôles de sécurité (pas de boîte aux lettres après).", "B"),
]

NUMBERS_EXTRA = [
    ("Allibert sur place, Takada Travel (francophone)", "+81 6-6195-9799, lundi au samedi 9 h à 18 h, aussi WhatsApp"),
    ("Allibert, urgence 24 h/24 sur place", "+81 80 3866 4265, WhatsApp uniquement"),
    ("Camille de Farcy, Allibert France", "+33 5 34 44 55 73"),
    ("Toyota Rent a Car, réservation", "n° 99803989800 ; agences Ise Ujiyamada Ekimae et Namba Terminal"),
]

HEAD_OVERRIDES = {
    ("tokyo", "27"): [("TRAJET", "Haneda vers l'hôtel avec le guide Allibert, 40 min")],
    ("tokyo", "30"): [("MARCHE", "Matsumoto l'après-midi, 5 km"), ("TRAJETS", "Azusa 9 à 9 h 00, Shinjuku → Matsumoto 11 h 39"), ("NUIT", "Matsumoto")],
    ("alpes", "31"): [("MARCHE", "vieille ville : 5 km"), ("TRAJETS", "car Alpico 9 h 55 → 12 h 28"), ("NUIT", "Takayama")],
    ("alpes", "1<sup>er</sup>"): [("MARCHE", "village et point de vue : 4 km"), ("TRAJETS", "cars Nohi 9 h 35 et 14 h 00"), ("NUIT", "Takayama")],
    ("alpes", "2"): [("MARCHE", "3 km"), ("TRAJETS", "Hida 6 à 9 h 36, Rapid Mie 9 à 12 h 37, Ise 14 h 05"), ("NUIT", "Ise")],
    ("kumano", "3"): [("MARCHE", "Naikū et Okage Yokochō : 3 km"), ("ROUTE", "voiture à 10 h, Ise → Kawayu : 190 km, 4 h avec les arrêts"), ("NUIT", "Kawayu Onsen")],
    ("koya", "6"): [("MARCHE", "Okunoin aller-retour et le Garan : 5 km"), ("ROUTE", "Katsuura → Kōya 3 h 30, Kōya → Namba 2 h, voiture rendue à 18 h"), ("NUIT", "Osaka")],
    ("retour", "9"): [("MARCHE", "6 km en ville"), ("TRAJETS", "Nozomi 36 à 17 h 01, Tokyo 19 h 15"), ("NUIT", "Tokyo")],
    ("retour", "10"): [("MARCHE", "6 à 8 km"), ("TRAJETS", "Ōedo puis monorail vers Haneda : 45 min"), ("VOL", "Haneda 22 h 55, être là vers 20 h")],
}

TRAJET_OVERRIDES = {
    ("tokyo", "27"): [
        ("19 h 55", "Atterrissage à Haneda, terminal 3", "", "", ""),
        ("vers 20 h 45", "Immigration, douane", "un seul QR code Visit Japan Web, montré deux fois ; retrait de yens au terminal", "45 min", ""),
        ("vers 20 h 45", "Rendez-vous avec le guide Allibert", "hall des arrivées, pancarte à notre nom : il remet l'enveloppe (cartes IC, billets, vouchers, traduction du permis)", "", "O"),
        ("vers 21 h 15", "Haneda → Akihabara avec le guide", "transports en commun (Keikyū puis JR ou métro), cartes IC de l'enveloppe", "40 à 45 min", "L"),
        ("vers 22 h 00", "Nohga Hotel Akihabara", "check-in ; le pocket wifi y est livré", "", ""),
    ],
    ("tokyo", "30"): [
        ("7 h 45", "Hôtel → Shinjuku", "JR Yamanote depuis Akihabara (via Kanda, Chūō rapide) ou métro, valises ; viser la gare 20 min avant", "30 min", "L"),
        ("9 h 00", "Shinjuku → Matsumoto", "Azusa 9, billets Allibert dans l'enveloppe, toutes places réservées", "2 h 39", "O"),
        ("11 h 39", "Gare de Matsumoto → Dormy Inn", "400 m, sortie est (côté château) ; bagages à la réception, chambre à 15 h", "5 min", ""),
        ("après-midi", "Château, Nakamachi, Nawate-dōri", "à pied depuis l'hôtel", "4 h", ""),
    ],
    ("alpes", "31"): [
        ("9 h 30", "Hôtel → Matsumoto Bus Terminal", "à pied, face à la gare (bâtiment Alpico, 1er étage) ; se présenter 15 min avant, valises en soute", "10 min", ""),
        ("9 h 55", "Matsumoto → Hirayu Onsen → Takayama", "car Alpico, réservation Allibert (fiche dans l'enveloppe)", "2 h 33", "O"),
        ("12 h 28", "Gare routière de Takayama → eph Takayama", "280 m, sortie est de la gare", "5 min", ""),
        ("après-midi", "Sanmachi, Higashiyama", "à pied", "4 h", ""),
        ("23 h 30", "Hida Kokubun-ji, puis Sakurayama Hachimangū", "à pied depuis l'hôtel, 10 et 20 min ; cloche de minuit", "", ""),
    ],
    ("alpes", "1<sup>er</sup>"): [
        ("9 h 15", "Hôtel → Nohi Bus Center", "à côté de la gare, 2 min ; fiche A4 Nohi à montrer au chauffeur", "5 min", ""),
        ("9 h 35", "Takayama → Shirakawa-gō", "car Nohi, réservation Allibert", "50 min", "O"),
        ("vers 10 h 40", "Point de vue de Shiroyama", "navette 200 yens (1 €) toutes les 20 min de 9 h à 15 h 40 ; sentier piéton fermé en hiver", "1 h", ""),
        ("vers 11 h 45", "Village d'Ogimachi", "à pied, maisons Wada et Kanda, déjeuner", "2 h", ""),
        ("14 h 00", "Shirakawa-gō → Takayama", "car Nohi, réservation Allibert, arrêt de bus du village", "50 min", "O"),
    ],
    ("alpes", "2"): [
        ("9 h 15", "Hôtel → gare de Takayama", "280 m", "5 min", ""),
        ("9 h 36", "Takayama → Nagoya", "Hida 6 (JR), billets Allibert, places réservées", "2 h 28", "O"),
        ("12 h 04", "Correspondance à Nagoya", "33 min ; quais JR, repérer « Rapid Mie » (quai 12 ou 13 en général, à vérifier sur les panneaux)", "", ""),
        ("12 h 37", "Nagoya → Ise-shi", "Rapid Mie 9 (JR), billets Allibert", "1 h 28", "O"),
        ("14 h 05", "Gare d'Ise-shi → Experience Ise Miyamachi", "1,2 km : taxi recommandé par Allibert avec les valises, ou 15 min à pied ; QR code d'enregistrement dans l'enveloppe", "10 min", ""),
        ("après-midi", "Gekū à pied, puis bus vers le Naikū", "bus 51 ou 55, 15 min, carte IC", "", "L"),
    ],
    ("kumano", "3"): [
        ("5 h 30", "Hôtel → Naikū", "bus 51 ou 55 depuis Ise-shi, renforcés au Nouvel An, 450 à 520 yens (3 €) ; ou taxi", "20 min", "L"),
        ("5 h 50", "Naikū, Okage Yokochō", "à pied", "2 h", ""),
        ("vers 8 h 30", "Naikū → hôtel", "bus ou taxi, récupérer les valises", "30 min", "L"),
        ("vers 9 h 30", "Hôtel → Toyota Rent a Car Ise Ujiyamada Ekimae", "2-1-413-19 Iwabuchi, à côté de la gare Kintetsu d'Ujiyamada ; taxi avec les valises ou 15 min à pied", "15 min", ""),
        ("10 h 00", "Prise de la voiture", "réservation Allibert 99803989800, catégorie C2, GPS anglais ; passeport, permis, traduction, voucher ; demander la carte ETC ; formalités 30 min", "30 min", "O"),
        ("10 h 30", "Ise → Owase → Kumano", "voies rapides Ise, Kisei et Kumano-Owase (sortie Kumano-Ōdomari)", "1 h 45", ""),
        ("vers 12 h 30", "Onigajō, Shichiri Mihama", "promenade, déjeuner", "1 h", ""),
        ("vers 13 h 45", "Kumano → Shingū", "route 42 ; plein, courses, Hayatama Taisha", "1 h 15", ""),
        ("vers 15 h 00", "Shingū → Hongū → Kawayu Onsen", "route 168 puis 311 ; Fujiya au bord de la rivière Ōtō", "50 min", ""),
    ],
    ("koya", "6"): [
        ("7 h 15", "Hotel Urashima → Shingū", "check-out avant 10 h de toute façon ; bateau puis route 42, côte", "40 min", ""),
        ("vers 8 h 00", "Shingū → Hongū → Totsukawa → Gojō", "route 168, 115 km de vallée ; ne pas suivre un GPS qui proposerait la 371 par Ryūjin", "2 h 15", ""),
        ("vers 10 h 15", "Gojō → Kudoyama → Kōya-san", "voie rapide Keinawa (gratuite) puis route 480, montée de 800 m", "45 min", ""),
        ("vers 11 h 00", "Parking de Nakanohashi (Okunoin-mae)", "gratuit, 186 places ; Okunoin à pied, 1 h 30 aller-retour", "", ""),
        ("vers 12 h 40", "Déjeuner shōjin ryōri", "centre du plateau, 5 min en voiture", "50 min", ""),
        ("vers 13 h 40", "Kongōbu-ji, Garan", "parkings municipaux gratuits près du Garan", "1 h 15", ""),
        ("15 h 00 au plus tard", "Kōya-san → Kudoyama → Hashimoto", "route 480, descente de 800 m ; plein à Hashimoto", "50 min", "O"),
        ("vers 16 h 00", "Hashimoto → Osaka Namba", "Keinawa puis voie rapide Hanwa et Hanshin (sortie Namba ou Yuhigaoka), carte ETC ; prévoir 1 h 30 à 1 h 45 avec le trafic du soir", "1 h 30", ""),
        ("avant 18 h 00", "Restitution de la voiture", "Toyota Rent a Car Namba Terminal Shop, 1-4-8 Motomachi, Naniwa-ku (près de la gare Nankai Namba) ; plein fait, péages ETC à régler, état des lieux", "30 min", "O"),
        ("vers 18 h 30", "Namba → The Gate Hotel", "métro Midōsuji, 1 station jusqu'à Shinsaibashi (sortie 1), ou 13 min à pied ; adresse à vérifier sur le voucher", "15 min", "L"),
    ],
    ("retour", "9"): [
        ("8 h 30", "Hôtel → Ginkaku-ji", "bus 5 ou 17 depuis la gare, ou taxi 20 min", "35 min", "L"),
        ("vers 11 h 30", "Ginkaku-ji → Nishiki", "bus, ou 40 min à pied par le palais", "25 min", "L"),
        ("vers 15 h 30", "Nishiki → gare de Kyoto", "métro Karasuma, 5 min ; valises à l'hôtel (500 m de la sortie centrale)", "20 min", "L"),
        ("17 h 01", "Kyoto → Tokyo", "Nozomi 36, billets Allibert, places réservées", "2 h 14", "O"),
        ("19 h 15", "Tokyo → Kokuritsu-Kyōgijō", "métro : Marunouchi jusqu'à Shinjuku-sanchōme puis Ōedo, ou Chūō jusqu'à Sendagaya (JR, 5 min à pied de l'hôtel) ; 30 min ; ou taxi 15 à 25 min", "30 min", "L"),
    ],
    ("retour", "10"): [
        ("9 h 00", "Hôtel → sanctuaire Meiji", "à pied par Gaien-nishi-dōri", "15 min", ""),
        ("18 h 45", "Hôtel → Haneda terminal 3", "métro Ōedo, Kokuritsu-Kyōgijō → Daimon, puis monorail Hamamatsuchō → Haneda (cartes IC) ; ou taxi 40 min", "45 min", "L"),
        ("vers 19 h 45", "Enregistrement Air France", "terminal 3 ; Allibert conseille d'arriver 3 h avant le départ", "", ""),
        ("22 h 55", "Haneda → Paris CDG", "vol direct AF279", "14 h 55", "O"),
    ],
}

SECTION_OVERRIDES = {
    ("tokyo", "30"): [
        ("MATIN", "Départ tôt : l'Azusa 9 réservé par Allibert part de Shinjuku à 9 h 00. Petit-déjeuner à l'hôtel dès 7 h, puis la Yamanote ou le métro jusqu'à Shinjuku avec les valises (compter 30 min et 20 min de marge pour trouver le quai Azusa, voies 9 et 10 côté sud en général). Le train longe la vallée du Kōfu et les Alpes du Sud ; côté gauche pour le Fuji au début, côté droit pour les montagnes ensuite."),
        ("APRÈS-MIDI", "Arrivée à Matsumoto à 11 h 39, bagages au Dormy Inn (400 m, sortie est). Déjeuner de soba, puis le château noir (▲ donjon à 8 étages d'escaliers raides, 700 yens, 4 €), le quartier des entrepôts blancs de Nakamachi et la ruelle Nawate-dōri le long de la rivière. Le plan de ville Allibert est dans la fiche du jour."),
        ("SOIR", "Bains de source au 9e étage de l'hôtel, dîner dans un izakaya de Nakamachi, et le bol de « yonaki soba » offert par le Dormy Inn vers 21 h 30."),
    ],
    ("retour", "9"): [
        ("MATIN", "Journée entière à Kyoto : le Nozomi 36 réservé par Allibert ne part qu'à 17 h 01. Matin au Ginkaku-ji et sur le chemin de la Philosophie (vide à cette heure et à cette saison), avec, pour les coureurs, la montée du Daimonji depuis le Ginkaku-ji (45 min aller-retour, vue sur toute la ville)."),
        ("APRÈS-MIDI", "Marché de Nishiki et Teramachi pour les derniers achats (papeterie, couteaux, thé), déjeuner sur place. Retour à l'hôtel pour les valises vers 15 h 30, gare de Kyoto à 16 h 30 : le quai des Nozomi vers Tokyo est au 2e étage, côté Hachijō ; bentō et bière à la gare."),
        ("SOIR", "Arrivée à Tokyo à 19 h 15. Mitsui Garden Jingūgaien (face au stade national) : 30 min de métro ou 15 à 25 min de taxi selon Allibert. Dîner léger dans le quartier de Sendagaya ou au bar de l'hôtel."),
    ],
}

# Pratique et « si ça coince » mis à jour avec les horaires fermes du dossier
PRATIQUE_OVERRIDES = {
    ("tokyo", "27"): [
        "Le guide Allibert attend dans le hall des arrivées du terminal 3 avec une pancarte à notre nom : il remet l'enveloppe (deux cartes IC à 5 000 yens, 29 €, billets, vouchers, traduction du permis) et nous accompagne en transports en commun jusqu'au Nohga. Le pocket wifi est livré à l'hôtel.",
        "Retirer des yens au 7-Eleven de l'aéroport avant de partir : auberges, bus de campagne, temples et petites tables ne prennent souvent que les espèces.",
        "Photographier chaque billet dès l'enveloppe ouverte : en cas de perte, ils sont à racheter.",
    ],
    ("tokyo", "30"): [
        "Azusa 9 réservé par Allibert : départ de Shinjuku à 9 h 00, arrivée 11 h 39, billets dans l'enveloppe, toutes places réservées, espace valises derrière la dernière rangée.",
        "À Shinjuku, les quais 9 et 10 des express Chūō sont au sud de la gare : viser 8 h 40 sur le quai, la gare est immense.",
        "Dormy Inn à 400 m de la gare (sortie est, côté château) : les valises y attendent le check-in de 15 h.",
    ],
    ("alpes", "31"): [
        "Car Alpico réservé par Allibert : 9 h 55 au Matsumoto Bus Terminal (face à la gare, bâtiment Alpico), arrivée à Takayama 12 h 28 ; réservation dans l'enveloppe, se présenter 15 min avant, valises en soute.",
        "Il fait -5 à 0 °C : les rues de Takayama sont déneigées mais glissantes le soir ; petits crampons utiles pour la promenade de Higashiyama.",
        "eph Takayama à 280 m de la gare, sortie est ; l'hôtel garde les valises si la chambre n'est pas prête (check-in 15 h).",
    ],
    ("alpes", "1<sup>er</sup>"): [
        "Cars Nohi réservés par Allibert : 9 h 35 au Nohi Bus Center de Takayama (à côté de la gare), arrivée 10 h 25 ; retour 14 h 00 de l'arrêt de Shirakawa-gō, arrivée 14 h 50. La fiche A4 de réservation est dans l'enveloppe : la montrer au chauffeur.",
        "Neige au sol presque certaine : chaussures imperméables, crampons, bonnet. Ne pas marcher sous les avant-toits, la neige en tombe par paquets.",
        "Navette du point de vue : toutes les 20 min de 9 h à 15 h 40, 200 yens (1 €) payables dans le bus ; le sentier piéton est fermé en hiver (plan Allibert).",
    ],
    ("alpes", "2"): [
        "Billets Allibert : Hida 6 à 9 h 36 (Nagoya 12 h 04), puis Rapid Mie 9 à 12 h 37 (Ise-shi 14 h 05), 33 min de correspondance à Nagoya, le tout en JR : pas de changement de gare.",
        "À Ise, l'hôtel est à 1,2 km de la gare : Allibert recommande le taxi avec les valises. Le QR code d'enregistrement de l'hôtel est dans l'enveloppe.",
        "Ise les 2 et 3 janvier : pic du hatsumōde ; les sanctuaires restent ouverts jour et nuit jusqu'au 5 au soir (pratique 2025-26) ; on y va à pied et en bus.",
    ],
    ("kumano", "3"): [
        "Voiture à 10 h 00 chez Toyota Rent a Car Ise Ujiyamada Ekimae (2-1-413-19 Iwabuchi, près de la gare Kintetsu d'Ujiyamada), réservation 99803989800, catégorie C2 avec GPS anglais. Obligatoires : passeport et permis originaux, traduction du permis et voucher Toyota (dans l'enveloppe). Demander la carte ETC pour les péages, photographier la carrosserie.",
        "Ise le 3 janvier : avenues des sanctuaires fermées aux voitures, sortie d'autoroute Ise-nishi fermée de 8 h 45 à 15 h 30 (pratique 2025-26) ; on quitte la ville vers le sud depuis la gare.",
        "Le plein à Shingū, les stations sont rares et ferment tôt dans la vallée. Le Fujiya sert le dîner à heure fixe : arriver avant 18 h. Le Sennin-buro, bain dans la rivière, est devant l'hôtel, maillot à prévoir.",
    ],
    ("koya", "6"): [
        "Voiture à rendre le 6 janvier à 18 h au plus tard chez Toyota Rent a Car Namba Terminal Shop (1-4-8 Motomachi, Naniwa-ku, Osaka), plein fait ; les péages passés avec la carte ETC se règlent à l'agence. Quitter Kōya-san à 15 h au plus tard.",
        "Kōya-san en janvier : -4 °C la nuit, 3 °C le jour, verglas possible sur les routes d'accès. Kongōbu-ji et Garan : 8 h 30 à 17 h (dernière entrée 16 h 30) ; Okunoin libre à toute heure, Tōrō-dō de 6 h à 17 h.",
        "Check-out de l'Hotel Urashima avant 10 h (pas 11 h). Plein à Hashimoto avant la voie rapide ; garder le reçu.",
    ],
    ("retour", "9"): [
        "Nozomi 36 réservé par Allibert : Kyoto 17 h 01, Tokyo 19 h 15, billets dans l'enveloppe avec voiture et siège. Siège côté E (rangée de deux) pour le Fuji, si la lumière le permet encore.",
        "Valise de plus de 160 cm (longueur, largeur et hauteur additionnées) : siège avec espace bagage, dernière rangée de la voiture.",
        "Journée entière libre à Kyoto avant le train : valises laissées à l'hôtel après le check-out (11 h), à récupérer vers 15 h 30.",
    ],
    ("retour", "10"): [
        "Allibert conseille d'être à Haneda 3 h avant le vol de 22 h 55 : quitter l'hôtel vers 18 h 45, métro Ōedo jusqu'à Daimon puis monorail depuis Hamamatsuchō (cartes IC), 45 min ; ou taxi 40 min.",
        "Vider les cartes IC avant l'aéroport : le solde n'est pas remboursé (konbini, boutiques du terminal).",
        "Le dimanche 10, la plupart des commerces et restaurants sont ouverts normalement, le Nouvel An est fini.",
    ],
}
COINCE_OVERRIDES = {
    ("tokyo", "27"): "Vol en retard : le guide Allibert est informé par Takada Travel (prévenir au +81 6-6195-9799 ou sur WhatsApp au +81 80 3866 4265 si l'on a du réseau). Le train Keikyū circule jusqu'à minuit passé ; taxi de Haneda à l'hôtel, environ 9 000 yens (51 €).",
    ("tokyo", "30"): "Azusa 9 manqué : un Azusa par heure jusqu'à 19 h ; le billet JR se modifie une fois gratuitement à un guichet JR de Shinjuku, et Takada Travel (+81 6-6195-9799) peut aider. En dernier recours, car Keiō depuis Busta Shinjuku, 3 h 15.",
    ("alpes", "31"): "Car de 9 h 55 manqué ou supprimé par la neige : départs suivants 10 h 55, 11 h 55, 13 h 05 (places selon disponibilité, régler sur place) ; par le sud, express Shinano vers Nagoya puis Hida vers Takayama, 5 h 30. Prévenir Takada Travel, qui refait les réservations.",
    ("alpes", "2"): "Hida 6 raté : Hida 8 vers 10 h 48 ou Hida 10 vers 12 h 36, Ise en fin d'après-midi ; modification gratuite au guichet JR de Takayama, prévenir Takada Travel. Rapid Mie bondé : l'express Kintetsu depuis Kintetsu-Nagoya (même bâtiment, niveau inférieur) est la seconde voie, à payer.",
    ("kumano", "3"): "Agence Toyota en retard ou formalités longues : la journée tient avec un départ d'Ise avant 12 h (route sans arrêts, 3 h 30), prévenir le Fujiya (0735-42-0033) si l'on dépasse 17 h 30. Route 42 fermée par un éboulement (après de fortes pluies) : itinéraires de déviation signalés ; la voie rapide Kisei double la 42 jusqu'à Owase.",
    ("koya", "6"): "Route de Kōya fermée par la neige (rare mais possible en janvier) : renoncer à la montagne, descendre par la côte et la voie rapide Hanwa jusqu'à Osaka (3 h 30 depuis Katsuura) et consacrer l'après-midi à la ville. Retard sur la route : Kōya se visite en 2 h si l'on s'en tient à Okunoin ; au-delà de 17 h, appeler l'agence Namba via Takada Travel pour prévenir, les frais de retard sont à notre charge.",
}

# Liste « à faire » remise à jour au 8 décembre : l'inscription est faite, le dossier est reçu
CHECK_INTRO = dict(kicker="Ne rien rater", title="Ce qui reste à faire, par priorité",
    intro="L'inscription est faite et le dossier Allibert est arrivé le 8 décembre : les trains, cars, hôtels, la voiture et le guide de Kyoto sont réservés. Reste ce qui dépend de nous avant le départ, puis les rendez-vous à ne pas manquer sur place.",
    blocks=[
        ("Les rendez-vous fermes", "Guide à Haneda le 27 à 19 h 55 ; Azusa 9 le 30 à 9 h 00 ; car Alpico le 31 à 9 h 55 ; cars Nohi le 1er à 9 h 35 et 14 h 00 ; Hida 6 le 2 à 9 h 36 ; voiture le 3 à 10 h ; Urashima le 5 avant 18 h ; voiture rendue à Namba le 6 avant 18 h ; guide à Kyoto le 7 à 10 h ; Nozomi 36 le 9 à 17 h 01 ; Haneda le 10 vers 20 h."),
        ("Le second conducteur", "L'enveloppe Allibert ne contient qu'une traduction de permis. Pour conduire à deux, il faut la seconde traduction (Japan Experience, 70 €, environ 12 jours) : à emporter si elle a été commandée, sinon un seul conducteur du 3 au 6 janvier."),
        ("Les documents originaux", "Toyota exige passeport et permis originaux, la traduction et le voucher. Les billets perdus sont à racheter : tout photographier à Haneda."),
    ])
CHECK_PAGES = [[
    ("1", "Avant le départ", "ce qui dépend de nous", [
        ("Fait", "Inscription Allibert confirmée", "Convocation du 1er décembre, dossier T7J40LQCQ000 : tous les hôtels ont un numéro de réservation, eph Takayama compris (9106193474081). Fujiya figure bien dans la liste des hébergements, avec dîner.", "I"),
        ("Dès le 12 déc.", "Visit Japan Web", "<a href=\"https://www.vjw.digital.go.jp/\">vjw.digital.go.jp</a> : passeport, vol AF274, hôtel du 27 (Nohga Hotel Akihabara, 3-10-11 Sotokanda, Chiyoda-ku). Un seul QR code pour l'immigration et la douane, en capture d'écran.", "B"),
        ("Avant le départ", "Passeports, permis, traductions", "Passeports valides pour tout le séjour (pas de visa, 90 jours). Permis français originaux dans le bagage cabine avec les passeports. La traduction Allibert d'un permis est dans l'enveloppe ; la seconde (Japan Experience) à emporter si commandée. Le permis international ne sert à rien au Japon.", "B"),
        ("Avant le départ", "TGV Paris → Besançon du 11 janvier", "<a href=\"https://www.sncf-connect.com/\">SNCF Connect</a> : arrivée du vol à 5 h 50 à Roissy ; viser un TGV direct depuis l'aéroport Charles-de-Gaulle 2 vers 9 h ou 10 h, en tarif modifiable. Lundi hors vacances scolaires : il y aura de la place.", "I"),
        ("Avant le départ", "Dîner du réveillon à Takayama, à réserver par nous", "Allibert ne le réserve pas. Gyu-Suke (yakiniku de bœuf de Hida maturé, 80 m de la gare, 0577-57-8293) : réservation par <a href=\"https://savorjapan.com/0031549237/\">Savor Japan</a> ou via l'hôtel eph ; viser 18 h ou 18 h 30 pour être au Hida Kokubun-ji vers 23 h 30 pour la cloche. Plans B : Maruaki (ouvert le 31) ou Ajikura Tengoku (sans réservation, à 17 h).", "I"),
        ("Avant le départ", "Banque et argent", "Prévenir la banque, relever les plafonds de retrait et de paiement, partir avec deux cartes. Prévoir environ 60 000 yens (340 €) d'espèces pour les jours de campagne et les péages anciens, retirés au 7-Eleven de Haneda puis en route.", "I"),
        ("Avant le départ", "Téléphone", "Google Maps avec les cartes hors ligne de Tokyo, des Alpes, de la péninsule de Kii, de Kyoto ; Japan Travel by Navitime pour les horaires ; DeepL hors ligne ; ce guide sur l'écran d'accueil ; WhatsApp installé pour le numéro d'urgence Allibert. Le pocket wifi est livré au Nohga : pas besoin d'eSIM.", "I"),
        ("Avant le départ", "La carte Suica dans l'iPhone", "App Cartes, ajouter une Suica, recharger par Apple Pay (tester avec deux cartes bancaires). Allibert fournit deux cartes IC physiques à 5 000 yens (29 €) : les deux coexistent ; vider les cartes Allibert avant le retour, solde non remboursé.", "U"),
        ("Avant le départ", "Équipement d'hiver", "Petits crampons pour les rues gelées de Takayama et Shirakawa-gō, chaussures imperméables, bonnet, gants fins pour les photos ; bâtons pliants pour le Kumano Kodo (pierres humides) ; serviette fine et sac pour les bains, maillot pour le Sennin-buro ; batteries de rechange, le froid les vide.", "U"),
        ("Avant le départ", "Shibuya Sky, si l'on veut la vue le 29", "<a href=\"https://www.shibuya-scramble-square.com/sky/\">Billets en ligne</a> avec créneau horaire ; les créneaux du coucher du soleil partent plusieurs jours avant. Optionnel.", "U"),
        ("Avant le départ", "Prévenir le Fujiya de l'heure d'arrivée", "Le Fujiya (0735-42-0033) sert le dîner à heure fixe : confirmer une arrivée vers 17 h le 3 janvier. Pour les hôtels Allibert, l'agence transmet.", "U"),
    ]),
    ("2", "Sur place", "les rendez-vous à ne pas manquer", [
        ("27 déc.", "Haneda 19 h 55 : le guide Allibert dans le hall des arrivées", "Pancarte à notre nom. Enveloppe : deux cartes IC, billets, vouchers, traduction du permis. Tout photographier avant de quitter l'aéroport ; retirer des yens au 7-Eleven du terminal.", "B"),
        ("30 déc.", "Azusa 9, Shinjuku 9 h 00", "Quais 9 et 10 côté sud de Shinjuku ; y être à 8 h 40 avec les valises. Arrivée Matsumoto 11 h 39, Dormy Inn à 400 m (sortie est).", "I"),
        ("31 déc.", "Car Alpico, Matsumoto Bus Terminal 9 h 55", "Face à la gare ; se présenter 15 min avant, valises en soute. Arrivée Takayama 12 h 28, eph à 280 m (sortie est).", "I"),
        ("1er janv.", "Cars Nohi 9 h 35 et 14 h 00", "Nohi Bus Center à côté de la gare de Takayama ; fiche A4 de réservation à montrer au chauffeur. Retour depuis l'arrêt de Shirakawa-gō à 14 h 00.", "I"),
        ("2 janv.", "Hida 6, Takayama 9 h 36", "Nagoya 12 h 04, Rapid Mie 9 à 12 h 37, Ise-shi 14 h 05 ; taxi jusqu'à l'hôtel (1,2 km), QR code d'enregistrement dans l'enveloppe.", "I"),
        ("3 janv.", "Naikū à l'aube, voiture à 10 h", "Naikū avant 7 h (ouvert jour et nuit pendant les fêtes), retour à l'hôtel pour les valises, puis Toyota Rent a Car Ise Ujiyamada Ekimae à 10 h : passeport, permis, traduction, voucher, carte ETC, photos de la carrosserie. Plein à Shingū ; dîner au Fujiya, arrivée avant 18 h.", "B"),
        ("4 janv.", "Bus de 8 h 00 vers Hosshinmon-ōji", "Depuis l'arrêt Kawayu Onsen (changement à Hongū Taisha-mae) ; sinon la voiture jusqu'à Hongū et le bus de là, ou taxi commandé la veille par l'auberge. Bentō demandé la veille.", "I"),
        ("5 janv.", "Hotel Urashima avant 18 h", "Dîner compris, servi à heure fixe. Voiture au parking de l'hôtel, navette puis bateau. Check-out le 6 avant 10 h.", "B"),
        ("6 janv.", "Voiture rendue à Namba avant 18 h", "Quitter Kōya-san à 15 h au plus tard, plein à Hashimoto, Toyota Rent a Car Namba Terminal Shop (1-4-8 Motomachi, Naniwa-ku), régler les péages ETC. Puis métro Midōsuji jusqu'à Shinsaibashi.", "B"),
        ("7 janv.", "Guide francophone à 10 h à la réception du Richmond", "Partir d'Osaka avant 8 h 30 (métro Midōsuji Shinsaibashi → Umeda à 9 h 01, JR Osaka → Kyoto à 9 h 16 selon Allibert), valises déposées à l'hôtel à 9 h 45. Journée jusqu'à 18 h ; entrées, repas et transports à notre charge.", "B"),
        ("9 janv.", "Nozomi 36, Kyoto 17 h 01", "Valises récupérées à l'hôtel vers 15 h 30, gare à 16 h 30 ; voiture et siège sur le billet. Tokyo 19 h 15, puis métro (30 min) ou taxi (15 à 25 min) jusqu'au Mitsui Garden Jingūgaien.", "I"),
        ("10 janv.", "Haneda, terminal 3, vers 20 h", "Quitter l'hôtel vers 18 h 45 : Ōedo jusqu'à Daimon, monorail depuis Hamamatsuchō (cartes IC) ; vider les cartes IC ; poster le pocket wifi dans sa pochette prépayée AVANT les contrôles de sécurité (aucune boîte aux lettres après, roadbook p. 48).", "B"),
    ]),
]]

# Remplacements de texte (appliqués au HTML final), pour effacer les anciens horaires et l'ancien lieu de restitution
TEXT_FIXES = [
    ("Chambre rendue tôt, le Hida 4 de 8 h 00 : 2 h 30 le long de la rivière Hida, par les gorges de Nakayama-shichiri et Gero, jusqu'à Nagoya à 10 h 34. Changement de gare, 10 min à pied dans le même complexe, et l'express Kintetsu de 11 h 10 environ vers Ise-shi, 1 h 20 à travers la plaine de Mie.",
     "Le Hida 6 réservé par Allibert part à 9 h 36 : 2 h 30 le long de la rivière Hida, par les gorges de Nakayama-shichiri et Gero, jusqu'à Nagoya à 12 h 04. Trente-trois minutes de correspondance dans la même gare JR, puis le Rapid Mie 9 de 12 h 37 vers Ise-shi (14 h 05), 1 h 30 à travers la plaine de Mie ; billets dans l'enveloppe."),
    ("puis la descente vers l'aéroport du Kansai pour rendre la voiture, et le train vers Osaka.", "puis la descente vers Osaka, où la voiture est rendue à Namba avant 18 h."),
    ("Départ de Kōya-san à 15 h 30, 16 h 30 au plus tard : la nuit tombe à 17 h. Route 480 vers Kudoyama, voie rapide Keinawa puis Hanwa jusqu'à l'aéroport du Kansai, 1 h 45 avec le plein. Voiture rendue avant 20 h, fermeture des agences de l'aéroport, puis train Nankai jusqu'à Namba, 35 à 45 min.",
     "Départ de Kōya-san à 15 h au plus tard : la voiture doit être rendue à 18 h chez Toyota Rent a Car Namba Terminal (1-4-8 Motomachi, Naniwa-ku, près de la gare Nankai Namba) et la nuit tombe à 17 h. Route 480 vers Kudoyama, plein à Hashimoto, voie rapide Keinawa puis Hanwa et Hanshin jusqu'à Namba, 1 h 30 à 1 h 45 avec le trafic du soir. Puis une station de métro Midōsuji jusqu'à Shinsaibashi, ou 13 min à pied."),
    ("Départ de l'hôtel Urashima à 7 h 30 au plus tard, après un dernier bain dans la grotte.", "Départ de l'hôtel Urashima à 7 h 15 au plus tard (check-out avant 10 h de toute façon), après un dernier bain dans la grotte."),
    ("Matsumoto → Takayama le 31 décembre et Takayama ⇄ Shirakawa-gō le 1er janvier : à confirmer avec Allibert, réservés par eux ou « à régler sur place ». Dans le second cas, les réserver nous-mêmes un mois avant (highwaybus.com pour Alpico, Japan Bus Online pour Nohi) : le car du 31 au matin peut être complet.",
     "Matsumoto → Takayama le 31 décembre (Alpico, 9 h 55 → 12 h 28) et Takayama ⇄ Shirakawa-gō le 1er janvier (Nohi, 9 h 35 → 10 h 25 et 14 h 00 → 14 h 50) : réservés et payés par Allibert, les fiches de réservation sont dans l'enveloppe remise à Haneda, à montrer aux chauffeurs."),
    ("Réservée par Allibert : prise à Ise le 3 janvier au matin, rendue à l'aéroport du Kansai le 6 avant 20 h, aller simple, pneus hiver et carte ETC demandés, deux conducteurs. Permis français et traduction japonaise officielle obligatoires pour chaque conducteur (Allibert en fournit une, la seconde est à commander).",
     "Réservée par Allibert (Toyota Rent a Car, catégorie C2, GPS anglais, n° 99803989800) : prise le 3 janvier à 10 h à l'agence Ise Ujiyamada Ekimae, rendue le 6 janvier avant 18 h à l'agence Namba Terminal d'Osaka, aller simple, un conducteur inclus ; carte ETC à demander à l'agence. Permis français original et traduction japonaise officielle obligatoires pour chaque conducteur (Allibert en fournit une dans l'enveloppe, la seconde est à commander chez Japan Experience)."),
    ("Allibert remet à Haneda un pocket wifi illimité pour deux, à garder chargé (batterie externe) : il remplace l'eSIM.", "Allibert fait livrer au Nohga un pocket wifi pour 15 jours, à garder chargé (batterie externe) : il remplace l'eSIM."),
    ("Allibert réserve trains, cars, voiture et hôtels ; restent à nous le bulletin et l'acompte avant le 4 novembre (eph Takayama est en option, le Fujiya est réservé), le dîner du réveillon, la traduction du second permis, le TGV du retour.",
     "Tout est réservé et payé (dossier du 1er décembre) ; restent à nous le dîner du réveillon, la traduction du second permis si l'on veut conduire à deux, le TGV du retour, Visit Japan Web, et les espèces pour les péages."),
    ("Prise à Ise le 3 janv., rendue à l'aéroport du Kansai le 6 avant 20 h", "Toyota Rent a Car, n° 99803989800 ; prise à Ise Ujiyamada Ekimae le 3 janv. à 10 h, rendue à Namba Terminal (Osaka) le 6 avant 18 h"),
    ("Kōya 3 h, aéroport 1 h 45", "Kōya 3 h, Namba 2 h"), ("Nankai, 45 min", "voiture rendue 18 h"),
    ("Hors devis Allibert, réservé par nous (dîner et petit-déjeuner compris, chambre avec bain et toilettes) ; confirmation à envoyer à Camille pour le roadbook.", "Réservé par nous, hors devis Allibert (dîner et petit-déjeuner compris, chambre avec bain et toilettes) ; l'agence l'a bien inscrit dans sa liste des hébergements (tél. 0735-42-0033)."),
    ("(devis n°2 du 3 novembre 2026, 4 045 € par personne hors vols et hors les deux nuits du Kumano, que nous réservons nous-mêmes au Kawayu Onsen Fujiya) : mêmes dates, mêmes étapes, les hôtels qu'ils ont confirmés. Allibert réserve les trains, les cars, la voiture, les hôtels, la journée guidée à Kyoto, et fournit le roadbook, le pocket wifi et une assistance 24 h/24.",
     "(dossier T7J40LQCQ000, convocation du 1er décembre 2026 ; les deux nuits du Kumano au Kawayu Onsen Fujiya sont réservées par nous) : mêmes dates, mêmes étapes, les hôtels confirmés. Allibert a réservé les trains, les cars, la voiture, les hôtels, la journée guidée à Kyoto, et fournit le roadbook, les plans, le pocket wifi et une assistance francophone sur place. Ce qui vient de l'agence porte la marque Allibert verte."),
    ("Azusa Tokyo → Matsumoto, Hida et Kintetsu vers Ise, Nankai depuis l'aéroport du Kansai, shinkansen Osaka → Kyoto, Nozomi Kyoto → Tokyo avec siège réservé", "Azusa 9, Hida 6, Rapid Mie 9, Nozomi 36"),
]

TRAJET_OVERRIDES[("kyoto", "7")] = [
    ("8 h 15", "Hôtel → métro Shinsaibashi", "The Gate Hotel à 1 min de la station (ligne Midōsuji, sortie 1) ; le roadbook conseille de partir dès 8 h, l'itinéraire Allibert ci-dessous est le dernier raisonnable", "5 min", ""),
    ("8 h 31 (ou 9 h 01)", "Shinsaibashi → Umeda", "métro Midōsuji, voie 2, 6 min, cartes IC ; puis 5 min à pied d'Umeda à la gare JR d'Osaka", "15 min", "L"),
    ("8 h 46 (ou 9 h 16)", "Osaka → Kyoto", "JR ligne Tōkaidō, train rapide spécial, voie 8 en général, 30 min, payé avec la carte IC (pas de réservation)", "30 min", "L"),
    ("vers 9 h 20", "Valises à la réception du Richmond Hotel Premier Kyoto Ekimae", "500 m de la sortie centrale (nord) de la gare ; chambre à partir de 14 h", "10 min", ""),
    ("10 h 00", "Rendez-vous avec le guide francophone à la réception de l'hôtel", "journée guidée jusqu'à 18 h (17 h selon le roadbook), programme composé avec lui ; entrées, repas et transports à notre charge", "journée", "O"),
]
SECTION_OVERRIDES[("kyoto", "7")] = [
    ("MATIN", "Itinéraire conseillé par Allibert : métro Midōsuji de Shinsaibashi à Umeda (9 h 01, 6 min), 5 min à pied jusqu'à la gare JR d'Osaka, train rapide JR de 9 h 16 vers Kyoto (30 min), le tout avec les cartes IC ; le roadbook suggère de partir dès 8 h pour garder de la marge. Valises déposées à la réception du Richmond Hotel Premier Kyoto Ekimae (500 m de la sortie centrale). <b>À 10 h 00, le guide francophone attend à la réception</b> : c'est lui qui mène la journée. Notre souhait, à discuter avec lui : Fushimi Inari et ses tunnels de torii, puis le Tōfuku-ji."),
    ("APRÈS-MIDI", "Higashiyama : ▲ le Kiyomizu-dera et sa terrasse de bois sur pilotis, les ruelles pavées de Sannenzaka et Ninenzaka, le Kōdai-ji, le sanctuaire Yasaka. Le guide connaît les passages qui évitent la foule du Nouvel An. Fin de la journée guidée vers 18 h, il nous raccompagne à l'hôtel ou au lieu de notre choix."),
    ("SOIR", "Gion à la tombée de la nuit, où l'on croise parfois une geiko. Dîner à Pontochō, ruelle de restaurants au bord de la rivière Kamo, ou dans une maison d'obanzai, la cuisine familiale de Kyoto."),
]
PRATIQUE_OVERRIDES[("kyoto", "7")] = [
    "Rendez-vous ferme : <b>10 h 00 à la réception du Richmond Hotel Premier Kyoto Ekimae</b>, valises déjà déposées. Trajet Osaka → Kyoto avec les cartes IC (métro Midōsuji puis JR), pas de billet à retirer ; partir de l'hôtel avant 8 h 30.",
    "Demander au guide, dès le départ, ce que nous voulons voir en priorité (Fushimi Inari tôt, Higashiyama ensuite) et où il déjeune : c'est souvent la meilleure adresse de la journée. Nos entrées, repas et transports restent à notre charge, les siens aussi d'usage.",
    "Vêtements chauds et chaussures de marche : la journée se fait dehors, 10 à 12 km au total, 2 à 8 °C en janvier à Kyoto.",
    "Kiyomizu-dera, Kōdai-ji et Fushimi Inari sont ouverts le 7 janvier ; les files du Nouvel An retombent après le 5.",
]
HEAD_OVERRIDES[("kyoto", "7")] = [("MARCHE", "journée guidée à pied, 10 à 12 km"), ("TRAJETS", "métro puis JR Osaka → Kyoto 9 h 01 → 9 h 46, guide à 10 h"), ("NUIT", "Kyoto")]
