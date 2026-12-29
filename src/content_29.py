# -*- coding: utf-8 -*-
"""Journée du 29 décembre 2026 à Tokyo, écrite le matin même à la demande de Romain : Tsukiji, Asakusa, Ameyoko,
dîner de sushi à Omotesandō, Shibuya, Shinjuku. Chaque lieu porte un lien Google Maps (recherche par nom).
Horaires relevés le 29 décembre au matin ; ce qui n'a pas pu être confirmé pour ce jour précis est signalé."""
from urllib.parse import quote_plus


def m(label, query):
    """Lien Google Maps vers un lieu, par son nom."""
    return f'<a href="https://www.google.com/maps/search/?api=1&query={quote_plus(query)}" target="_blank" rel="noopener">{label}</a>'


def go(label, query, mode="transit"):
    """Lien d'itinéraire Google Maps depuis la position du téléphone."""
    return f'<a href="https://www.google.com/maps/dir/?api=1&destination={quote_plus(query)}&travelmode={mode}" target="_blank" rel="noopener">{label}</a>'


BR = "<br>"

S_INTRO = (
    "Grand ciel bleu, 2 °C le matin, 9 à 10 °C l'après-midi, nuit vers 16 h 35. Une journée d'incontournables que la visite guidée "
    "d'hier n'a pas couverts : le marché au poisson, le grand temple d'Asakusa, le carrefour de Shibuya et les ruelles de Shinjuku. "
    "Tout se fait en métro avec les cartes IC. Chaque nom souligné ouvre le lieu dans Google Maps ; « Itinéraire » lance le trajet depuis là où vous êtes. "
    "Prévoir des espèces : stands du marché, offrandes et petits bars ne prennent souvent pas la carte."
)

S_TSUKIJI = (
    "<b>Y aller.</b> De l'hôtel, station Akihabara de la ligne Hibiya (métro, lettre H, couleur grise), direction Naka-Meguro, 5 arrêts jusqu'à Tsukiji, environ 10 min. "
    "Sortie 1, puis 3 min à pied. " + go("Itinéraire vers le marché", "築地場外市場") + "." + BR + BR +
    "<b>En chemin, 5 min.</b> " + m("Tsukiji Hongan-ji", "築地本願寺") + ", juste à la sortie du métro : un grand temple bouddhiste de 1934 en pierre, d'inspiration indienne, "
    "qui ne ressemble à aucun autre au Japon. Entrée libre, on peut s'asseoir dans la nef." + BR + BR +
    "<b>Le marché.</b> " + m("Tsukiji Jōgai Shijō, le marché extérieur de Tsukiji", "築地場外市場") + " (築地場外市場). La halle de gros et ses enchères au thon sont parties à Toyosu en 2018, "
    "mais le marché extérieur est resté : environ 400 échoppes dans quelques ruelles, où les cuisiniers et les familles de Tokyo font leurs courses. "
    "Ces jours-ci, tout le monde y achète le crabe, le thon et les œufs de saumon du Nouvel An : il y aura foule, c'est le spectacle. "
    "Tous les magasins sont ouverts aujourd'hui (confirmé par le site du marché) ; beaucoup ferment vers 14 h." + BR + BR +
    "<b>À goûter, d'un stand à l'autre.</b>" + BR +
    "• " + m("Yamachō", "築地 山長") + " : omelette japonaise sucrée-salée (tamagoyaki) en brochette, servie chaude, environ 200 yens (1 €)." + BR +
    "• " + m("Saitō Suisan", "斉藤水産 築地") + " : huîtres crues ouvertes devant vous et coquillages de saison." + BR +
    "• " + m("Maguroya Kurogin", "まぐろや黒銀 築地") + " : thon rouge frais en sushi ou en bol, du maigre au très gras ; jusqu'à 12 h 30 ou épuisement." + BR +
    "• " + m("Marutoyo", "おにぎり屋 丸豊 築地") + " : gros onigiri garnis, à emporter." + BR +
    "• " + m("Soratsuki", "築地 そらつき") + " : daifuku à la fraise, pâte de riz et fraise entière, pour finir." + BR + BR +
    "<b>À voir.</b> " + m("Namiyoke Inari-jinja", "波除神社") + ", au bout du marché : le petit sanctuaire des gens du métier, avec deux énormes têtes de lion et des stèles dédiées aux crevettes, aux œufs et aux poissons. "
    "Et " + m("Aritsugu", "有次 築地") + " ou " + m("Masamoto", "築地正本") + ", les couteliers des chefs : on regarde affûter, même sans acheter." + BR + BR +
    "<b>Usages.</b> On mange devant le stand où l'on a acheté ou aux places assises, pas en marchant ; pas de photo des étals sans demander. Les prix sont affichés."
)

