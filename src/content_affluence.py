# -*- coding: utf-8 -*-
"""Affluence à prévoir, jour par jour. Romain ne craint pas le monde, mais le décor touristique « pseudo authentique ».

Niveaux : "decor" (surtourisme, lieu mis en scène ou saturé de visiteurs), "vivant" (du monde, mais local), "calme".
Sources : banzokubiology.com pour Ise, Nachi et Okunoin ; le reste est une estimation."""

LABEL = dict(decor="Très touristique", vivant="Du monde, mais vivant", calme="Calme")
# date -> (étiquette ou "", [(niveau, lieu, conseil)])
CROWD = {
    "2027-01-02": ("Okage Yokochō : très touristique", [
        ("decor", "Okage Yokochō et Oharai-machi", "rue marchande reconstituée, bondée toute la journée pendant les fêtes. Étape facultative : on peut s'en tenir au Gekū et dîner près de la gare."),
        ("vivant", "Gekū", "pèlerins du Nouvel An, surtout des Japonais. Plus tranquille en fin d'après-midi."),
    ]),
    "2027-01-03": ("Okage Yokochō : très touristique", [
        ("vivant", "Naikū", "vrai pèlerinage du Nouvel An. Relativement calme de 5 h à 8 h, bondé de 9 h à 15 h : suivre l'horaire prévu et repartir vers 8 h 30."),
        ("decor", "Okage Yokochō", "plus respirable tôt le matin, le temps d'un akafuku ; partir avant 9 h."),
        ("calme", "Route de la côte et Kawayu", "on quitte la foule dès la sortie d'Ise."),
    ]),
    "2027-01-04": ("", [
        ("calme", "Kumano Kodo et Hongū", "forêt, hameaux, quelques marcheurs. Tsuboyu : file possible le soir."),
    ]),
    "2027-01-05": ("", [
        ("calme", "Daimon-zaka et Nachi", "l'affluence du Nouvel An chute nettement à partir du 4. Plus tranquille avant 10 h."),
        ("vivant", "Hôtel Urashima", "très grand hôtel de bains, fréquenté surtout par des familles et des groupes japonais. Bains plus calmes tard le soir ou à l'aube."),
    ]),
    "2027-01-06": ("Dōtonbori : très touristique", [
        ("calme", "Kōya-san", "l'hiver est la saison la moins fréquentée d'Okunoin."),
        ("decor", "Dōtonbori", "néons, files et restaurants pour visiteurs. Plus vivant et plus local : les ruelles d'Ura-Namba, à quelques minutes."),
    ]),
    "2027-01-07": ("Higashiyama : très touristique", [
        ("decor", "Sannenzaka, Ninenzaka et abords du Kiyomizu-dera", "le passage le plus proche de Shirakawa-gō : boutiques de souvenirs et foule serrée. Demander au guide de le raccourcir ou de passer par les rues voisines."),
        ("decor", "Bas du Fushimi Inari", "foule et photos aux premiers torii ; elle s'éclaircit nettement en montant vers le sommet."),
        ("decor", "Hanamikōji, à Gion", "rue principale saturée en soirée ; préférer Shirakawa et les rues au nord de Shijō."),
        ("calme", "Tōfuku-ji", "peu de monde hors saison des érables."),
    ]),
    "2027-01-08": ("", [
        ("calme", "Kurama et Kibune", "montagne en semaine, en plein hiver."),
        ("calme", "Nishijin et Daitoku-ji", "quartier habité, temples presque vides en janvier."),
        ("vivant", "Fête Tōka Ebisu", "foule serrée, mais ce sont des commerçants et des familles de Kyoto. Le 8 est le premier soir."),
    ]),
    "2027-01-09": ("Nishiki : très touristique", [
        ("calme", "Chemin de la Philosophie", "tranquille tôt le matin ; le Ginkaku-ji se remplit ensuite."),
        ("decor", "Marché de Nishiki", "devenu une rue de brochettes pour visiteurs. Teramachi et les rues autour suffisent pour les achats."),
    ]),
    "2027-01-10": ("", [
        ("vivant", "Meiji-jingū et Omotesandō", "du monde un dimanche, surtout des Tokyoïtes encore en visite de Nouvel An."),
        ("calme", "Kiyosumi-Shirakawa", "quartier habité, à préférer à Kagurazaka si l'on veut du calme."),
    ]),
}
