# -*- coding: utf-8 -*-
"""Vérification complète du 2 janvier 2027 (jours 2 à 10 et pages communes).

Liste (ancien, nouveau) appliquée au HTML après toutes les autres corrections et avant la conversion en euros.
Chaque ancien texte doit exister : sinon la construction s'arrête, pour ne jamais laisser survivre un vieil horaire.
Sources : JR Central, Ryujin Bus (grille du 1er avril 2026), Sanco (Ise), Toyota Rent a Car, réservation Booking du Fujiya,
site du Fujiya, site de l'Hotel Urashima, TableCheck, site du Gate Hotel, Ekitan."""

FUJIYA_OUT = "départ de 7 h à 10 h le 5"
FIX = [
    # ---- 2 janvier
    ("Hida 8 vers 10 h 48 ou Hida 10 vers 12 h 36, Ise en fin d'après-midi", "Hida 8 à 11 h 35 (Nagoya 14 h 04) ou Hida 10 à 12 h 35 (Nagoya 15 h 04), Ise en fin d'après-midi"),
    # ---- 3 janvier
    ("jusqu'au village thermal de Yunomine, une vraie journée", "jusqu'au village thermal de Kawayu, une vraie journée"),
    ("départ d'Ise vers 9 h 30 après le Naikū, arrivée à Yunomine vers 15 h 30", "départ d'Ise à 10 h 30 après la prise de la voiture, arrivée à Kawayu vers 16 h"),
    ("prise de la voiture vers 9 h 30 (Toyota Rent a Car Ise, 7 min à pied de la gare, 8 h à 20 h ; ou Times, 1 min de la gare)", "prise de la voiture à 10 h chez Toyota Rent a Car Ise Ujiyamada Ekimae (ouvert de 9 h à 18 h du 1er au 3 janvier)"),
    ("Arrivée au Fujiya, à Kawayu, vers 15 h 30,", "Arrivée au Fujiya, à Kawayu, vers 16 h, et avant 18 h dans tous les cas (sinon pas de dîner),"),
    ("depuis Ise-shi, renforcés au Nouvel An, 450 à 520 yens (3 €)", "depuis Ise-shi, quai 10 : 5 h 28 ou 5 h 58, puis 7 h 00 (horaires du dimanche), 550 yens"),
    ("check-out avant 11 h le 5", FUJIYA_OUT), ("avant 11 h le 5", FUJIYA_OUT),
    ("0735-42-0033", "0735-42-0007"), ("+81735420033", "+81735420007"),
    ("Le Fujiya sert le dîner à heure fixe : arriver avant 18 h.", "<b>Fujiya : arriver avant 18 h, sinon pas de dîner.</b> À payer sur place : 91 620 yens, par Visa ou Mastercard, espèces refusées. Départ le 5 entre 7 h et 10 h."),
    ("confirmer une arrivée vers 17 h le 3 janvier", "arrivée prévue vers 16 h le 3 janvier, 18 h au plus tard"),
    ("à faire confirmer par Allibert.", "c'est normal, nous l'avons réservé nous-mêmes sur Booking (confirmé, dîner et petit-déjeuner compris)."),
    # ---- 4 janvier
    ("Bus Ryūjin de 8 h 00 à l'arrêt Yunomine Onsen, arrivée 8 h 37 à Hosshinmon-ōji,", "<b>Bus Ryūjin de 8 h 07 à l'arrêt Kawayu Onsen</b>, direct, arrivée vers 8 h 37 à Hosshinmon-ōji,"),
    ("bus de Yunomine vers Kawayu (changement à Hongū), taxi, ou la voiture si elle a été laissée à Hongū le matin.", "bus direct de Yunomine vers 16 h 40, arrivée à Kawayu Onsen à 16 h 48 (le suivant, à 18 h 42, est trop tard pour le dîner), ou taxi."),
    ("Bus Ryūjin ligne 81 : Yunomine Onsen 8 h 00, Hongū Taisha-mae 8 h 20, Hosshinmon-ōji 8 h 37, tous les jours (grille de septembre 2026, ",
     "Bus Ryūjin : <b>Kawayu Onsen 8 h 07</b>, Hongū Taisha-mae vers 8 h 20, Hosshinmon-ōji vers 8 h 37, sans changement, tous les jours (grille du 1er avril 2026 ; le suivant ne passe qu'à 13 h 33 ; "),
    ("Grille d'hiver à revérifier sur ryujinbus.com après le 10 décembre. En secours, taxi de 15 min commandé la veille, ou voiture garée à Hongū (600 places gratuites sur le lit de rivière) et bus de 9 h 30 vers Hosshinmon-ōji.",
     "Faire confirmer le 8 h 07 à la réception le 3 au soir. En secours, la <b>navette gratuite du Fujiya</b>, à 9 h, à demander à l'arrivée : pour les clients en voiture, elle conduit au parking de Hongū, d'où l'on continue en bus ou en taxi."),
    ("<b>Kawayu (ou Yunomine) → Hosshinmon-ōji</b>", "<b>Kawayu Onsen → Hosshinmon-ōji</b>"),
    ("bus Ryūjin 81 via Hongū Taisha-mae (8 h 20), arrivée 8 h 37, environ 780 yens (4 €) ; depuis Kawayu, bus vers Hongū puis 9 h 30", "bus Ryūjin direct via Hongū Taisha-mae, arrivée vers 8 h 37, environ 780 yens"),
    ('37 min <span class="resa l">', '30 min <span class="resa l">'),
    ("<b>Yunomine → auberge</b>", "<b>Yunomine → Kawayu Onsen</b>"),
    ("bus via Hongū, taxi, ou voiture récupérée à Hongū", "bus direct, arrivée à Kawayu à 16 h 48 (celui d'avant : 14 h 58) ; ou taxi"),
    ("Bus de 8 h 00 vers Hosshinmon-ōji", "Bus de 8 h 07 vers Hosshinmon-ōji"),
    ("Depuis l'arrêt Kawayu Onsen (changement à Hongū Taisha-mae) ; sinon la voiture jusqu'à Hongū et le bus de là, ou taxi commandé la veille par l'auberge.", "Depuis l'arrêt Kawayu Onsen, direct. Secours : navette gratuite du Fujiya à 9 h jusqu'à Hongū, à demander à l'arrivée, ou taxi commandé la veille."),
    # ---- 5 janvier
    ("Yunomine → Nachi 1 h 20", "Kawayu → Nachi 1 h 20"), ("Yunomine → Nachi 55 km", "Kawayu → Nachi 55 km"),
    ("<b>Yunomine → Shingū</b>", "<b>Kawayu → Shingū</b>"),
    ("chambre japonaise (Nagisakan), dîner compris", "chambre japonaise (aile Sanjōkan), dîner compris"),
    ("parking de l'hôtel à Tenman, navette vers l'embarcadère puis bateau-tortue, 5 min ; chambre japonaise non fumeur du Nagisakan, formule avec dîner (voir Où dormir) ;",
     "parking gratuit de l'hôtel à Tenman (à saisir dans le GPS : 441 Tenma, Nachikatsuura), ouvert jusqu'à 19 h 30. À partir de 15 h 10, navette jusqu'à l'embarcadère puis bateau toutes les 15 min environ, dernier à 18 h 40 ; chambre japonaise dans l'aile Sanjōkan, dîner compris ;"),
    ("on laisse la voiture au parking de l'embarcadère et un petit bateau", "on laisse la voiture au parking de Tenman, une navette mène à l'embarcadère et un petit bateau"),
    # ---- 6 janvier
    ("Départ de l'hôtel Urashima à 7 h 15 au plus tard", "Départ de l'hôtel Urashima vers 7 h 15, par la <b>navette directe de l'hôtel au parking</b> (le matin, pas de bateau pour les clients en voiture ; heure de la première navette à demander la veille à la réception)"),
    ("à la réception) (check-out avant 10 h de toute façon), après", "à la réception), après"),
    ("conseillé : bateau, puis route 42", "conseillé : navette directe jusqu'au parking, puis route 42"),
    ("Arrivée vers 11 h, parking gratuit", "Arrivée entre 11 h et 11 h 30, parking gratuit"),
    ('<div class="tt">vers 11 h 00</div><div class="tb"><b>Parking de Nakanohashi', '<div class="tt">vers 11 h 15</div><div class="tb"><b>Parking de Nakanohashi'),
    ("Route 480 vers Kudoyama, plein à Hashimoto, voie rapide Keinawa puis Hanwa et Hanshin jusqu'à Namba, 1 h 30 à 1 h 45 avec le trafic du soir.", "Route 480 vers Katsuragi, plein avant l'entrée Katsuragi-Nishi, voie rapide Keinawa puis les grands axes jusqu'à Namba : 1 h 45 à 2 h 15 selon le roadbook."),
    ("<b>Kōya-san → Kudoyama → Hashimoto</b>", "<b>Kōya-san → Katsuragi-Nishi</b>"),
    ("descente de 800 m ; plein à Hashimoto", "descente de 800 m ; plein avant la voie rapide"),
    ("<b>Hashimoto → Osaka Namba</b>", "<b>Katsuragi-Nishi → Osaka Namba</b>"),
    ("Plein à Hashimoto avant la voie rapide", "Plein près de Katsuragi-Nishi avant la voie rapide"),
    ("au plus tard, plein à Hashimoto, Toyota", "au plus tard, plein avant la voie rapide, Toyota"),
    ("arrivée et départ par la route 480 depuis Kudoyama", "arrivée et départ par la route 480 depuis la sortie Katsuragi-Nishi"),
    ("; adresse à vérifier sur le voucher", "; adresse confirmée par le site de l'hôtel : 3-12-14 Minamisenba"),
    (" : vérifier l'adresse avant d'y déposer les bagages.", ". La bonne adresse est Shinsaibashi (3-12-14 Minamisenba), confirmée par le site de l'hôtel."),
    ("À vérifier sur le voucher remis à Haneda ; en cas de doute, appeler le 06-6136-6300.", "Le site de l'hôtel confirme Minamisenba : c'est la liste Allibert qui se trompe. Son site donne aussi un autre téléphone, 06-6606-9371, et un check-in dès 14 h."),
    (">06-6136-6300</a>", ">06-6606-9371</a>"), ("tel:+81661366300", "tel:+81666069371"),
    (", où arrive le Nankai de l'aéroport", ""),
    ("Kōya 3 h 30, Namba 2 h, rendue avant 18 h", "Kōya 4 h, Namba 2 h, rendue avant 18 h"),
    ("Katsuura → Kōya 3 h 30, Kōya → Namba 2 h", "Katsuura → Kōya 3 h 30 à 4 h, Kōya → Namba 2 h"),
    # ---- 7 janvier
    ("Nos entrées, repas et transports restent à notre charge, les siens aussi d'usage.", "Nos entrées, repas et transports restent à notre charge ; son déjeuner et ses transports sont compris, selon le roadbook."),
    ("Le guide connaît les passages qui évitent la foule du Nouvel An.", "Demander au guide les rues parallèles, plus tranquilles."),
    # ---- 8 janvier
    ("Partir vers 8 h 15 pour être à Kurama à l'ouverture du pavillon principal (9 h à 16 h 15,", "Partir vers 8 h 15 pour arriver à Kurama vers 9 h 45 (pavillon principal ouvert de 9 h à 16 h 15,"),
    # ---- 9 janvier
    ("conditions d'annulation à relire sur le message de TableCheck.", "la table est annulée si le restaurant ne peut pas nous joindre dans les 10 min après 20 h 30. Annulation : 50 % à moins de 48 h, 100 % à moins de 24 h."),
    (" Siège côté E (rangée de deux) pour le Fuji, si la lumière le permet encore.", " Le Fuji ne sera pas visible : il fait nuit dès 17 h."),
    ("métro : Marunouchi jusqu'à Shinjuku-sanchōme puis Ōedo, ou Chūō jusqu'à Sendagaya (JR, 5 min à pied de l'hôtel) ; 30 min ;", "JR Chūō rapide jusqu'à Yotsuya, puis Chūō-Sōbu (jaune) jusqu'à Sendagaya, 5 min à pied de l'hôtel ; 30 min en tout ;"),
    ("puis métro jusqu'à Kokuritsu-Kyōgijō (30 min) ou taxi", "puis JR jusqu'à Sendagaya (30 min) ou taxi"),
    ("la soirée à Tokyo est de toute façon libre.", "le dîner est à 20 h 30, prévenir Sushi Yuuji (03-6277-0276) et aller directement à Ebisu."),
    ("le billet Nozomi se reporte sur le suivant au guichet, places assises selon disponibilité.", "du 9 au 11 janvier, tous les Nozomi sont sans voiture non réservée. Avec le billet du Nozomi manqué, le même jour : debout dans un Nozomi suivant (17 h 14, arrivée 19 h 24), ou assis en voiture libre d'un Hikari ou Kodama. Voir le guichet JR."),
    ("Valises récupérées à l'hôtel vers 15 h 30", "Sac de journée récupéré à l'hôtel vers 15 h 30 (les valises sont déjà à Tokyo)"),
    ("puis métro (30 min) ou taxi (15 à 25 min) jusqu'au Mitsui", "puis JR jusqu'à Sendagaya (30 min) ou taxi (15 à 25 min) jusqu'au Mitsui"),
    # ---- 10 janvier
    ("Le sanctuaire Meiji est à dix minutes à pied de l'hôtel : y aller à l'ouverture, dans la forêt de 100 000 arbres, puis Omotesandō et les ruelles d'Ura-Harajuku pour les derniers achats.",
     "Meiji-jingū, Omotesandō et Yanaka ont déjà été vus le 28. Proposition : le quartier de Kiyosumi-Shirakawa, son jardin et ses torréfacteurs, direct en métro Ōedo depuis l'hôtel."),
    ("Kagurazaka, l'ancien quartier des geishas et ses ruelles pavées, ou Yanaka si on ne l'a pas fait le 28, ou Kiyosumi-Shirakawa et ses torréfacteurs.", "Kagurazaka, l'ancien quartier des geishas et ses ruelles pavées, ou Shinjuku et les vinyles de Disk Union Jazz."),
    ("Valises reprises à l'hôtel vers 18 h 30. Métro Ōedo jusqu'à Daimon, puis ligne Asakusa et Keikyū direct jusqu'au terminal 3 de Haneda (45 min au total, 550 yens, 3 €)", "Valises reprises pour quitter l'hôtel à 18 h 45. Métro Ōedo jusqu'à Daimon, puis monorail de Hamamatsuchō jusqu'au terminal 3 de Haneda (45 min au total)"),
    ("<b>Hôtel → sanctuaire Meiji</b><small>à pied par Gaien-nishi-dōri</small>", "<b>Hôtel → Kiyosumi-Shirakawa</b><small>métro Ōedo direct depuis Kokuritsu-Kyōgijō</small>"),
    ('depuis Kokuritsu-Kyōgijō</small><div class="tm">15 min', 'depuis Kokuritsu-Kyōgijō</small><div class="tm">environ 30 min'),
    ("par la ligne Ōedo (Daimon) puis Keikyū direct", "par la ligne Ōedo (Daimon) puis le monorail"),
    # ---- pages communes
    ("du lundi au samedi, 9 h à 18 h (heure du Japon) ; aussi sur WhatsApp", "en premier, WhatsApp +81 80 3866 4265 (horaires du bureau différents selon les documents)"),
    (", lundi au samedi 9 h à 18 h, aussi WhatsApp", " ; en premier, WhatsApp +81 80 3866 4265"),
    ("(Ōedo jusqu'à Daimon puis Keikyū direct)", "(Ōedo jusqu'à Daimon puis monorail)"),
    ("Hôtel Urashima complet ou décevant : Manseiro, petit ryokan du port avec bains sur la mer (159 €), ou la minshuku Mitaki Sansō au pied de Nachi (240 €, repas compris).", "Bateau arrêté par le vent : l'hôtel remplace par une navette."),
    ("Allibert fournit deux cartes IC physiques à 5 000 yens (29 €)", "Allibert fournit deux cartes IC physiques"),
    ("solde des deux cartes IC (5 000 yens chacune)", "solde des deux cartes IC"),
    ("bus 51 ou 55 (450 à 520 yens, 3 €), ou taxi (2 000 yens, 11 €)", "bus 51 ou 55 (550 yens), ou taxi (environ 2 000 yens)"),
    ("Deux cartes IC rechargeables créditées de 5 000 yens (29 €) chacune", "Deux cartes IC rechargeables, reçues avec 2 000 yens chacune au lieu des 5 000 prévus (Camille rembourse la différence au retour)"),
    ("Deux cartes IC chargées de 5 000 yens (29 €) chacune", "Deux cartes IC (reçues avec 2 000 yens chacune, à recharger)"),
    ("transports locaux au-delà des 10 000 yens (57 €) des deux cartes IC", "transports locaux au-delà du crédit des cartes IC"),
    ("Le grand torii d'Ōyunohara, 34 m, le plus grand du Japon,", "Le grand torii d'Ōyunohara, près de 34 m, l'un des plus grands du Japon,"),
    ("Train en retard de plus de 20 min : appeler", "Train en retard : appeler"),
    ("Avec la voiture du 3 au 6 janvier, les valises restent avec vous tout le voyage : aucun envoi nécessaire (voir « Où sont les valises » dans le Mode d'emploi).", "Les valises restent avec vous jusqu'à Osaka. Le 6 au soir ou le 7 avant 8 h, elles partent de l'hôtel d'Osaka vers celui de Tokyo ; on garde un petit sac pour les deux nuits de Kyoto."),
    (", dernière rangée du Nozomi. Le seul jour où elles gênent : le 7 janvier au matin, entre Osaka et l'hôtel de Kyoto, d'où le choix d'un hôtel près de la gare de Kyoto.", "."),
    ("Avec la voiture, les valises restent avec vous tout le voyage et aucun envoi n'est nécessaire.", "Un seul envoi reste prévu : d'Osaka à Tokyo, le 6 au soir ou le 7 avant 8 h."),
    ("quatre jours de voiture sur la péninsule de Kii ; les valises suivent partout.", "quatre jours de voiture sur la péninsule de Kii ; les valises partent d'Osaka directement à Tokyo."),
    ("cars de montagne (réservés, payés sur place), ", ""),
    ("Kumano (Kawayu ou Yunomine)", "Kumano (Kawayu)"),
    ("un ryokan ou une maison au bord de la rivière chaude du Kumano", "un ryokan au bord de la rivière chaude du Kumano"),
    ("Takada Travel +81 6-6195-9799 (lun. au sam., 9 h à 18 h), urgence WhatsApp +81 80 3866 4265", "En cas de problème, d'abord Takada Travel par WhatsApp : +81 80 3866 4265 ; bureau +81 6-6195-9799 (horaires différents selon les documents)"),
    ("Une maison entière (Kumano Iori) se prend", "Une maison entière se prend"),
]


def apply_doc(doc):
    missing = []
    for old, new in FIX:
        if old not in doc:
            missing.append(old[:90])
        doc = doc.replace(old, new)
    if missing:
        raise SystemExit("content_verif : textes introuvables\n- " + "\n- ".join(missing))
    return doc