S_ASAKUSA = (
    "<b>Y aller.</b> À 5 min à pied du marché, station Higashi-Ginza de la ligne Toei Asakusa (lettre A, couleur rose), direction Oshiage, 7 arrêts jusqu'à Asakusa, environ 12 min. "
    + go("Itinéraire vers Kaminarimon", "雷門 浅草") + "." + BR + BR +
    "<b>Le parcours, dans l'ordre, 1 h 30.</b>" + BR +
    "• " + m("Kaminarimon", "雷門 浅草") + ", la « porte du tonnerre » : la lanterne rouge de 700 kg, gardée par les dieux du vent et du tonnerre. Regardez le dragon sculpté sous la lanterne." + BR +
    "• " + m("Nakamise-dōri", "仲見世通り 浅草") + " : 250 m d'échoppes, l'une des plus vieilles rues commerçantes du Japon. À goûter : les ningyō-yaki, petits gâteaux fourrés cuits devant vous, et les senbei grillés." + BR +
    "• La porte Hōzōmon et ses sandales de paille géantes de 4,5 m, offertes par un village du nord." + BR +
    "• Le grand brûle-encens : on rabat la fumée vers soi, elle passe pour soigner ce qu'elle touche." + BR +
    "• " + m("Sensō-ji", "浅草寺 本堂") + ", le plus ancien temple de Tokyo (fondé en 628). Tirez un oracle (omikuji, 100 yens) : on secoue la boîte, on lit le numéro sur la baguette, on ouvre le tiroir du même numéro. Mauvais présage ? On noue le papier sur le portant et on le laisse au temple. La grande salle ferme à 17 h." + BR +
    "• La pagode à cinq étages, à gauche, puis " + m("Asakusa-jinja", "浅草神社") + ", à droite de la grande salle : sanctuaire de 1649 dédié aux trois fondateurs du temple, rescapé des bombardements de 1945, et presque désert." + BR + BR +
    "<b>Ensuite.</b> " + m("Denbōin-dōri", "伝法院通り 浅草") + ", rue aux façades de style Edo, puis la vue gratuite depuis la terrasse du 8e étage de l'" + m("office de tourisme d'Asakusa", "浅草文化観光センター") +
    ", en face de Kaminarimon (horaires de fin d'année non vérifiés). Enfin le pont " + m("Azumabashi", "吾妻橋 浅草") + " : la rivière Sumida, la tour Skytree et la flamme dorée d'Asahi. La promenade des berges, en contrebas, est le parcours de course à pied repéré dans le guide." + BR + BR +
    "<b>Kimono enfant.</b> " + m("Kirakuya", "きらく屋 浅草店") + ", 1-22-3 Asakusa, dans la galerie couverte Shin-Nakamise : kimonos et yukata d'occasion dès 1 100 yens (6 €), 10 h à 18 h en temps normal. "
    "Tailles enfant et ouverture du jour non confirmées : à voir en passant, sans détour."
)

S_AMEYOKO = (
    "<b>Facultatif, 35 min.</b> Ligne Ginza (lettre G, orange) d'Asakusa à Ueno, 3 arrêts, 5 min. " + go("Itinéraire vers Ameyoko", "アメ横 上野") + "." + BR +
    m("Ameyoko", "アメ横商店街") + " : 500 m de marché sous les voies ferrées, né du marché noir d'après-guerre. Fin décembre, les vendeurs cassent les prix à la criée sur le crabe et le thon. "
    "On le descend d'Ueno vers Okachimachi, puis on reprend la ligne Ginza à Ueno-Hirokōji. À sauter si Tsukiji vous a suffi : la ligne Ginza va directement d'Asakusa à Omotesandō en 30 min."
)

S_DINER = (
    "<b>Y aller.</b> Ligne Ginza jusqu'à Omotesandō, sortie A1, le restaurant est à 1 min. " + go("Itinéraire vers le restaurant", "廻転鮨 銀座おのでら 本店") + "." + BR + BR +
    "<b>" + m("Kaiten Sushi Ginza Onodera, maison mère", "廻転鮨 銀座おのでら 本店") + "</b> (廻転鮨 銀座おのでら 本店), 5-1-6 Jingūmae. Une adresse du guide d'hier : le sushi sur tapis roulant d'une grande maison de Ginza, sans réservation. "
    "Comptez 4 000 à 8 000 yens (23 à 45 €) par personne. Horaires habituels 10 h 30 à 22 h 30, dernière entrée 21 h 30, parfois plus tôt en cas d'affluence ; "
    "<b>horaires du 29 non confirmés</b>, le site de la maison ne répondait pas ce matin." + BR + BR +
    "<b>Comment ça marche.</b> On prend un ticket numéroté à l'entrée et on attend l'appel. Arriver vers 16 h 45, avant le coup de feu du dîner. À table, on commande sur la tablette ou on se sert sur le tapis ; le prix dépend de l'assiette." + BR + BR +
    "<b>À commander.</b> Le trio de thon rouge : maigre (akami), mi-gras (chūtoro), gras (ōtoro). Saint-Jacques (hotate), crevette (ebi), et selon l'arrivage oursin (uni) et œufs de saumon (ikura)." + BR + BR +
    "<b>Si la file décourage.</b> " + m("Midori Sushi, à Shibuya", "梅丘寿司の美登利 渋谷店") + ", 4e étage de Mark City, collé à la gare : institution populaire, ticket numéroté aussi. Horaires de fin d'année non vérifiés."
)

S_SHIBUYA = (
    "<b>Y aller.</b> Ligne Ginza, un arrêt jusqu'à Shibuya (terminus), ou 20 min à pied par l'avenue Aoyama-dōri. " + go("Itinéraire vers le carrefour", "渋谷スクランブル交差点") + "." + BR + BR +
    "• " + m("La statue de Hachikō", "忠犬ハチ公像") + " : le chien qui attendit son maître devant la gare pendant près de dix ans après sa mort. Le rendez-vous de tout Tokyo." + BR +
    "• " + m("Le carrefour de Shibuya", "渋谷スクランブル交差点") + " : tous les feux passent au vert en même temps, jusqu'à 3 000 personnes traversent d'un coup. Traversez-le une fois en diagonale." + BR +
    "• La vue d'en haut, gratuite : la passerelle vitrée entre la gare JR et Mark City, sous la fresque « Le Mythe de demain » de Tarō Okamoto. Payante : " + m("Mag's Park", "MAG's PARK 渋谷") +
    ", terrasse du Magnet by Shibuya109 (environ 1 500 yens, 9 € ; ouverture de fin d'année non vérifiée)." + BR +
    "• " + m("Nonbei Yokochō", "のんべい横丁 渋谷") + ", « la ruelle des buveurs » : une quarantaine de bars de quatre ou cinq tabourets, le long des voies, à 3 min du carrefour. Pour un verre avant Shinjuku."
)

S_SHINJUKU = (
    "<b>Y aller.</b> Ligne JR Yamanote (verte), de Shibuya à Shinjuku, 3 arrêts, 7 min. Prendre la sortie Est. " + go("Itinéraire vers Shinjuku, sortie Est", "新宿駅 東口") + "." + BR + BR +
    "• <b>Les disques, d'abord, car la boutique ferme à 20 h.</b> " + m("Disk Union Shinjuku Jazz", "ディスクユニオン 新宿ジャズ館") + ", 3-34-1 Shinjuku, 3e étage : la référence du vinyle de jazz, avec les pressages japonais. "
    "Repérage pour votre père et votre fils ; l'achat peut attendre le 10 janvier pour ne pas porter les disques douze jours." + BR +
    "• " + m("Kabukichō", "歌舞伎町一番街") + " : l'arche rouge, les néons, et la tête de Godzilla sur le toit du cinéma Toho. On regarde, on ne suit pas les rabatteurs." + BR +
    "• " + m("Hanazono-jinja", "花園神社 新宿") + " : sanctuaire éclairé de lanternes, en plein milieu des néons, où l'on prépare le Nouvel An." + BR +
    "• " + m("Golden Gai", "新宿ゴールデン街") + " : six ruelles et environ 200 bars minuscules dans des baraques d'après-guerre. Beaucoup demandent un droit d'entrée (500 à 1 500 yens, 3 à 9 €) : choisir ceux qui affichent leurs prix en anglais. Pas de photo des gens dans les ruelles." + BR +
    "• " + m("Omoide Yokochō", "思い出横丁 新宿") + ", côté ouest de la gare : la ruelle des brochettes au charbon, dans la fumée. Vous n'aimez pas les abats : demander du yakitori de poulet "
    "(momo, cuisse ; negima, poulet et poireau ; tsukune, boulette) et éviter ce qui s'appelle motsu ou horumon (もつ, ホルモン)." + BR + BR +
    "<b>Retour.</b> Gare de Shinjuku, ligne JR Chūō-Sōbu (jaune, trains omnibus, voie 13 en général), directe jusqu'à Akihabara, 18 min. "
    "C'est le trajet de demain matin en sens inverse : repérez les panneaux des quais 9 et 10, d'où part l'Azusa. " + go("Itinéraire vers l'hôtel", "NOHGA HOTEL AKIHABARA TOKYO")
)

DAY29 = dict(
    title="Tokyo : Tsukiji, Asakusa, Shibuya, Shinjuku",
    head=[("MARCHE", "8 à 10 km dans la journée"), ("TRAJETS", "métro et JR, cartes IC"), ("DÎNER", "sushi sans réservation, vers 16 h 45"), ("NUIT", "Tokyo")],
    photos=[("jp_d29_1.jpg", "Carrefour de Shibuya")],
    sections=[
        ("LA JOURNÉE", S_INTRO),
        ("10 H 15 · MARCHÉ AU POISSON DE TSUKIJI", S_TSUKIJI),
        ("12 H 30 · ASAKUSA ET LE SENSŌ-JI", S_ASAKUSA),
        ("15 H 10 · AMEYOKO, LE MARCHÉ D'UENO", S_AMEYOKO),
        ("16 H 45 · DÎNER DE SUSHI À OMOTESANDŌ", S_DINER),
        ("18 H 00 · SHIBUYA DE NUIT", S_SHIBUYA),
        ("19 H 15 · SHINJUKU DE NUIT", S_SHINJUKU),
    ],
    pratique=[
        "<b>Ce soir, pour demain :</b> sortir les billets de l'Azusa 9 de l'enveloppe Allibert (Shinjuku 9 h 00, Matsumoto 11 h 39) et vérifier gare, voiture et sièges. Départ de l'hôtel à 7 h 45.",
        "Confirmé pour aujourd'hui : tous les magasins du marché de Tsukiji ouverts ; Disk Union Shinjuku Jazz ouvert jusqu'à 20 h. Non confirmé pour ce 29 : stands un par un, Onodera, bars de Golden Gai, terrasses payantes.",
        "S'il faut couper : garder Tsukiji, le Sensō-ji, le carrefour de Shibuya et Golden Gai ; sauter Ameyoko en premier.",
        "Espèces : 10 000 yens (57 €) chacun suffisent pour la journée hors dîner ; distributeurs dans tous les 7-Eleven.",
    ],
    table="Brunch debout au marché de Tsukiji : omelette en brochette, huîtres, thon rouge, daifuku à la fraise. Le soir, sushi sur tapis roulant chez Ginza Onodera, à Omotesandō. Sushi Yuuji, le comptoir conseillé par le guide, était complet : il est réservé pour le samedi 9 janvier à 20 h 30.",
    repere="Pendant 83 ans, jusqu'en 2018, Tsukiji fut le plus grand marché au poisson du monde. Les grossistes sont partis à Toyosu, les échoppes du marché extérieur sont restées et nourrissent toujours les restaurants du quartier de Ginza.",
    trajet=[
        ("10 h 00", "Hôtel → Tsukiji", "métro Hibiya depuis Akihabara, direction Naka-Meguro, 5 arrêts, sortie 1", "15 min", "L"),
        ("12 h 10", "Tsukiji → Asakusa", "à pied jusqu'à Higashi-Ginza, puis ligne Toei Asakusa, direction Oshiage, 7 arrêts", "25 min", "L"),
        ("15 h 00", "Asakusa → Ueno (Ameyoko, facultatif)", "ligne Ginza, 3 arrêts", "5 min", "L"),
        ("15 h 50", "Ueno-Hirokōji → Omotesandō", "ligne Ginza, direction Shibuya, sortie A1", "25 min", "L"),
        ("17 h 50", "Omotesandō → Shibuya", "ligne Ginza, 1 arrêt, ou 20 min à pied", "5 min", "L"),
        ("19 h 05", "Shibuya → Shinjuku", "JR Yamanote, 3 arrêts, sortie Est", "7 min", "L"),
        ("vers 21 h 30", "Shinjuku → Akihabara", "JR Chūō-Sōbu (jaune, omnibus), direct", "18 min", "L"),
    ],
    coince="Onodera fermé ou file trop longue : Midori Sushi à Shibuya (Mark City, 4e étage), ou n'importe quel comptoir de sushi debout des gares. Trop de monde à Tsukiji : remonter à pied vers Ginza (10 min) et déjeuner au sous-sol gourmand d'un grand magasin (depachika). Fatigue en fin d'après-midi : garder Shibuya, laisser Shinjuku, la ligne Ginza ramène de Shibuya à Suehirochō, à 4 min de l'hôtel.",
    options=[
        ("Mont Takao, à la place de la ville", "1 h 20 de train depuis Shinjuku (ligne Keiō), 1 h 30 de montée, bonnes chances de voir le Fuji par ce temps. Quitter le sommet vers 14 h 30 ; bain Gokurakuyu au pied du mont, ouvert jusqu'à 22 h 30."),
        ("Kamakura", "1 h de train (JR Yokosuka) : sentier de Tenen, Grand Bouddha, plage au coucher du soleil. État du sentier et horaires des temples non vérifiés pour aujourd'hui."),
    ],
)

ADDR = [
    dict(kind="voir", name="Marché extérieur de Tsukiji (築地場外市場)", area="Tokyo", zone="Tsukiji", what="Le marché au poisson de Tokyo : environ 400 échoppes de poisson, coquillages, omelettes, couteaux et vaisselle. Brunch debout d'un stand à l'autre. Fin décembre, foule des achats du Nouvel An.",
         address="4-16-2 Tsukiji, Chūō-ku, Tokyo ; métro Tsukiji (Hibiya, sortie 1) ou Tsukijishijō (Ōedo)", website="https://www.tsukiji.or.jp/", maps="築地場外市場", hours="Tous les magasins ouverts du 25 au 30 décembre 2026, dès 6 h environ ; la plupart ferment vers 14 h", booking="sans réservation", day="29 déc.", source="https://www.tsukiji.or.jp/info/2026/11/p14408/"),
    dict(kind="manger", name="Kaiten Sushi Ginza Onodera, maison mère (廻転鮨 銀座おのでら 本店)", area="Tokyo", zone="Omotesandō", what="Adresse du guide du 28 : sushi sur tapis roulant haut de gamme d'une grande maison de Ginza. Thon rouge maigre, mi-gras et gras, Saint-Jacques, oursin selon l'arrivage. 4 000 à 8 000 yens (23 à 45 €) par personne. Ticket numéroté à l'entrée.",
         address="5-1-6 Jingūmae, Shibuya-ku (Il Palazzino Omotesandō, rez-de-chaussée) ; métro Omotesandō, sortie A1", website="https://onodera-group.com/kaitensushi-ginza/", maps="廻転鮨 銀座おのでら 本店", hours="10:30 à 22:30, dernière entrée 21:30, parfois plus tôt ; horaires du 29 décembre non confirmés", booking="sans réservation", day="29 déc. (soir) ; 9 ou 10 janv.", source="https://tabelog.com/en/tokyo/A1306/A130602/13264172/"),
    dict(kind="manger", name="Sushi Yuuji (鮨 侑じ)", area="Tokyo", zone="Ebisu", what="Le comptoir préféré du guide du 28, en sous-sol, quelques places. Menu du soir à 19 500 yens (110 €) ; formule à 9 800 yens (55 €) avec arrivée à 17 h 30 et départ à 19 h. <b>Réservé le samedi 9 janvier à 20 h 30, 2 personnes, confirmation Q4WWPX, au nom de Romain LEGER.</b>",
         address="4-11-9 Ebisu, Shibuya-ku (Cuore Ebisu, sous-sol), à 7 min de la gare d'Ebisu", website="https://www.tablecheck.com/en/sushi-yuji", maps="鮨 侑じ 恵比寿", hours="Lundi au samedi 17:30 à 23:00, fermé le dimanche ; fêtes de fin d'année non vérifiées", booking="réservé : 9 janvier, 20 h 30, confirmation Q4WWPX (TableCheck) ; téléphone 03-6277-0276", day="9 janv. (soir)", source="https://www.tablecheck.com/en/sushi-yuji"),
    dict(kind="voir", name="Golden Gai (新宿ゴールデン街)", area="Tokyo", zone="Shinjuku", what="Six ruelles et environ 200 bars de quelques tabourets dans des baraques d'après-guerre. Droit d'entrée fréquent (500 à 1 500 yens) : choisir les bars qui affichent leurs prix. Pas de photo des gens.",
         address="1-1 Kabukichō, Shinjuku-ku, à 7 min de la sortie Est de Shinjuku", website="", maps="新宿ゴールデン街", hours="La plupart des bars ouvrent vers 19:00 ou 20:00 ; ouvertures de fin d'année non vérifiées", booking="sans réservation", day="29 déc. (soir)", source=""),
    dict(kind="boutique", name="Disk Union Shinjuku Jazz (ディスクユニオン 新宿ジャズ館)", area="Tokyo", zone="Shinjuku", what="La référence du vinyle de jazz à Tokyo, neuf et occasion, avec les pressages japonais. Pour les disques à rapporter : repérage le 29, achat plutôt le 10 janvier.",
         address="3-34-1 Shinjuku, Shinjuku-ku (Juraku Twin B, 3e étage)", website="https://diskunion-shinjyukujazz.blog.jp/", maps="ディスクユニオン 新宿ジャズ館", hours="En semaine 12:00 à 20:00, horaires normaux jusqu'au 30 décembre ; 10 janvier non vérifié", booking="", day="29 déc. (soir) ; 10 janv.", source="https://diskunion-shinjyukujazz.blog.jp/"),
    dict(kind="boutique", name="Kirakuya, kimonos d'occasion (きらく屋 浅草店)", area="Tokyo", zone="Asakusa", what="Kimonos, yukata et obi d'occasion dès 1 100 yens (6 €), dans la galerie couverte Shin-Nakamise. Piste pour un petit kimono d'enfant ; tailles enfant non confirmées.",
         address="1-22-3 Asakusa, Taitō-ku, à 3 min du métro Asakusa", website="", maps="きらく屋 浅草店", hours="10:00 à 18:00 ; fermé pour le Nouvel An, dates non trouvées", booking="", day="29 déc. ; 10 janv.", source="https://livejapan.com/ja/in-tokyo/in-pref-tokyo/in-asakusa/spot-lj0060734/"),
]

TIMELINE_ROW = ("Tsukiji, Asakusa, Shibuya, Shinjuku", "Tokyo", [("walk", "8 à 10 km", "w"), ("train", "métro et JR", "t")])


# ---------------------------------------------------------------- 9 janvier : dîner réservé chez Sushi Yuuji
YUUJI = m("Sushi Yuuji", "鮨 侑じ 恵比寿")
J9_PM = ("Marché de Nishiki et Teramachi pour les derniers achats (papeterie, couteaux, thé), déjeuner sur place. Les valises ne sont plus avec nous : parties d'Osaka le 6 au soir ou le 7 au matin, "
         "elles attendent à l'hôtel de Tokyo. Reprendre le sac de journée à l'hôtel de Kyoto vers 15 h 30, gare de Kyoto à 16 h 30 : le quai des Nozomi vers Tokyo est au 2e étage, côté Hachijō. "
         "Ne pas trop manger dans le train : le dîner est à 20 h 30.")
J9_SOIR = ("Arrivée à Tokyo à 19 h 15. Mitsui Garden Jingūgaien (face au stade national) vers 19 h 50 : enregistrement rapide, on dépose le sac de journée, les valises sont déjà là. "
           "Vers 20 h 00, taxi pour Ebisu, environ 15 min (estimation : 2 000 à 2 500 yens, 11 à 14 €). " + BR + BR +
           "<b>20 h 30 : dîner chez " + YUUJI + "</b> (鮨 侑じ), 4-11-9 Ebisu, immeuble Cuore Ebisu, au sous-sol. Réservation confirmée, n° <b>Q4WWPX</b>, 2 personnes, au nom de Romain LEGER. "
           "Comptoir de quelques places : le chef compose le repas selon l'arrivage, sushis et petites assiettes, menu du soir à 19 500 yens (110 €) par personne, saké ou vin en plus. Compter 2 h. "
           + go("Itinéraire vers le restaurant", "鮨 侑じ 恵比寿") + "." + BR + BR +
           "Retour à l'hôtel en taxi (15 min) ou en train : Yamanote d'Ebisu à Yoyogi, puis une station de ligne Chūō-Sōbu jusqu'à Sendagaya, 25 à 30 min.")
J9_TRAJET = [
    ("vers 19 h 50", "Mitsui Garden Jingūgaien", "enregistrement, sac de journée déposé ; les valises envoyées d'Osaka sont à la réception", "10 min", ""),
    ("vers 20 h 00", "Hôtel → Ebisu", "taxi, environ 15 min ; en train (Sendagaya → Yoyogi → Ebisu) 25 à 30 min, arrivée juste à l'heure", "15 min", "L"),
    ("20 h 30", "Dîner chez Sushi Yuuji", "4-11-9 Ebisu, sous-sol de l'immeuble Cuore Ebisu ; réservation Q4WWPX, 2 personnes", "2 h", "O"),
]
J9_PRAT = ["<b>Dîner réservé à 20 h 30 chez Sushi Yuuji, à Ebisu</b> : confirmation Q4WWPX, 2 personnes, au nom de Romain LEGER, téléphone 03-6277-0276. Train en retard de plus de 20 min : appeler le restaurant (ou faire appeler l'hôtel) pour prévenir ; conditions d'annulation à relire sur le message de TableCheck.",
           "Les valises voyagent sans nous : confiées à la réception de l'hôtel d'Osaka le 6 au soir ou le 7 au matin pour le Mitsui Garden Jingūgaien de Tokyo. Dans le shinkansen, seulement le sac des deux nuits de Kyoto."]
J6_VALISES = "<b>Valises : les envoyer d'Osaka à Tokyo.</b> Le 6 au soir ou le 7 au matin, les confier à la réception du Gate Hotel pour le Mitsui Garden Hotel Jingūgaien Tokyo Premier (nuit du 9), en demandant une livraison au plus tard le 9 ; garder le reçu. Garder un petit sac pour les deux nuits de Kyoto. Le dîner du 9 à Tokyo (20 h 30) suppose d'arriver sans valises."
CHECK_J9 = ("9 janv.", "Dîner chez Sushi Yuuji à 20 h 30 (réservé)", "Ebisu, 4-11-9, sous-sol de l'immeuble Cuore Ebisu ; confirmation Q4WWPX, 2 personnes. Arrivée du Nozomi à 19 h 15, sac déposé à l'hôtel, puis taxi vers 20 h.", "I")


def apply9(days, A, AL):
    k = ("retour", "9")
    days[k]["table"] = "Ekiben léger dans le train ; le soir, omakase au comptoir de Sushi Yuuji, à Ebisu, réservé à 20 h 30."
    AL.HEAD_OVERRIDES[k] = AL.HEAD_OVERRIDES[k][:2] + [("DÎNER", "Sushi Yuuji, Ebisu, 20 h 30, réservé"), ("NUIT", "Tokyo")]
    secs = AL.SECTION_OVERRIDES[k]
    AL.SECTION_OVERRIDES[k] = [secs[0], ("APRÈS-MIDI", J9_PM), ("SOIR", J9_SOIR)]
    tr = AL.TRAJET_OVERRIDES[k]
    tr[2] = ("vers 15 h 30", "Nishiki → gare de Kyoto", "métro Karasuma, 5 min ; sac de journée repris à l'hôtel (500 m de la sortie centrale), les valises sont déjà à Tokyo", "20 min", "L")
    AL.TRAJET_OVERRIDES[k] = tr + J9_TRAJET
    pr = AL.PRATIQUE_OVERRIDES[k]
    AL.PRATIQUE_OVERRIDES[k] = J9_PRAT + [pr[0]]
    AL.PRATIQUE_OVERRIDES[("koya", "6")].insert(1, J6_VALISES)
    AL.CHECK_ITEMS.append(CHECK_J9)
    A.TIMELINE["rows"] = [(r[0], "Kyoto, shinkansen, dîner à Ebisu") + tuple(r[2:]) if r[0] == "9 janv." else r for r in A.TIMELINE["rows"]]


def apply(days, A, AR, G, DM, WX):
    days[("tokyo", "29")].update(DAY29)
    A.TIMELINE["rows"] = [(r[0],) + TIMELINE_ROW + (r[4],) if r[0] == "29 déc." else r for r in A.TIMELINE["rows"]]
    AR.RB_DAYS["2026-12-29"]["plan"].insert(0, ("Notre choix", "Le roadbook laisse la journée libre. Notre programme : marché de Tsukiji, Asakusa, dîner de sushi à Omotesandō, Shibuya et Shinjuku de nuit, détaillé ci-dessus."))
    G.GUIDE = G.GUIDE + ADDR
    DM.DAYS["2026-12-29"] = dict(legs=[("tokyo", None)], night="tokyo", label="Tokyo : Tsukiji, Asakusa, Shibuya, Shinjuku")
    for s in DM.STAYS:
        if s["n"] == 1: s["side"] = "guide le 28 ; Tsukiji, Asakusa, Shibuya le 29"
    WX["2026-12-29"] = ("sun", 2, 10, "prev")
