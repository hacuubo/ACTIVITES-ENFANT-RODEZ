---
name: veille-rodez
description: Procédure hebdomadaire de veille des activités enfants (1-15 ans) à Rodez et 20 km alentour, qui régénère data/events.json et le publie. Utilisée par la Routine du mercredi.
---

# Veille hebdomadaire « Sorties Enfants Rodez »

Objectif : produire un `data/events.json` **exhaustif, vérifié et à jour** couvrant les **16 prochaines semaines** (à partir d'aujourd'hui), pour des enfants de 1 à 15 ans, en famille, seuls ou entre amis, à **Rodez et dans un rayon de 20 km**. Puis valider, committer et pousser.

Ne jamais inventer un événement. Chaque entrée doit provenir d'une page consultée (champ `source`).

## 0. Préparation

1. Se placer dans le dépôt (`git status`). S'il n'est pas cloné : `git clone https://github.com/hacuubo/ACTIVITES-ENFANT-RODEZ` (attacher le dépôt avec `add_repo` si nécessaire).
2. `git fetch origin` puis se placer sur la branche par défaut (`git remote show origin | grep 'HEAD branch'`) à jour.
3. Lire `docs/SCHEMA.md` (format des données) et le `data/events.json` courant (pour conserver les événements encore valides et leurs `id`, qui servent aux favoris des utilisateurs).
4. Créer un dossier de travail dans le scratchpad : un fichier JSON par famille de sources.

## 1. Collecte (répartir sur 5 à 6 agents en parallèle, un par famille A à F)

Pour chaque famille, faire des recherches web (WebSearch, requêtes en français, avec le mois et l'année) puis lire les pages (WebFetch) pour extraire : titre, date(s), horaires, lieu, adresse, tranche d'âge, prix, téléphone, lien de réservation.

### A. Institutions
- Ville de Rodez : https://www.ville-rodez.fr/agenda/ ; Médiathèque : https://mediatheque.ville-rodez.fr/agenda/ ; Ludothèque, Maison des jeunes, centres sociaux, MJC : https://www.mjcrodez.fr/agenda/
- Rodez Agglomération : https://www.rodezagglo.fr/informations-pratiques/agenda-des-manifestations/ ; Musée Fenaille, Musée Soulages (https://musee-soulages-rodez.fr), Musée Denys-Puech, piscine Aquavallon, conservatoire.
- Office de tourisme : https://www.rodez-tourisme.fr/agenda/ (rubriques famille, grands événements, marchés, Noël)
- Département de l'Aveyron : https://aveyron.fr (agenda, archives départementales, Aveyron Culture), https://www.tourisme-aveyron.com
- Mairies (agenda / actualités) : Onet-le-Château, Luc-la-Primaube, Sébazac-Concourès, Olemps, Le Monastère, Sainte-Radegonde, Druelle-Balsac, Baraqueville, Marcillac-Vallon, Bozouls, Laissac-Séverac-l'Église, Salles-la-Source, Pont-de-Salars, Flavin, Agen-d'Aveyron, Calmont, Clairvaux-d'Aveyron, Moyrazès.

### B. Lieux culturels
- Salles : Le Club (Onet), La Baleine (Onet), Amphithéâtre de Rodez, Salle des fêtes de Rodez, La Menuiserie, théâtres et compagnies (⚠️ la « Maison du Peuple » est à **Millau**) (marionnettes, cirque, conte).
- Cinémas : CGR Rodez (séances jeune public, ciné-goûter, avant-premières), festivals de cinéma jeune public.
- Musées et patrimoine : ateliers vacances, visites famille, nocturnes, Journées du patrimoine, Nuit des musées, Fête de la science.
- Librairies et médiathèques : bébés lecteurs, heure du conte, dédicaces jeunesse, salons du livre.

### C. Fêtes, loisirs, saisons
- Fête foraine et foires de Rodez, cirques de passage (Medrano, Zavatta, etc.), carnaval, Halloween, Marché de Noël, patinoire, Père Noël, spectacles de Noël, feux d'artifice, Téléthon, fêtes votives des communes, chasse aux œufs, fête de la musique, 14 juillet, festivals d'été (Estivada…), Rodez plage.
- Loisirs : trampoline park, laser game, bowling, escape game, accrobranche, parcs de loisirs, fermes pédagogiques, poney-clubs, Haras national, Cascades de Salles-la-Source, Terra Memoria (Bozouls), base de loisirs de Pont-de-Salars, piscines : **inclure uniquement des créneaux datés** (animations, horaires vacances, stages), pas l'ouverture permanente.
- Sport : matchs avec animations jeunes (RAF, rugby…), courses familles, fête du sport, baptêmes, tournois ouverts.

### D. Associations, ateliers, ados
- Ateliers datés : éveil musical, créatifs, cuisine, sciences (Petits Débrouillards, Fête de la science), codage, nature (CPIE, LPO Aveyron), parents-enfants, bébés nageurs.
- Stages de vacances (multi-sports, arts, cirque, théâtre, langues) : vérifier le calendrier scolaire zone C.
- Ados 11-15 : concerts, e-sport, ateliers vidéo/podcast, soirées, sorties organisées par les espaces jeunes / PIJ.
- Sources : sites des associations, https://www.helloasso.com (événements Rodez), pages publiques Facebook via recherche, Familles Rurales, Francas, Léo Lagrange, UFOLEP/USEP.

### F. Associations et clubs sportifs (balayage systématique)
Objectif : ne rater aucune occasion sportive ouverte aux enfants **datée** (pas les entraînements hebdomadaires réservés aux licenciés) :
- Portes ouvertes, journées découverte, séances d'essai gratuites (rentrée septembre, janvier, après chaque vacances), baptêmes (plongée, escalade, poney, kayak, voile, tir à l'arc), initiations.
- Stages de vacances (multisports, foot, rugby, tennis, judo, gym, danse, natation, escalade, équitation, cirque, échecs) : programmes de Toussaint, Noël, février, Pâques, été.
- Tournois et compétitions jeunes ouverts au public ou aux non-licenciés, galas de fin d'année, fêtes de club, courses enfants (Rose de Rodez, Monas'trail, trails avec courses kids, Octobre rose), randonnées familles, sorties nature encadrées.
- Événements jeune public des clubs pros ou semi-pros : Rodez Aveyron Football (animations enfants, stages RAF), Rodez Rugby, Rodez Basket, Rodez Handball, Ruthénois volley, Aquavallon (bébés nageurs, animations vacances, nocturnes), patinoire.
- Sources : annuaire des associations de la Ville de Rodez (ville-rodez.fr, rubrique sport / vie associative), Office municipal des sports de Rodez, Rodez Agglomération (équipements : Aquavallon, gymnases, stade), annuaires des communes voisines (Onet-le-Château, Luc-la-Primaube, Sébazac, Olemps, Le Monastère, Baraqueville, Bozouls, Marcillac), comités départementaux de l'Aveyron (CDOS 12, district de football Aveyron, comité rugby Aveyron, judo, gym, tennis, natation, escalade, équitation/CDE 12, cyclisme, athlétisme, handball, basket), UFOLEP/USEP Aveyron, Familles Rurales, MJC (sections sportives), sites et pages Facebook publiques des clubs (via WebSearch), HelloAsso (inscriptions stages), Sport Adapté / handisport Aveyron.
- Requêtes : `club <sport> Rodez portes ouvertes <année>`, `stage <sport> vacances <Toussaint|Noël|février|Pâques|été> Rodez enfants`, `séance d'essai <sport> enfants Rodez`, `tournoi jeunes <sport> Aveyron <mois> <année>`, `baptême poney Rodez`, `course enfants Rodez <année>`, `Aquavallon animations vacances`, `Rodez Aveyron Football stage enfants`.
- Catégorie `sport`, `audience` = `enfant` pour un stage déposé, `famille` pour une course ou une journée découverte parents-enfants, `ados` si 11-15 uniquement.

### E. Agrégateurs et presse (pour ne rien rater)
- https://12.agendaculturel.fr/jeune-public/ , https://oazis.app/sorties/rodez/enfants , Unidivers Rodez, Kidiklik / Citizenkid Aveyron, https://www.ladepeche.fr (Rodez sorties), https://www.centrepresseaveyron.fr (agenda), Sortir en Aveyron, Bougeenfamille, Le Petit Moutard.

Requêtes utiles : `"Rodez" enfants <mois> <année>`, `spectacle jeune public Rodez <mois>`, `atelier enfants Onet-le-Château`, `marionnettes Aveyron <année>`, `cirque Rodez <année>`, `fête foraine Rodez`, `Halloween Rodez`, `marché de Noël Rodez <année>`, `stage vacances <Toussaint|Noël|février|Pâques|été> Rodez enfants`, `ados Rodez sortie <mois>`.

### G. Croisement avec Kefesh (obligatoire, après la collecte A-F)
[Kefesh](https://www.kefesh.fr) est un agenda de sorties à Rodez tenu par des bénévoles ; sa rubrique « Pour les enfants » (https://www.kefesh.fr/pour-les-enfants) sert de **filet de sécurité** : tout ce qu'elle contient et que nous n'avons pas doit être retrouvé à la source et ajouté.
1. Lancer `python3 scripts/kefesh.py --out <scratch>/kefesh_manquants.json` : le script interroge l'API du site (rubrique enfants) et liste les événements à venir absents de `data/events.json`. Avec `--all`, il ajoute la rubrique « L'agenda » (tout public) : y repérer les sorties familiales (spectacles tout public, fêtes, matchs, marchés de Noël) et ignorer les conférences, concerts de bar, soirées adultes.
2. Pour **chaque** événement manquant : ouvrir le lien `source_hint` (site de l'organisateur fourni par Kefesh) ou, s'il manque, chercher l'organisateur (WebSearch `"<titre>" <lieu> <année>`) et lire la page officielle. Vérifier date, horaire, âge, prix, réservation, téléphone. Créer l'entrée au format `docs/SCHEMA.md` avec `source` = page officielle ; si aucune page officielle n'existe, `source` = fiche Kefesh (`kefesh_url`) et ajouter le tag `a-confirmer`. Dans tous les cas, ajouter le tag `kefesh` et renseigner `secondary_sources` avec l'URL de la fiche Kefesh.
3. Si Kefesh donne une date ou un horaire différent des nôtres pour un événement déjà présent, retourner à la source officielle et corriger.
4. Ne rien copier du texte de Kefesh : rédiger `summary` et `description` à partir de la source officielle.
5. Dans le compte rendu : nombre d'événements Kefesh croisés, ajoutés, corrigés, et ceux écartés (hors cible ou hors zone) avec la raison.

## 2. Géocodage

Pour chaque lieu (une fois par lieu) :
```
curl -sS -A "activites-enfant-rodez/1.0" "https://nominatim.openstreetmap.org/search?q=<lieu, ville>&format=json&limit=1"
```
Max 1 requête/seconde. Si introuvable : géocoder la mairie de la commune et le signaler dans `description`. Rejeter tout lieu à plus de 20 km de Rodez (44.3506, 2.5750).

## 3. Assemblage et contrôle

1. Fusionner : `python3 scripts/merge.py --keep-existing --from <aujourd'hui> --to <aujourd'hui + 16 semaines> <fichiers de recherche>` (dédoublonne, retire le passé, trie, écrit `updated_at`).
2. Re-vérifier les événements conservés de l'ancien fichier dont `source_checked` a plus de 3 semaines : rouvrir la source ; supprimer ceux annulés ou introuvables ; mettre à jour `source_checked`.
3. **Contrôle de pertes, obligatoire** — garder une copie de l'ancien fichier avant la fusion
   (`git show HEAD:data/events.json > <scratch>/avant.json`), puis :
   ```
   python3 scripts/qa.py --before <scratch>/avant.json --inputs <fichiers de collecte>
   ```
   `--inputs` attrape les créneaux où la fusion a avalé des séances distinctes (deux stages d'âges différents
   au même endroit), `--before` attrape les fiches de la base qu'aucun agent n'avait reprises et qui ont
   disparu. **Toute disparition qui n'est pas une décision explicite est une perte : la rétablir.**
4. **Réconciliation des champs, obligatoire** — `merge.py` ne remplit que les champs vides, donc toute
   correction d'un agent sur un champ déjà rempli est perdue. Relire les fichiers de collecte, comparer champ
   par champ (**`date`**, `time`, `end_time`, `end_date`, `age_min`, `age_max`, `price`, `days_of_week`,
   `venue`, `address`, `phone`) et réappliquer. ⚠️ **`date` est le champ qu'on oublie** : il n'est jamais
   vide, donc `merge.py` ne le réécrit jamais et une correction de date d'un agent disparaît sans bruit
   (3 cas rattrapés de justesse le 23/12/2026). Quand deux agents proposent deux valeurs différentes pour le même
   champ, garder celle de la base et trancher à la main.
5. **Appliquer les corrections de date, les suppressions et les déduplications directement dans
   `data/events.json` après la fusion**, jamais par un fichier d'entrée : `merge.py` retrouve l'ancienne fiche
   par son `id` et garde « la plus complète », donc l'ancienne valeur.
6. Vérifier la cohérence entre le slug de chaque `id` et son `title` : un écart révèle une fusion ratée d'une
   veille précédente (cas vécu : un `id` « carnet secret » portant le titre d'un atelier de soda).
7. **Réinscrire `source_checked`, obligatoire** — `fuse()` ne remplissant que les champs vides, le
   `source_checked` mis à jour par un agent est écarté dès que la version de la base est jugée « la plus
   complète ». Toute la passe de re-vérification devient alors invisible et la veille suivante redemande le
   même travail (82 fiches concernées le 04/11, dont 77 de l'agent de re-vérification). Après fusion, pour
   chaque `id` qu'un fichier d'agent a émis avec `source_checked` = aujourd'hui, forcer la valeur dans
   `data/events.json`. Ne forcer que ceux-là : une fiche que personne n'a rouverte garde sa date d'origine.
8. Retirer les fiches dont `end_date` (ou `date`) est antérieure au `from` de la période : `merge.py` garde
   tout ce qui finit « après hier », ce qui laisse passer 2 ou 3 événements de la veille du jour J.
9. `python3 scripts/validate.py` doit passer sans erreur (corriger jusqu'à 0 erreur).
10. Contrôle qualité : `summary` d'une phrase claire, `age_min`/`age_max` cohérents, `audience` juste (`ados` si réservé aux 11-15), `price` renseigné, téléphone au format `05 65 00 00 00`, catégories exactes.

## 4. Publication

1. `git add data/events.json` (uniquement les données, sauf correction nécessaire d'un script).
2. Commit : `Veille du <date> : N activités (M nouvelles)`.
3. `git push -u origin <branche par défaut>` (retenter 4 fois avec attente 2/4/8/16 s en cas d'erreur réseau). Le workflow GitHub Pages redéploie l'application automatiquement.

## 5. Compte rendu (fin de session)

Donner en 10 lignes maximum : nombre total d'événements, nouveaux, supprimés, sources injoignables cette semaine, événements notables à venir (fête foraine, cirque, Noël…), et toute anomalie à corriger dans l'application.

## Retours d'expérience (mis à jour à chaque veille)

- **mediatheque.ville-rodez.fr** répond souvent 503 : réessayer plus tard dans la session, sinon passer par les fiches Diffusio de ville-rodez.fr ou par oazis.app.
- **Listes Diffusio** (ville-rodez.fr/agenda, rodezagglo.fr) : seuls ~15 items sont rendus côté serveur et la pagination AJAX ne fonctionne pas ; compléter par les sites des musées et des communes, et par des recherches web ciblées (`site:ville-rodez.fr <mois>`).
- **oazis.app**, **onet-le-chateau.fr** : accessibles via WebFetch uniquement (curl bloqué).
- **aveyron.fr** : anti-bot, contenu inaccessible → utiliser tourisme-aveyron.com et la presse.
- **12.agendaculturel.fr**, **helloasso.com** (listes), **maisondulivre.com** : 403 → passer par WebSearch avec `site:` pour lire les extraits, ou ignorer.
- **Programmes publiés tardivement** : stages MJC (≈3 semaines avant les vacances), Halloween au Haras de Rodez et Noël à Rodez (marché place Foch, patinoire, village du Père Noël : publication en novembre), patinoire d'Onet, Téléthon, animations Aquavallon des vacances. Les rechercher explicitement à chaque veille tant qu'ils ne sont pas publiés.
- **Cirques de passage** : rechercher `cirque Rodez <mois> <année>` et les pages Facebook publiques via la recherche ; aucun n'était annoncé au 19/09/2026.
- **Nominatim** renvoie parfois 429 : attendre 2 s et réessayer ; si un lieu est introuvable, géocoder la mairie et le signaler dans `description`.
- Exclus car au-delà de 20 km : Espalion (Calmont d'Olt), Villefranche-de-Rouergue, Conques, Naucelle.
  ⚠️ **Salmiech figurait à tort dans cette liste** : il est à **18,6 km**, donc EN ZONE (corrigé le 16/12/2026).
- **Sport (collecte du 20/09/2026)** : calendriers de courses fiables pour les épreuves enfants : le-sportif.com, running.life, gotrail.run, jogging-international.net ; matchs de rugby : rodez-rugby.com + rugbyamateur.fr ; judo : calendrier judo-jra.ffjudo.com ; poney : poneyvillage.com ; concours équestres Combelles : rodez-tourisme.fr. Bloqués : HelloAsso (403), kikourou.net (403), rodez.asptt.com (403), Facebook (connexion). Les stages vacances du RAF, du Stade Rodez Athlétisme et de la MJC sont publiés 3 à 4 semaines avant chaque période (⚠️ « Le P'tit Club » n'a **aucune antenne à Rodez** : piste retirée le 23/12/2026) : les rechercher à chaque veille. Les animations vacances d'Aquavallon ne sont annoncées que sur les réseaux sociaux : chercher aussi la presse (Centre Presse, La Dépêche) qui les relaie.
- **Croisement Kefesh (20/09/2026)** : l'API GoodBarber du site répond bien (parfois une connexion réinitialisée : le script réessaie). Sources d'organisateurs bloquées : maisondulivre.com (403), lm-calligraphie.com (403), billetterie.festik.net (JS uniquement) → passer par la presse (12actu.com, lepetitjournal.net) pour confirmer, sinon fiche Kefesh + tag `a-confirmer`. Calendrier du RAF : le site officiel est un widget illisible ; utiliser fotmob.com (heures en UTC, +2 h l'été / +1 h l'hiver) recoupé avec beinsports.com ; une heure « 00:00 » chez beIN signifie « à définir » → laisser `time` à null.
- **Croisement Kefesh (2e passage, 20/09/2026)** : sur 43 événements Kefesh absents, la quasi-totalité étaient adultes (conférences, soirées bar au Krill, dédicaces littéraires, comedy/impro) → aucun ajouté. Un écart de date signalé par Kefesh pour le match RAF-Montpellier (16/10 chez Kefesh vs 19/10 chez nous) s'est révélé être une erreur de Kefesh (slug d'URL beIN trompeur) : la date 19/10 était correcte, confirmée par fotmob.com et footmercato.net. Ne pas corriger aveuglément sur un simple écart Kefesh : toujours recouper avec au moins deux sources sportives avant de changer une date. **la-baleine.eu** publie parfois un PDF de programmation resté sur l'ancienne saison : vérifier la saison affichée avant d'utiliser une info. **ffhandball.fr / rochandball.com** : calendrier en image/JS illisible par WebFetch, passer par de.rodez-tourisme.fr (Terminkalender) ou rodez-tourisme.fr/agenda pour les dates de matchs (l'heure précise y manque souvent). **eterritoire.fr** : 403. **tourisme-aveyron.com** : certaines fiches d'événements renvoient 410 Gone (contenu expiré) même si trouvées par recherche — ne pas les utiliser comme source si la page ne charge plus.
- **Pagination des agendas Diffusio : résolue (veille du 23/09/2026)**. Contrairement à ce qui était noté plus haut, la
  pagination n'est pas morte : ajouter `?id1[currentPage]=N` à l'URL de la liste (ville-rodez.fr, rodezagglo.fr,
  pontdesalars.fr, olemps.fr, lemonastere.fr, moyrazes.fr) et `?ReactWay[currentPage]=N` sur tourisme-aveyron.com.
  On récupère ainsi la totalité des fiches (224 sur ville-rodez.fr, 316 sur rodezagglo.fr) au lieu des 15 premières.
  **C'est la méthode à utiliser en priorité pour les familles A, B et C.**
- **terramemoria.fr** : le domaine n'appartient plus au musée de Bozouls, il redirige vers un comparateur de casinos
  en ligne. Ne plus l'utiliser : passer par tourisme-aveyron.com ou l'office de tourisme Terres d'Aveyron.
- **maisondulivre.com** : Cloudflare (403) en WebFetch comme en curl avec un user-agent de navigateur ; le miroir
  `placedeslibraires.fr` est également en 403. Les animations jeunesse de la librairie ne sont donc vérifiables que
  par la fiche Kefesh → `source` = fiche Kefesh + tag `a-confirmer`, téléphone 05 65 73 36 14 pour confirmation.
- **Rugby (veille du 23/09/2026)** : `rugbyamateur.fr/club/rodez-rugby/calendrier/` donne le calendrier complet de la
  saison avec les horaires (Fédérale 2 : coup d'envoi à 15 h 15) — source la plus fiable, le site du club n'a pas de
  page `/calendrier`. Attention, la page mêle deux lignes le 18/10 (« Rodez - Albi 15 h 00 » et
  « Rodez - Decazeville 15 h 15 ») : l'agenda officiel de la Ville et l'office de tourisme ne connaissent que
  Rodez - Decazeville, retenu seul. À retrancher si un match Albi se confirme.
- **Handball ROC (veille du 23/09/2026)** : `rochandball.com/calendrier/` publie ses calendriers en **images**.
  Utiliser les fiches individuelles `de.rodez-tourisme.fr/terminkalender/<id>-match-n1m-roc-handball---<adversaire>`
  (trouvées par `site:rodez-tourisme.fr Match Roc Handball`) et `unidivers.fr` : les dates y sont fiables, mais
  **l'heure manque toujours** ; la fiche Kefesh donne 19 h pour les matchs N1M.
- **Piège de `scripts/merge.py`** : deux rencontres différentes le même jour dans la même salle sont fusionnées
  (le 26/09/2026, le N1M contre Libourne a écrasé le N3F contre Tournefeuille en gardant l'ancien `id`).
  **Après chaque fusion, comparer les titres des `id` conservés avec la version précédente** et rétablir à la main
  les événements écrasés.
- **Croisement Kefesh (23/09/2026)** : 81 événements à venir, 17 déjà présents, 64 manquants dont la très grande
  majorité d'adultes (conférences, concerts de bar, dédicaces, comedy). Retenus : les 4 matchs N1M du ROC,
  « Chat fait boum ! » (13/01/2027, Krill), l'après-midi T'Choupi et la soirée manga de la Maison du Livre.
  Kefesh redonne **encore** une date fausse pour RAF - Montpellier (16/10 au lieu du 19/10, confirmé par fotmob) :
  ne jamais corriger une date de match sur la seule foi de Kefesh.
- **Nouvelles sources bloquées (23/09/2026)** : staderodez.athle.fr et cda12.athle.fr (503), poneyvillage.ffe.com (503),
  lepetitmoutard.fr (403), conques-marcillac.c3rb.org (403), mediatheque.aveyron.fr (403),
  mediatheque-onet-le-chateau.fr (403), mediatheque.bozouls.fr (503), france-voyage.com (403),
  placedeslibraires.fr (403), mjcllp.fr (rendu 100 % JS, sous-pages en 404 : passer par les fiches de l'office de
  tourisme). Sites de mairie injoignables : marcillac-vallon.fr, laissac-severac-leglise.fr, salles-la-source.fr,
  flavin.fr, calmont12.fr, clairvaux-aveyron.fr, sebazac-concoures.fr, druelle-balsac.fr ; bozouls.fr/agenda est en
  404, la bonne URL est `bozouls.fr/fr/actualites/agenda`.
- **Budget de recherche** : chaque agent épuise ses 200 WebSearch avant la fin. Privilégier WebFetch sur les agendas
  paginés (voir la première puce) et réserver WebSearch aux pistes précises.
- **Orthographe des communes** : écrire `Laissac-Séverac-l'Église` (forme retenue dans les données), pas
  « Laissac-Sévérac l'Église » — sinon l'application affiche deux communes distinctes.
- **Programmes publiés en image : lisibles (veille du 30/09/2026)**. Ce qui bloquait jusqu'ici (« calendrier en
  images », « flyer en JPG ») se règle en téléchargeant le visuel puis en l'ouvrant avec l'outil Read, qui affiche
  l'image : `curl -sS -o /tmp/prog.jpg -A "Mozilla/5.0" <url>` puis Read sur `/tmp/prog.jpg`. C'est ainsi que le
  programme Toussaint 12-17 ans de la Ville de Rodez (`ville-rodez.fr/uploads/2026/09/2026_VACtoussaintS2-Web.jpg`)
  a été dépouillé jour par jour. **À appliquer aussi aux calendriers du ROC Handball.** Aucun OCR n'est installé
  (pytesseract absent) et il n'en faut pas.
- **Pagination : corrections importantes (30/09/2026)**. `rodez-tourisme.fr` **n'accepte pas** `?id1[currentPage]=N` :
  la vraie liste est `/agenda/les-sorties-a-rodez/?listpage=N` (22 pages, 256 fiches). `ville-rodez.fr/agenda`
  exige le **slash final** avant la query. `rodezagglo.fr/agenda/` redirige (301) vers
  `/informations-pratiques/agenda-des-manifestations/?id1[currentPage]=N` (317 fiches) : c'est la **seule** source
  paginée couvrant Onet, Luc-la-Primaube, Olemps, Sainte-Radegonde, Druelle-Balsac, Le Monastère et Sébazac.
  `tourisme-aveyron.com` : `/fr/evenements/agenda-aveyron?ReactWay[d]=~AAAA-MM-JJ~AAAA-MM-JJ&ReactWay[currentPage]=N`.
  `bozouls.fr` sert ses fiches sur `/fr/diffusio/bozouls/<slug>_TFO…`, pas sur `/fiche/agenda/`.
- **`onet-le-chateau.fr/evenements/page/N/`** (WebFetch uniquement) : 104 fiches sur 9 pages, dont tout le programme
  du Patio Centre Social — **la source la plus riche pour Onet-le-Château**, absente des agendas Diffusio. Elle a
  fourni à elle seule une trentaine d'activités le 30/09/2026.
- **`pontdesalars.fr/agenda` et `moyrazes.fr/agenda`** listent les fiches des communes voisines **avec leur distance**
  et affichent les **coordonnées GPS** de chaque lieu : géocodage gratuit, sans passer par Nominatim. Très utile pour
  le Lévezou et le Ségala.
- **`ville-rodez.fr/fiche/agenda/<slug>_TFO…` répond 200** là où `rodez-tourisme.fr/fiche/agenda/<même slug>` renvoie
  404 ou 503 : en cas d'échec sur un slug Tourinsoft, réessayer sur le domaine de la Ville (ou tourisme-occitanie.com).
- **`fest.fr`** : agenda par ville avec rayon de 10 km (`/agenda/aveyron/rodez`), pagination `?start=N`, filtres par
  catégorie, fiches avec adresse et coordonnées. Accessible en WebFetch seulement (curl refusé).
- **`centrepresseaveyron.fr` et `ladepeche.fr`** sont refusés par WebFetch mais **répondent en curl**
  (`centrepresseaveyron.fr/recherche?q=…`, sans slash final).
- **PDF** : `pypdf` est cassé dans l'environnement (`_cffi_backend` manquant) **et `pdfminer.six` n'est pas
  installable** (le module reste introuvable après `pip install` — constaté par trois agents le 02/12/2026).
  **Utiliser `pdftotext -layout`**, et `pdftoppm -r 110 -png` suivi de l'outil **Read** pour les PDF
  vectorisés en images et les arrêtés municipaux scannés. WebFetch refuse les PDF de plus de 10 Mo :
  chercher la version basse définition.
- **Rugby, ambiguïté du 18/10 résolue (30/09/2026)** : ce n'était **pas** un doublon comme supposé le 23/09, mais deux
  rencontres réelles le même jour au stade Paul-Lignon — Fédérale 2 masculine Rodez - Decazeville à 15 h 15 et
  Fédérale 2 féminine Rodez - SC Albi à 15 h 00. Les deux sont désormais en base.
- **Erreurs de saisie des agendas municipaux sur le rugby (30/09/2026)** : sur ville-rodez.fr et rodezagglo.fr, la
  fiche « Rodez - Stade Belvesois » est datée du 13/12 mais son texte annonce le 10 janvier, et la fiche
  « Rodez - Levezou Segala XV » (17/01) contient le texte du match Belvesois. **Faire foi à
  `rugbyamateur.fr/club/rodez-rugby/calendrier/`**, pas aux fiches Diffusio, pour les dates de rugby.
- **Horaires des matchs de Ligue 2** : ne pas mettre `time` à null trop vite. Le 30/09/2026, un calendrier affichait
  « à définir » pour RAF - Reims (04/12) alors que footmercato.net **et** fotmob donnaient tous deux 20 h 00.
  Recouper au moins deux sources avant d'effacer un horaire déjà en base. Rappel du fuseau : fotmob affiche l'**UTC**
  (+2 h jusqu'au 25/10, +1 h ensuite).
- **Kefesh se trompe pour la 3e semaine consécutive** sur RAF - Montpellier (16/10 au lieu du 19/10, confirmé par
  fotmob et footmercato). Ce n'est plus un accident : **ignorer par principe les dates de match données par Kefesh.**
- **Fête foraine de Rodez : pas d'édition d'automne.** Elle se tient au Val de Bourran en mai-juin. En automne, la
  Ville n'organise qu'une foire annuelle et un marché aux chrysanthèmes (fin octobre, sans date fixe). Inutile de la
  rechercher d'octobre à janvier.
- **Piège `days_of_week`** : ne jamais s'en servir pour des dates isolées. Un `dow=[5]` du 23/10 au 11/12 affiche
  8 vendredis au lieu de 2 séances. Pour des dates non régulières, **créer une entrée par date**.
- **Tags** : les agents produisent volontiers des tags accentués et espacés (`Noël`, `marché de Noël`, `à revérifier`),
  affichés tels quels en badges `#…` par l'application. Normaliser systématiquement après collecte : minuscules,
  sans accents, tirets ; et `à revérifier` → `a-confirmer`.
- **Nouvelles sources bloquées (30/09/2026)** : fr.milesrepublic.com (429 + checkpoint Vercel), trainerday.com (403),
  liguesdefoot.fr (403), footmercato.net/club/<club>/calendrier (404 ; les pages `/live/<id>-<match>` fonctionnent),
  worldfootball.net (402), maxifoot.fr (404), aquavallon.fr (DNS inexistant → passer par
  `rodezagglo.fr/informations-pratiques/le-pole-aquatique/`), le-sportif.com/calendrier (404),
  judo-jra.ffjudo.com/agenda (404, utiliser `/evenement`), scorenco.com (JS vide), mjcrodez.fr/en-famille (404),
  luc-la-primaube.fr/agenda (vide sans JS → passer par rodezagglo.fr), aveyron-culture.com (agenda vide).
  Mairies toujours injoignables : sainte-radegonde12.fr, druelle-balsac.fr, laissac-severac-leglise.fr,
  salles-la-source.fr, agen-daveyron.fr, calmont12.fr, clairvaux-aveyron.fr, sebazac-concoures.fr,
  marcillac-vallon.fr, flavin.fr. **Leurs programmes Halloween et Téléthon communaux restent invérifiables.**
- **Hors zone, à ne plus proposer** : Ségur (21,8 km), Bertholène est en revanche à 16,8 km et donc éligible.
- **À rechercher explicitement à la prochaine veille** : le programme définitif de **Noël à Rodez** (marché place
  Foch, patinoire place de la Cité, village du Père Noël, grande roue, petit train : la page
  `rodez-tourisme.fr/agenda/noel/` affichait encore l'édition 2025 au 30/09 — la fiche actuelle repose sur l'appel à
  manifestation d'intérêt et porte `a-confirmer`, **à remplacer dès la publication**) ; patinoire d'Onet à
  l'Athyrium ; **Téléthon de Rodez et de l'agglo** (seul Druelle-Balsac est annoncé, en provisoire) ; **Halloween au
  Haras de Rodez** (toujours rien) ; **stages de Noël** de la MJC de Rodez, de la MJC d'Onet (inscriptions le 28/11),
  du RAF, du Stade Rodez Athlétisme et du Patio — tous attendus vers la mi-novembre ; ateliers « Mes vacances au
  musée » de Noël (Soulages, Fenaille, Denys-Puech) ; avant-premières et ciné-goûters du **CGR Rodez** (publiés à
  2 semaines, son API est bloquée par le proxy) ; animations de Noël des musées et de la médiathèque du 23/12 au
  04/01 ; programmes Toussaint de **Terra Memoria** (05 65 44 69 27) et de l'espace archéologique de **Montrozier**
  (05 65 70 71 45) ; **heures des matchs N3F du ROC** ; calendriers de **Rodez Basket** et du volley ruthénois,
  introuvables cette semaine ; **Fête de la science en Aveyron** (aucun programme départemental publié).

### Veille du 07/10/2026

- **Le piège le plus coûteux de la semaine : les fiches d'agenda qui décrivent l'édition précédente.** Deux cas, tous
  deux détectés par le croisement Kefesh, pas par la collecte :
  - `rodez-tourisme.fr/offres/mes-vacances-de-la-toussaint-au-musee-soulages-rodez-fr-3895769/` est passée en **404** et
    décrivait le programme de l'an dernier : les 5 ateliers « Cinéma d'animation » / « Machinations créatives » qu'elle
    avait fournis le 20/09 étaient **absents du programme officiel** publié le 01/10 par le musée. Supprimés et
    remplacés par les 9 vrais ateliers.
  - `kiwanis.fr/agenda/15eme-salon-chocolat-delices/` est une page d'archive **sans année** annonçant la 15e édition les
    31/10-01/11 ; la vraie édition 2026 est la **20e, les 21 et 22 novembre** (fiche de la Ville).
  **Règle à appliquer :** pour tout événement annuel récurrent, se fier à la **page de l'organisateur** (le musée, le
  club, l'association), jamais à une fiche d'agrégateur ou d'office de tourisme seule ; un numéro d'édition ou une page
  sans millésime est un signal d'alarme. L'**agenda propre du musée Soulages** (`musee-soulages-rodez.fr/fr/agenda/`)
  est plus fiable que les fiches Tourinsoft qui le recopient.
- **Piège de l'ordre des fichiers passés à `merge.py`** : les fichiers sont traités **dans l'ordre de la ligne de
  commande**. Si un fichier de re-vérification **renomme** un événement, il est appliqué *après* les fichiers de
  collecte, et l'événement renommé se retrouve en double (cas vécu : « Extrem'Ados » renommé « NovAdo invite le
  Conservatoire » alors que la collecte avait déjà créé l'entrée sous ce nom). **Passer le fichier de re-vérification
  en premier**, et dans tous les cas faire après fusion un balayage « même date + même heure + même lieu », qui attrape
  ce que `same_event()` laisse passer (noms de salle divergents : « Athyrium » vs « Espace Athyrium », tiret cadratin
  vs trait d'union).
- **`kefesh.py` peut faire un faux positif de doublon** : `same()` conclut à l'identité sur le seul ratio de titre
  (≥ 0,6) sans contrôler la commune. Un « Yoga enfant et famille » à Onet-le-Château a été masqué par un « Atelier yoga
  en famille » à Laissac, même jour même heure. Relire la liste `--dump` et pas seulement les « manquants ».
- **Croisement Kefesh (07/10/2026)** : 172 événements à venir, 57 déjà présents, 115 manquants. 25 ajoutés (ateliers de
  Toussaint du musée Soulages, explorations sensibles du musée Denys-Puech, journée « Onet Cap », yoga enfants/famille),
  2 corrections de fond (Soulages, salon du chocolat), ~85 écartés comme adultes, ~25 hors fenêtre.
  **Kefesh se trompe pour la 4e semaine consécutive** sur RAF - Montpellier (16/10 au lieu du 19/10).
- **Sources nouvellement utiles**
  - **`12actu.com` : la meilleure trouvaille de la semaine.** Agenda structuré en **JSON-LD**, sans paywall :
    `https://www.12actu.com/agenda?categorie=<famille|spectacles|litterature|fetes|sport|cinema|expos|marches|concerts>&page=N`
    (et `/rodez/agenda?...`). Fournit **lat/lng, adresse et âges** → géocodage gratuit, pas besoin de Nominatim.
    À mettre en source paginée prioritaire.
  - `bases.athle.fr/asp.net/liste.aspx?frmbase=calendrier&frmmode=1&frmespace=0&frmdepartement=012&frmsaison=2026|2027`
    (calendrier FFA Aveyron complet — remplace staderodez.athle.fr et cda12.athle.fr, tous deux en 503).
  - `allocine.fr/salle/cinema-W1200/avant-premiere/` (W1200 = CGR Rodez) : les avant-premières, là où l'API du CGR est
    bloquée par le proxy.
  - `unidivers.fr/events/categorie/rodez/` (8 pages) et les fiches `unidivers.fr/event/<slug>-<ville>-aveyron-<date>/` :
    donnent horaire **+ âge + tarif** là où les autres agrégateurs sont muets.
  - `cpie-rouergue.com` (et non `.fr`, qui n'a pas de DNS) : `/cpie-du-rouergue/agenda/month/0/year/0`.
  - `la-baleine.eu/la-baleine-le-theatre/programmation-la-baleine/` affiche bien la saison 2026-2027 (le piège du vieux
    PDF signalé le 20/09 n'existe plus).
  - Les agendas paginés de **ville-rodez.fr et rodezagglo.fr répondent en `curl`** (encoder les crochets :
    `?id1%5BcurrentPage%5D=N`), nettement plus rapide que WebFetch ; les fiches Diffusio `rodezagglo.fr/fiche/agenda/<slug>`
    contiennent **toutes les dates multiples, les âges et les tarifs** (les 9 ateliers Soulages tiennent dans une fiche).
  - `tourisme-aveyron.com` : le filtre de dates `ReactWay[d]` **n'est pas appliqué côté serveur** (4 051 résultats),
    mais la **recherche plein texte `ReactWay[q]=<mot-clé>` marche très bien**.
  - **PDF : `pdftotext` (`/usr/bin/pdftotext`) est installé et fonctionne** — le plus simple. `pdfminer.six` s'installe
    avec `pip install --break-system-packages` mais ne tourne que sous `python3.13` (`python3` est un 3.11 sans le module).
- **Sources nouvellement bloquées** : archives.aveyron.fr (403), ludotheque.ville-rodez.fr (DNS inexistant — la
  ludothèque est intégrée à la médiathèque), competitions.ffbb.com et resultats.ffbb.com (403 / 503),
  ffecompet.ffe.com (403), sport-flash.com (403), lepetitjournal.net (403 en WebFetch **et** en curl),
  sortirenaveyron.com et bougeenfamille.com (**domaines inexistants**), kidiklik.fr/12 (404, pas d'édition Aveyron),
  itftennis.com (page vide), mjc-onet*.fr (502), parc-saint-hubert.com (502), zamcreatif.fr/ateliers (liste les
  ateliers mais **sans dates ni âges**). **HelloAsso est en 403 même sur la page d'un événement précis** : piste à
  abandonner. **`mediatheque.ville-rodez.fr` : 503 sur une dizaine de tentatives réparties sur toute la session**, en
  WebFetch comme en curl — les animations de la médiathèque de Rodez sont invérifiables depuis trois veilles.
- **Pièges de fiabilité** : `fest.fr` **mélange les descriptifs d'une fiche à l'autre** (« Tourne fête » porte le texte
  de « Fa'a'amu ») — ne jamais reprendre ses descriptions, recouper sur 12actu ou unidivers.
  `ladepeche.fr/recherche` répond 200 mais **ignore la requête** (renvoie les derniers articles) : inutilisable.
  `rodez-tourisme.fr/agenda` est désormais **100 % JS** : seules les fiches sont statiques, passer par la pagination de
  ville-rodez.fr et rodezagglo.fr. `oazis.app` a fourni une **représentation fantôme** de Colinet 2026 le 19/11 : la
  fiche officielle de l'agglo ne donne que les **20, 21, 27 et 28 novembre**.
  `centrepresseaveyron.fr` en curl : le corps de l'article est lisible **en entier avant le mur d'abonnement**
  (extraire `<article>` puis dé-baliser).
- **Sport** : **Rodez Basket est descendu en Prénationale** (Centre Presse du 14/09/2026), d'où son absence des pages
  nationales de la FFBB — son calendrier reste introuvable, comme celui du volley (club = **MJC Rodez volley**,
  Prénationale F et Régionale 1 M). Les **heures des matchs N3F du ROC** restent introuvables : rochandball.com publie
  en images (lisibles avec l'astuce `curl` + Read) mais ne donne que des week-ends, et api-dofa.ffhandball.fr est
  injoignable (502). Les 4 matchs N3F de la fenêtre sont en base aux bonnes dates, sans horaire.
  `rugbyamateur.fr/club/rodez-rugby/calendrier/` a confirmé tous les matchs de rugby déjà en base, sans changement.
- **Noël à Rodez : toujours pas de programme au 07/10.** `rodez-tourisme.fr/agenda/noel/` et ses sous-pages affichent
  **encore l'édition 2025-2026** ; `ville-rodez.fr/vivre-a-rodez/.../noel-a-rodez/` est en 404. Seul document officiel :
  l'appel à manifestation d'intérêt `ville-rodez.fr/uploads/2026/07/Appel-a-Manifestation-Noel-2026.pdf`, qui fixe
  l'occupation du domaine public **du 05/12/2026 au 03/01/2027** (marché place Foch + animation familiale place
  d'Armes). ⚠️ **Une recherche web renvoie volontiers « 6 déc. - 4 janv., 27 chalets, grande roue » : c'est le
  programme 2025, à ne pas reprendre.**
- **Fête foraine d'automne : confirmé inexistant** (rappel). Le **marché aux chrysanthèmes** se tient à la salle des
  fêtes « fin octobre / début novembre » **sans date ferme** (`ville-rodez.fr/quotidien/cadre-vie/marches-foires/`) :
  ne pas le saisir tant qu'aucune date n'est publiée. Aucun cirque de passage, aucun feu d'artifice, aucune animation
  Nouvel An dans la fenêtre.
- **Anomalie non tranchée** : le flyer MJC de la Toussaint place la « découverte du flamenco » au **20/10**, la base
  l'a au **23/10**. L'extraction du PDF peut désaligner les étiquettes de date des encadrés : à vérifier par téléphone
  (05 65 67 01 13) ou sur `mjcrodez.mapado.com`.
- **À rechercher explicitement à la prochaine veille** : programme détaillé de **Noël à Rodez** (l'entrée actuelle
  repose sur l'AMIC et porte `a-confirmer`) ; **patinoires** (place de la Cité et Athyrium d'Onet) ; **Téléthon de Rodez
  et de l'agglo** (seul Druelle-Balsac est annoncé) ; **Halloween au Haras de Rodez** (annoncé comme récurrent mais sans
  date 2026 — revérifier vers le 20/10) ; **stages de Noël** de la MJC de Rodez, de la MJC d'Onet (inscriptions le
  28/11), du Patio, du RAF et du Stade Rodez Athlétisme (attendus mi-novembre) ; **« Mes vacances au musée » de Noël**
  (Soulages, Fenaille, Denys-Puech : leurs agendas s'arrêtent au 16/12) ; animations de Noël des musées et de la
  médiathèque du 23/12 au 04/01 ; **ciné-goûters et avant-premières du CGR Rodez** ; **Nuits de la lecture 2027, du 20
  au 24 janvier, thème « l'enfance »** (confirmées au niveau national, aucun programme local publié — dans la fenêtre,
  à chercher en décembre) ; **heures des matchs N3F du ROC**, **calendriers de Rodez Basket (Prénationale) et du volley
  ruthénois** ; marchés de Noël d'Onet, Luc-la-Primaube, Sébazac, Le Monastère, Baraqueville et Pont-de-Salars
  (rien publié) ; **Games of Geek**, de retour à Rodez en 2027 à une date encore inconnue.

### Veille du 14/10/2026

- **La leçon de la semaine : une page officielle peut décrire un état périmé, et l'outil de réservation de
  l'organisateur fait foi contre son propre dépliant.** Trois cas, tous détectés par recoupement, aucun par la
  collecte initiale :
  - **MJC de Rodez** : le flyer PDF des vacances d'automne (`mjcrodez.fr/uploads/.../stages-et-activites-decouvertes-vacances-dautomne-2026.pdf`)
    a été **remanié après publication**. Il plaçait « découverte du flamenco » au 23/10 alors que la billetterie
    **`mjcrodez.mapado.com` donne le mardi 20/10** (deux fiches : 5-7 ans à 10 h, 8-12 ans à 14 h), et il **omet
    8 stages** pourtant ouverts à la réservation (reportage photo « La cathédrale a 500 ans », multisport 6-8,
    couture porte-monnaie, flamenco 8-12, cirque 7-11, cirque 4-6, théâtre enfants 8-12, calligraphie japonaise).
    **`mjcrodez.mapado.com` devient la source primaire de la MJC** ; le PDF n'est qu'un indice. La page d'accueil
    Mapado liste les 37 stages avec date, heure et âge (parsing de `__NEXT_DATA__`), mais **pas les tarifs**
    (12 € + adhésion, lu sur la fiche de chaque stage).
  - **`rugbyamateur.fr` a perdu son statut de référence.** Son calendrier de club affichait le 18/10 **deux matchs
    à domicile incompatibles** (Rodez - Decazeville ET Rodez - Albi) et **réutilisait un même identifiant de match**
    pour la Fédérale 2 masculine et la féminine. Sa fiche de match donnait « sam 17 Oct 2026 » là où **12actu
    (article du 12/10/2026) donne « dimanche 18 octobre à 15 h 15 »**, comme la Ville, l'agglo et unidivers.
    **Nous avons retenu le 18/10** : une page prouvée fausse sur une ligne n'est pas une autorité pour la ligne
    voisine. La règle du 30/09 (« faire foi à rugbyamateur.fr ») est **annulée** : utiliser en priorité la
    chronique hebdomadaire Fédérale 2 de **12actu.com**, et ne corriger une date de rugby que sur deux sources
    concordantes. Conséquence : le match **Rodez - SC Albi féminine du 18/10**, ajouté le 30/09 sur la seule foi
    de cette page, porte désormais `a-confirmer`.
  - **« Le Club » (Rodez) programme hors les murs, et les agendas attribuent ses concerts à Rodez.** « La mère Noël
    est une rockeuse » (12/12) était en base à Rodez : la page de l'organisateur (`leclubrodez.com/etn/...`) la
    situe **salle René Rieux à MILLAU**, hors zone → supprimée. Idem « Crash Test » du 16/01, qui a lieu **au
    Studio d'Onet-le-Château**, pas au Club à Rodez. **Vérifier systématiquement la commune réelle des dates du
    Club** : ses fiches s'intitulent « Le Club à Millau ! », « Le Club à Marcillac ! », « Le Club à Combelles ! ».
- **Deux doublons de fond que `merge.py` ne peut pas voir** (dates de début différentes, donc jamais comparés) :
  deux entrées « bébés nageurs » d'Aquavallon (du 19/09 et du 26/09, même créneau du samedi) affichaient l'activité
  **deux fois chaque samedi** ; et le cross des jeunes de La Primaube existait au 05/11 (article 12actu) et au 07/11
  (calendrier officiel FFA, qui tranche). **Ajouter au contrôle d'après-fusion un balayage « même lieu + même heure
  + même `days_of_week` » sur les récurrents, en plus du balayage par date.**
- **`merge.py` : deux pièges confirmés, à contrôler à chaque fusion.**
  1. `same_event()` fusionne **deux séances d'âges différents le même jour au même lieu** (flamenco 5-7 / 8-12,
     cirque 7-11 / 4-6, yoga enfant 9 h 30 / 14 h, yoga famille 11 h / 15 h 30). Sur cette veille, **23 événements
     distincts ont été avalés** et ont dû être restaurés. Écrire un contrôle de pertes : pour chaque événement
     d'entrée, vérifier qu'un survivant partage sa date **et son heure**.
  2. Une **correction passée par un fichier de fusion peut être annulée** : `merge.py` retrouve l'ancienne fiche
     par son `id` et garde « la plus complète », donc l'ancienne date. La correction du flamenco a été perdue
     ainsi. **Appliquer les corrections de date directement dans `data/events.json` après la fusion**, pas via un
     fichier d'entrée.
- **Sources nouvellement utiles**
  - **`tourisme-aveyron.com` : filtre géographique non documenté** `?ReactWay[geo]=44.53~2.82~44.17~2.32&ReactWay[currentPage]=N`
    → 1 323 fiches, 430 dans la zone, **pagination serveur fonctionnelle**. Bien supérieur à la recherche plein
    texte `ReactWay[q]` (qui ne marche plus, et dont les tirets cassent la requête : écrire `noel`, pas `marche-de-noel`).
    C'est la meilleure source pour les **petites communes** (Arvieu, Bertholène, Laissac, Salles-la-Source, Mayran,
    Goutrens, Clairvaux).
  - **`ville-rodez.fr/fiche/agenda/...` relaie la médiathèque de Rodez** alors que `mediatheque.ville-rodez.fr` est
    en 503 depuis cinq veilles : c'est par là qu'on obtient la soirée jeux de la ludothèque et les lectures partagées.
  - `liguesdefoot.fr` répond en ajoutant **`.md`** à l'URL (`/en/clubs/r/rodez-af.md`) ; `foot-direct.com/live/<id>-<slug>` ;
    `api.sofascore.com/api/v1/team/<id>/events/next/0` (dates fiables, horaires génériques) ;
    `www.athle.fr/competitions/<id>` pour les fiches FFA. `judo-jra.ffjudo.com/evenement` (pas `/agenda`).
  - `allocine.fr/salle/cinema-W1200/evenements/` (onglet Événements du CGR, en plus de `/avant-premiere/`).
  - `curl -sSL` **obligatoire** sur `pontdesalars.fr/agenda` et `moyrazes.fr/agenda` (0 octet sans `-L`), et sur
    `cpie-rouergue.com` (redirige vers `www.`).
- **Sources nouvellement bloquées ou inutiles** : `rodezaf.fr` (502), `haras-rodez.fr` (502), `occitanie.basketball`,
  `basketoccitanie.fr`, `occitanie.ffvb.org`, `api.ffbb.app` (403), `science-en-aveyron.com` (406),
  `salleslasource.fr` (refuse curl, passe en WebFetch), `la-baleine.eu` (tue la connexion en curl, passe en WebFetch),
  `aveyron.lpo.fr/agenda` (vide), `lesfrancasderodez.fr` (périmé), `musees.aveyron.fr`, `theatredes2points.fr`.
  `unidivers.fr` et `fest.fr` ne sont que des **miroirs du même flux DATAtourisme** que tourisme-aveyron : rien de
  neuf à y chercher. `centrepresseaveyron.fr/recherche` répond mais son classement ignore largement la requête.
  `rodez-tourisme.fr/agenda/noel/` affiche **toujours l'édition 2025-2026**.
- **Fiabilité des agrégateurs** : 12actu **et** tourisme-aveyron datent « Rugby Rodez - Stade Belvésois » au
  13/12/2026 alors que le **descriptif de leur propre fiche dit « le 10 janvier »** (date retenue en base). Lire le
  corps des fiches, pas seulement leur champ date. Une fiche « fibule » de Montrozier portait une **note de
  l'éditeur demandant sa suppression** → écartée.
- **Noël 2026 : absence désormais établie, pas un échec de recherche.** Les 229 fiches de `ville-rodez.fr/agenda` et
  les 324 de `rodezagglo.fr` ont été parcourues : **zéro** occurrence de « patinoire », « Père Noël », « grande
  roue », « petit train », « marché de Noël Rodez », « Téléthon ». Seul document officiel : l'AMI
  `ville-rodez.fr/uploads/2026/07/Appel-a-Manifestation-Noel-2026.pdf` (domaine public **du 05/12/2026 au
  03/01/2027**), qui fonde l'entrée actuelle avec `a-confirmer`. Aucune patinoire (place de la Cité ni Athyrium),
  aucun marché de Noël communal (Onet, Luc, Sébazac, Monastère, Olemps, Bozouls, Baraqueville, Marcillac), aucun
  Téléthon hors Druelle-Balsac, aucun cirque de passage. **Halloween au Haras de Rodez : rien à trois semaines de
  l'échéance, sur trois veilles — l'édition 2026 n'aura probablement pas lieu.**
- **Fête de la science en Aveyron : déjà passée** (début octobre, Pont-de-Salars et Saint-Affrique le 10/10). Ne pas
  la chercher en novembre. **« Games of Geek » a été renommé Anim'Aveyron et déplacé à Druelle-Balsac**, édition
  2026 en septembre : la piste « retour en 2027 » est caduque.
- **Question de zone à arbitrer avec le propriétaire du projet** : Arvieu (19,1 km) et Goutrens (19,2 km) sont dans
  le rayon **à vol d'oiseau**, comme le prescrit la procédure, mais à **≈ 30 km par la route**. 9 activités en
  dépendent. Si le critère doit devenir routier, le préciser dans `docs/SCHEMA.md` et dans `scripts/validate.py`.
- **À rechercher explicitement à la prochaine veille** : programme de **Noël à Rodez** (l'entrée repose toujours sur
  l'AMI) ; **patinoires** ; **Téléthon** de Rodez et de l'agglo ; **marchés de Noël** communaux ; **stages de Noël**
  de la MJC de Rodez (aucune offre JPS2 sur Mapado au 14/10), de la MJC d'Onet (inscriptions le 28/11), du Patio, du
  RAF et du Stade Rodez Athlétisme ; **« Mes vacances au musée » de Noël** (les agendas des trois musées s'arrêtent
  au 16/12) ; animations de Noël de la médiathèque et des musées du 23/12 au 04/01 ; **ciné-goûters du CGR** ;
  **Nuits de la lecture 2027 (20-24 janvier, thème « l'enfance »)**, à chercher en décembre ; **heures des 4 matchs
  N3F du ROC** (`api-dofa.ffhandball.fr` en 502 depuis 3 veilles) ; **calendriers de Rodez Basket** (Prénationale,
  site figé en août 2025) **et du volley MJC Rodez** ; les 5 matchs à domicile de **Rodez AF 2 en National 2**
  (dates et horaires connus, **stade non confirmé** — le Domaine de Vabre est le centre de formation) ; programmes
  de vacances de **Terra Memoria** (05 65 44 69 27) et de **Montrozier** (05 65 70 71 45). **Janvier restera creux
  jusqu'à une veille de décembre** : les programmes MJC, centres sociaux, médiathèques et musées de janvier ne sont
  pas publiés au 14/10.

### Veille du 21/10/2026

- **La leçon de la semaine : `merge.py` avale aussi les événements de la base que personne ne ré-émet.**
  Le contrôle de pertes écrit le 14/10 comparait les *fichiers d'agents* au résultat ; il ne voyait donc pas
  disparaître une fiche déjà en base qu'aucun agent n'avait reprise. Huit événements ont été perdus ainsi
  (les 3 créneaux de yoga du Studio Sport Santé des 21 et 28/10, l'initiation couture d'Aubéria du 23/10,
  la boule de Noël en art floral du 05/12), absorbés par un événement voisin du même lieu au titre proche.
  **Faire les deux contrôles à chaque fusion** : `python3 scripts/qa.py --before <events.json d'avant>
  --inputs <fichiers d'agents>`. Le premier bloc attrape les créneaux réduits, le second les titres disparus.
  Toute disparition qui n'est pas une décision explicite est une perte à rétablir.
- **`merge.py` ne remplace jamais un champ déjà rempli** (`fuse()` ne complète que le vide) : **toutes les
  corrections des agents sur un champ non vide sont silencieusement perdues**. Cette semaine, **209 valeurs**
  (âges du dessin et du BMX de la MJC, horaires, tarifs, `end_time`) ont dû être réappliquées après fusion en
  relisant les fichiers d'agents et en comparant champ par champ. **Prévoir systématiquement cette passe de
  réconciliation**, et traiter les désaccords entre agents à part : quand deux agents proposent deux valeurs
  différentes pour le même champ, garder celle de la base et trancher à la main (13 cas, dont 11 de simple
  formulation).
- **Une fiche corrompue survit aux veilles.** L'identifiant `atelier-fabrique-ton-carnet-secret_2026-10-22_rodez`
  portait depuis le 14/10 le **titre, le lieu, l'heure et le tarif de l'atelier « réalise ton soda naturel »**
  d'Aubéria, avec la *description* du carnet secret : une fusion de deux ateliers distincts. Les deux ont été
  séparés. **Contrôler la cohérence entre le slug de l'`id` et le `title`** : un écart signale une fusion ratée
  d'une veille précédente, invisible pour `validate.py`.
- **Halloween au Haras de Rodez a bien eu lieu — l'absence d'arrêté n'est pas une preuve d'absence.**
  Un agent avait conclu à l'annulation en constatant qu'aucun arrêté d'occupation du domaine public ne la
  mentionnait. Le raisonnement est faux : **la Ville, organisatrice, ne s'auto-délivre pas d'autorisation.**
  Le programme officiel existe : `ville-rodez.fr/uploads/2026/10/2026_PROG-halloween.pdf` (31/10, 16 h-21 h,
  escape game, maquillage, lectures, chemin de la peur de 18 h 30 à 21 h). Kefesh, seul à l'annoncer, avait
  raison. Indice utile : sur Kefesh, un slug **sans `copie-de-`** désigne une fiche créée pour l'édition en
  cours, pas un report de l'an dernier.
- **Sources nouvellement utiles**
  - **`ville-rodez.fr/sports-loisirs/culture-loisirs/animations/`** : la page qui porte les **PDF de programmes
    municipaux** (`uploads/2026/10/2026_PROG-halloween.pdf`). **C'est par là qu'arrivera le programme de Noël**,
    pas par l'agenda Diffusio. À ouvrir à chaque veille.
  - **`ville-rodez.fr/quotidien/vie-municipale/actes-reglementaires/?id1%5BcurrentPage%5D=N`** (8 pages, curl) :
    **les noms de fichiers des arrêtés datent les manifestations avant leur publication dans l'agenda.** Ils ont
    livré le marché aux chrysanthèmes (29/10 → 01/11), le manège forain de la place du Bourg (02/10 → 03/01) et
    la bourse aux jouets de l'APE Jeanne d'Arc. Le PDF lui-même ne contient qu'un accusé de réception
    préfectoral : **le nom du fichier est la seule information exploitable**, mais il porte l'objet et les dates.
    La patinoire y apparaîtra en novembre (elle avait son arrêté en 2024).
  - **`https://www.ville-rodez.fr` (page d'accueil nue, en curl)** : porte des blocs d'actualité **absents de
    l'agenda paginé** — c'est là qu'étaient les dates du marché de Noël.
  - **`billetterie.rodezaveyronfootball.com`** : rendu côté serveur, les 3 prochains matchs avec journée, jour,
    date, heure et stade. **Source primaire du RAF** (`rodezaf.fr` toujours 502 ; le calendrier de
    `rodezaveyronfootball.com` est un widget Opta vide, son flux en 403). En revanche
    `rodezaveyronfootball.com/classement-calendrier-2026-2027-division-3-feminine/` sert le **calendrier D3F
    complet en HTML statique**.
  - **`ffvbbeach.org/ffvbapp/resu/`** : tout le volley de la Ligue Occitanie, **code ligue `LILR`** (pas `LIOC`).
    `vbspo_calendrier_export.php?saison=2026/2027&codent=LILR&poule=<CODE>&calend=COMPLET` renvoie un **CSV**
    (cp1252, `;`, colonnes Date/Heure/EQA/EQB/Salle). Poules du MJC Rodez volley : `M1O`, `F1O`, `COM`, `FCA`.
    A débloqué 9 matchs — et corrigé le niveau du club : **Régionale 1 masculine et féminine**, pas Prénationale.
  - **`mjcrodez.mapado.com/event/<id>-<slug>`** : le slug nu est en 404, il faut le préfixe `/event/`. La fiche
    expose `entities.eventDates` (dates réelles) et `ticketPrices` (en centimes), que la page d'accueil n'a pas.
    **`eventDates` fait foi contre le texte de la fiche** (celle de « Minecraft le Grand Studio » annonce le
    22/10 alors que ses dates sont les 28-29). `mjcrodez.fr/agenda/` complète Mapado avec les rendez-vous
    **gratuits des clubs** (Roll'Dez, échecs, impro), que la billetterie ne porte pas.
  - **Les agendas propres des trois musées**, tous en curl : `musee-soulages-rodez.fr/fr/agenda/` (**`-L`
    obligatoire**, fiches `/fr/fiche/agenda/<slug>` sans slash final), `musee-fenaille.rodezagglo.fr/agenda/`
    (fiches `/fiche/agenda/<slug>/` **avec** slash) et `musee-denys-puech.rodezagglo.fr/agenda/` (fiches
    `/agenda/fiche/<slug>`, **ordre inversé**). Ils donnent heure de début **et** de fin, âge et tarif détaillé.
    Les domaines `musee-fenaille-rodez.fr` et `musee-denys-puech-rodez.fr` **n'existent pas**.
  - **`centrepresseaveyron.fr/aveyron/<commune>/`** : pages de rubrique par commune (≈ 20 derniers articles),
    lisibles en curl — **la** source des programmes de vacances des médiathèques et des réunions Téléthon
    (`?page=N` est ignoré). Et `recherche?q=<mots+séparés+par+des+plus>` **marche** avec `curl -sSL` (le `-L`
    est obligatoire) quand on empile des mots-clés précis ; le corps de l'article est entier dans `<article>`,
    ou dans le champ `articleBody` du JSON-LD, avant le mur d'abonnement.
  - **`12actu.com/recherche?q=<mots>`** : la seule recherche de presse locale réellement fiable — idéale pour
    **prouver une absence** (« patinoire » ne renvoie que des articles de 2024-2025). ⚠️ sur son agenda, le
    paramètre `?categorie=` n'est pas appliqué sur les premières pages, et le JSON-LD est un **`ItemList`** :
    il faut parcourir `itemListElement[].item`, un `finditer` sur `"@type":"Event"` ne trouve rien.
  - `bases.athle.fr/...` **redirige** (« Object moved ») vers `www.athle.fr/bases/liste.aspx?...` : utiliser
    `curl -sSL`. Et `frmsaison=2026|2027` ne renvoie que l'**année civile 2026** : pour janvier-février 2027,
    interroger `frmsaison=2027|2028`. Les fiches `athle.fr/competitions/<id>` donnent les catégories admises,
    ce qui permet d'écarter les courses sans épreuve enfants.
  - `rochandball.com/billetterie-roc-aveyron-handball-4.html` : **gratuit pour les moins de 16 ans**, portes à
    18 h, Amphithéâtre. `liguesdefoot.fr/en/clubs/r/rodez-af.md` (avec le `www.` et `-L`) donne tous les
    championnats d'un club avec horaires ISO (`00:00` = horaire non fixé) et la liste de ses terrains.
    `api.sofascore.com/api/v1/search/all?q=<nom>` pour les ids : **Rodez AF = 6925** (4120 est l'id fotmob),
    Onet-le-Château = 455821, Rodez 2 = 398297.
  - `tourisme-aveyron.com` : le filtre géo `?ReactWay[geo]=44.53~2.82~44.17~2.32&ReactWay[currentPage]=N` donne
    **1 289 occurrences sur 62 pages, soit 537 fiches uniques dont 460 dans la zone**. La liste expose
    `data-lat`/`data-lng` : géocodage gratuit. La recherche `ReactWay[q]` **remarche** (sans tirets).
    ⚠️ sa pagination s'arrête vers le 15/01/2027 : les fiches de fin janvier et de février n'y sont pas encore.
- **Sources nouvellement bloquées ou à abandonner**
  - **`fest.fr` : toutes ses dates sont décalées d'un jour** (Monas'trail, soirée fluo UpZone et Bec Verseur
    annoncés le 30/10 au lieu du 31 ; salon du mariage et pickleball le 23 au lieu du 24). S'ajoute au mélange
    de descriptifs déjà connu → **source à abandonner**.
  - **`oazis.app` : 5e représentation fantôme** (une séance de flamenco à la MJC le 23/10 que la billetterie ne
    connaît pas). Au passage, cela **tranche l'anomalie laissée ouverte le 07/10** : le flamenco était bien le
    20/10, il n'y a jamais eu de séance le 23. À ne plus utiliser qu'en dernier recours, toujours recoupé.
  - `mediatheque.ville-rodez.fr` : ce n'est plus un 503 mais une **connexion réinitialisée**, 7e veille sans
    accès. `conservatoire-aveyron.fr` : **502** (nouveau). `billetterie.rodezagglo.fr` : refusé par le proxy.
    `rugbyamateur.fr` : **403 en curl mais accessible en WebFetch** (et il n'affiche plus le doublon du 18/10).
    `onet-le-chateau.fr` : **418** en curl, WebFetch continue de marcher.
    `medias.hit.enaveyron.fr/fiches/.../documents/*.pdf` : 403, les PDF de programme des fiches Tourinsoft ne
    sont plus téléchargeables. `scorenco.com`, `api-dofa.ffhandball.fr` (4e veille), `rodez-rugby.com`,
    `upzone360.fr`, `occitanie.ffbb.com`, `aveyron.basketball`, `rodezbasket.fr`, `mjcrodezvolley.fr`,
    `leptitclub12.fr` : morts ou injoignables. `ladepeche.fr` est **inutilisable dans son ensemble**
    (sa recherche comme ses pages de commune, qui servent des articles d'autres départements).
  - **`terramemoria.fr` : un avis en ligne dit « closed indefinitely »** et « Terra Memoria » ne renvoie plus
    aucune fiche d'agenda. **Vérifier par téléphone au 05 65 44 69 27** avant de le rechercher encore.
- **Noël 2026 : le robinet s'est ouvert, mais à moitié.** Le **marché de Noël de Rodez se tient du 11 au 31
  décembre** (et non du 05/12 au 03/01 comme le laissait croire l'appel à manifestation d'intérêt de juillet) :
  **la Ville reprend l'organisation en régie**, 20 chalets « 100 % aveyronnais », ouverture dim.-jeu. 10 h-19 h
  et ven.-sam. 10 h-21 h. **L'emplacement n'est pas arrêté** (place Foch ou carrefour Saint-Étienne, mais ni
  place de la Cité, ni place du Bourg, ni place Emma-Calvé). Sources : page d'accueil de `ville-rodez.fr` et
  Centre Presse du 15/10. Le « village féérique » est commandé (marché public attribué 99 995,50 € HT, décision
  `uploads/2026/09/DEC2026-271-26007-festivites-de-noel.pdf`) mais **patinoire, grande roue, village du Père
  Noël et petit train ne sont toujours pas datés** ; l'adjointe les annonce « prochainement ».
  ⚠️ Rappel : une recherche web ressort « 6 déc. - 4 janv., 27 chalets » = **édition 2025**.
  `rodez-tourisme.fr/agenda/noel/` affiche encore 2025 pour la **4e veille**.
- **RAF - Reims a été déplacé au lundi 7 décembre à 20 h 45** (au lieu du 04/12 à 20 h). Confirmé
  indépendamment par trois agents et six sources (billetterie officielle, footmercato, fotmob à 19 h 45 UTC,
  liguesdefoot, lesnouvellesdufoot). **Kefesh annonçait 04/12, comme notre base** : la règle « ignorer les dates
  de match de Kefesh » reste bonne, mais elle ne suffit pas — **notre propre base peut être périmée**. Recouper
  les matchs à domicile avec la billetterie du club à chaque veille.
- **Questions de zone à arbitrer avec le propriétaire du projet** (le critère de la procédure est le vol
  d'oiseau) : **Salmiech est à 18,6 km**, donc dans le rayon, alors que la procédure la liste en hors zone —
  3 ateliers enfants y ont été écartés par respect de la consigne. **Arvieu (19,1 km) et Goutrens (19,2 km)**
  sont dans le rayon mais à ≈ 30 km par la route, et 9 activités en dépendent. **Castanet ressort à 20,2 km**
  (écartée). Si le critère doit devenir routier, le préciser dans `docs/SCHEMA.md` et dans `scripts/validate.py`.
  Une coordonnée visiblement fausse chez tourisme-aveyron : **Viala-du-Tarn** donné à 18,9 km alors que la
  commune est près de Millau.
- **Trous enfin comblés cette semaine** : volley ruthénois (9 matchs), Halloween au Haras, cirque de passage
  (**Cirque Olympia à Sébazac-Concourès**, 30/10, 31/10 et 01/11 — le premier depuis six veilles), Téléthon hors
  Druelle-Balsac (Le Vibal, Saint-Christophe-Vallon, Muret-le-Château, Marcillac, Olemps), marché aux
  chrysanthèmes, animations de vacances d'Aquavallon, médiathèque d'Olemps, cyber-base de Marcillac.
- **À rechercher explicitement à la prochaine veille** : le **programme des fêtes de fin d'année de Rodez**
  (patinoire, grande roue, village du Père Noël, petit train, forêt lumineuse — surveiller
  `ville-rodez.fr/sports-loisirs/culture-loisirs/animations/` et les actes réglementaires de novembre) ;
  **l'emplacement du marché de Noël** ; **Téléthon de Rodez et d'Onet** (toujours rien) ; **patinoire de
  l'Athyrium** ; **stages de Noël** de la MJC de Rodez (guetter des offres « JPS2 » sur Mapado), de la MJC
  d'Onet (inscriptions le 28/11), du Patio, du RAF et du Stade Rodez Athlétisme ; **« Mes vacances au musée »
  de Noël** (les trois agendas s'arrêtent entre le 27/11 et le 16/12) ; **programme vacances de Noël 11-17 ans
  de la Ville** (chercher un `2026_VACnoel*-Web.jpg` dans `uploads/2026/11/` et `/12/`) ; **programmes mensuels
  de novembre et décembre des maisons de quartier** ; **ciné-goûters du CGR** (rien pour la 3e veille) ;
  **Nuits de la lecture du 20 au 24 janvier 2027, thème « l'enfance »** (confirmées au national, aucun programme
  local) ; **heures des 4 matchs N3F du ROC** (5e échec) et **calendrier de Rodez Basket** en Prénationale
  (3e échec — les deux demandent probablement un appel au club) ; **jour et stade des 4 matchs à domicile de
  Rodez AF 2** en National 2 (liguesdefoot et Sofascore se contredisent d'un jour) ; **programmes de janvier**
  des MJC, centres sociaux, médiathèques et musées, qui laissent le mois à 37 entrées.
- **Anomalies restées ouvertes** : l'horaire de « Passages » au Théâtre des 2 Points (08/01/2027) est donné à
  **20 h** par le producteur et l'agglo, à **20 h 30** par la MJC exploitante et par Kefesh — deux sources de
  chaque côté, entrée laissée à 20 h avec `a-confirmer`. L'expo « Chambres adolescentes » aux Capucines est
  donnée au **22/11** par l'agenda et au **26/11** par Centre Presse. « NovAdo fait court » est en base au
  **15/11 à 17 h** alors que la billetterie ne connaît qu'un « NovAdo fait son cinéma » le **06/03/2027**.
  L'horaire de « L'après-midi T'Choupi » (24/10) a été aligné sur Kefesh (15 h 30) faute d'accès à
  `maisondulivre.com`, en 403 depuis le début.

### Veille du 28/10/2026

- **La leçon de la semaine : le contrôle de pertes doit se faire par `id`, pas par titre.** Le bloc
  « titres disparus » de `qa.py` compare les titres à 0,85 de similarité : il ne voit donc **pas** une fiche
  écrasée par une voisine au titre proche. Cinq pertes lui ont échappé et n'ont été trouvées qu'en comparant
  les **ensembles d'`id`** avant/après (les séances BMX 4-6 ans et dès 11 ans de la MJC des 28 et 30/10,
  la 2e séance de crochet du 28/10). **`qa.py` porte désormais trois contrôles nouveaux**, à lire à chaque
  fusion : `== IDS DISPARUS ==` (chaque ligne doit être une suppression voulue), `== CHANGEMENTS D'ID ==`
  (un id refait fait perdre les favoris de l'utilisateur : rendre l'ancien) et
  `== COMMUNE DE L'ID ≠ CHAMP city ==`.
- **Deux fiches corrompues, toutes deux par le préfixe de lieu sur 12 caractères.** `same_event()` considère
  deux lieux identiques si `norm(venue)[:12]` concorde : or **« Salle des fêtes de Bertholène » et « Salle des
  fêtes de Pont-de-Salars » donnent tous deux `salle-des-fe`**. Le 13/12, l'id du marché de Noël de Bertholène
  s'est retrouvé avec le titre, le lieu et la source de celui de Pont-de-Salars (et Pont-de-Salars avait
  disparu) ; le 31/10, l'id de la soirée Halloween de l'APE de Clairvaux portait le contenu de celle de Rodez.
  **Le contrôle `COMMUNE DE L'ID ≠ CHAMP city` attrape ce cas en une ligne** — c'est le plus rentable des trois.
  Un troisième cas, sans écart de commune : l'id de l'« Atelier Archi » de la galerie Sainte-Catherine portait
  le titre de l'expo « Pierres en mouvement » (même lieu, mêmes dates), et l'expo avait disparu.
- **Noël à Rodez : la percée est venue des actes réglementaires, pas de l'agenda.** La décision du Maire
  `ville-rodez.fr/uploads/2026/10/DEC2026-303-contrat-de-cession-spectacles-Noel-2026.pdf` (23/10) **date les
  5 déambulations de la Cie Les Enjoliveurs** : 12/12 « Noël enchanté », 13/12 « Le manège aux écureuils »,
  19/12 « Ça Cartoon !!! », 20/12 « Pachy, la danse des éléphants », 22/12 « Happy Noël » (gratuit, 2 × 50 min
  ou parade d'1 h 30, horaires « à déterminer sur la feuille de route »). L'arrêté
  `AG-2026-0847-ODP-C-S_Reglement-marche-de-noel_du-11-12-au-31-12.pdf` **confirme le marché du 11 au 31/12**.
  **Contrairement aux arrêtés AG/VP dont seul le nom de fichier est exploitable, les décisions du Maire
  `DEC2026-xxx` ont un contenu lisible intégral** (contrats de cession : dates, lieux, montants). À ouvrir en
  priorité à chaque veille. ⚠️ **L'URL des actes a déménagé** : `ville-rodez.fr/ville/mairie/conseil-municipal/
  actes-reglementaires/` (l'ancienne `/quotidien/vie-municipale/...` renvoie 0 octet sans `-L`), et sa
  pagination `?id1[currentPage]=N` **ne fait rien** : les 552 PDF tiennent sur une page unique.
- **Restent introuvables au 28/10, après deux agents et une recherche de presse exhaustive** : patinoire
  (place de la Cité et Athyrium d'Onet), grande roue, village du Père Noël, petit train, forêt lumineuse, et
  **l'emplacement du marché de Noël** (la délibération tarifaire DEL2026122 liste Bourg/Cité/Foch/Armes sans
  trancher). Aucun `2026_PROG-noel*.pdf/.jpg` dans `uploads/2026/{10,11,12}` (8 noms testés). Aucun arrêté
  patinoire parmi les 552. `rodez-tourisme.fr/agenda/noel/` affiche **encore 2025-2026, 5e veille**.
  ⚠️ Le piège « 6 déc. - 4 janv., 27 chalets, grande roue, place d'Armes » est identifié : c'est **l'article
  12actu du 4 décembre 2025**.
- **Téléthon de Rodez et d'Onet : rien, 4e veille** (agenda d'Onet dépouillé page par page, rubriques Centre
  Presse de Rodez et d'Onet, recherches 12actu). Trouvés ailleurs : pompiers de Baraqueville 05/12, randonnée
  d'Arques/Le Vibal 05/12 13 h 30.
- **Stages de Noël : absence établie, pas un échec de recherche.** `mjcrodez.mapado.com` n'a **aucune offre
  JPS2** (seulement des reliquats JPS1 de la Toussaint) ; `rodezaveyronfootball.com/stages/` n'annonce que
  « vos stages de juillet » ; l'agenda du Patio saute du 24/12 au 13/01 ; aucun `2026_VACnoel*.jpg` dans
  `uploads/2026/11|12`. **Les stages de Noël de la MJC de Rodez, de la MJC d'Onet (inscriptions le 28/11), du
  Patio, du RAF et du Stade Rodez Athlétisme sont donc à rechercher à la veille de mi-novembre.**
- **Sources nouvellement utiles**
  - **`billetterie.rodezaveyronfootball.com`** reste la source primaire du RAF, et
    **`rochandball.com/billetterie-roc-aveyron-handball-4.html` porte tout le calendrier N1M à domicile en
    clair dans son JavaScript** (`const MATCHES = [...]` : journée, date, heure). C'est ainsi qu'on a trouvé
    **ROC - USAM Nîmes reporté du week-end des 10-11/10 au samedi 31/10 à 19 h**.
  - **`foot-direct.com/equipe/rodez-aveyron-football-ii`** donne enfin le stade de la réserve du RAF :
    **« Stade de Vabre – terrain n° 2 », à Onet-le-Château**. Les **5 réceptions de Rodez AF 2 en National 2**
    (01/11, 22/11, 13/12, 24/01, 14/02), absentes de la base depuis le début, sont saisies.
    `livefoot.fr/direct/national-3-groupe-a-france/match-<slug>` donne le jour et l'heure en toutes lettres.
  - **Les poules `COM` et `FCA` du CSV FFVB sont les championnats JEUNES M21/M18** du MJC Rodez volley, jamais
    exploitées jusqu'ici : 6 matchs à entrée libre au gymnase Frugère. Le paramètre `poule=` est d'ailleurs
    **ignoré** par l'export, qui rend toute la ligue `LILR` — un seul appel suffit.
  - `athle.fr/bases/liste.aspx?frmpostback=true&frmbase=calendrier&frmmode=1&frmespace=0&frmsaisonffa=2027&frmdate1=2026-09-01&frmdate2=2027-08-31&frmdepartement=012`
    rend **toute la saison FFA en un seul appel** (remplace les deux requêtes `frmsaison`).
  - **`mjcrodez.fr` expose son agenda complet** par `POST /wordpress/wp-admin/admin-ajax.php` avec
    `action=loadmore_agenda`, et **une page par spectacle avec âge, durée et tarif** sous
    `mjcrodez.fr/<discipline>/agenda/<slug>/` (`/theatre-des-2-points/agenda/passages/`,
    `/marionnette/agenda/faubourg/`), listées par `mjcrodez.fr/agenda-sitemap.xml`.
  - **`centrepresseaveyron.fr/aveyron/<commune>/page-N` fonctionne** (alors que `?page=N` est ignoré) ;
    `/aveyron/rodez/sorties/` et `/culture-et-loisirs/` existent aussi.
  - **Les identifiants des fiches tourisme-aveyron (`…-FMA-AAAAMMJJhhmmss…`) datent leur création** : filtrer
    sur `>= <date de la veille précédente>` isole en une passe les fiches nouvelles de la semaine. **C'est la
    méthode la plus rentable pour une veille hebdomadaire.** Sa pagination géo va désormais **jusqu'à fin
    avril 2027** (le blocage au 15/01 est levé).
  - **Les images statiques d'`onet-le-chateau.fr` passent en curl** alors que ses pages sont en 403/418 : le
    programme du Patio (`/app/uploads/2026/09/programme-du-Patio-sept-dec-2026_Page_N.jpg`, pages 3 à 7) a
    confirmé jour par jour les 21 fiches d'Onet. **`pdftoppm -png` + outil Read rend un PDF que
    `pdftotext` ne lit qu'au tiers** (PDF de programme des maisons de quartier).
  - `musee-denys-puech.rodezagglo.fr/expositions/exposition-temporaire/` donne les dates des expos
    temporaires, absentes de son agenda (nouvelle expo gratuite « Dropy », 20/11 → 30/05).
- **Sources nouvellement bloquées ou fausses** : **`liguesdefoot.fr` est passé en Cloudflare 403** (le `.md` ne
  suffit plus) et **`api.sofascore.com` renvoie 403** — deux sources clefs du foot perdues la même semaine ;
  `fff.fr` et `api-dofa.fff.fr` 403 ; `mjc-onet*.fr` n'a **plus de DNS** (mort, plus seulement 502) ;
  `conservatoire-aveyron.fr` 502 (2e veille) ; `levezou-aveyron.com` certificat auto-signé en curl et 503 en
  WebFetch ; `12actu.com/recherche` est **rendu 100 % JS, inutilisable en curl** (contredit le REX du 21/10) et
  son agenda paginé s'arrête vers le 16/11 ; `api-dofa.ffhandball.fr` 502 (5e veille) ;
  `mediatheque.ville-rodez.fr` **8e veille sans accès**. **`trainerday.com` donne des dates fausses** : il
  plaçait la Ronde de Noël au 7 ou au 8/12 alors que le site de l'organisateur
  (`toutlemondecourt.wixsite.com/rondedenoelrodez`) écrit « rendez-vous dimanche 6 décembre 2026 ».
- **Anomalies tranchées cette semaine** : *Passages* au Théâtre des 2 Points (08/01) est bien à **20 h 30** (la
  MJC exploitante, sa billetterie et sa fiche agglo contre les deux fiches « Passages » de l'agenda) ;
  *Chambres adolescentes* finit le **22/11** (le 26/11 de Centre Presse est le début de l'expo suivante,
  « Les Invisibles ») ; *NovAdo fait court* est bien le **15/11 à 17 h**, « NovAdo fait son cinéma » étant un
  autre rendez-vous des **6-7 mars 2027** ; *Je suis trop vert* (05/12) est à **20 h 30** et non 17 h (la fiche
  Tourinsoft annonçait « mardi » pour un samedi) ; *On court à la Baleine* se joue du **03 au 05/12** (le 03
  en séances scolaires). **« Croire aux fauves » (24/11) est annulé** (mention « SPECTACLE ANNULÉ » sur
  mjcrodez.fr) : supprimé.
- **Croisement Kefesh (28/10)** : 148 événements à venir, 69 déjà présents, 79 manquants dont 56 dans la
  fenêtre. **2 ajoutés** (bungee d'Halloween enfants à l'ASPTT le 28/10, atelier attrape-soleil en duo
  parent-enfant au Monastère le 30/10 — aucune page officielle, `source` = fiche Kefesh + `a-confirmer`) ;
  ~50 écartés comme adultes (conférences, dégustations Trinquons, soirées DJ, comedy, drag show) ou hors cible
  (goûter allaitement : nourrissons ; projections « Chante-Coucou » du musée Fenaille : **la fiche officielle
  ne donne ni âge ni mention jeune public**). Les 2 seuls vrais manques signalés par Kefesh (ROC - Pays d'Aix
  du 13/02 et RAF - Guingamp du 12/02) ont été trouvés en parallèle par la collecte sportive.
  **Relire les faux positifs de `same()` reste payant** : il a masqué l'atelier attrape-soleil du Monastère
  derrière un atelier d'Onet, et il donne encore RAF - Reims au 04/12 alors que le match est au **07/12**.
- **Zone** : **Salmiech (18,6-18,9 km) est désormais incluse** (5 entrées en dépendent), conformément à la
  règle du vol d'oiseau. Écartés avec leurs distances mesurées : Pruines 20,4-20,7 km (dont un spectacle jeune
  public « Baoum ! » le 14/11), Castanet 20,2 km, Escandolières/Goutrens 22,9 km pour la soirée karaoké de
  l'APE, Ségur 21,8 km. **Arvieu (19,1 km) et Goutrens (19,2 km) restent dans le rayon à vol d'oiseau mais à
  ≈ 30 km par la route** : question toujours à arbitrer avec le propriétaire du projet. Le Laissac Biathlon
  Trail se court en réalité **à Séverac-l'Église (≈ 22,8 km)** ; l'entrée est conservée avec les coordonnées du
  bourg de Laissac (19,8 km), comme dans la base.
- **À rechercher explicitement à la prochaine veille** : **patinoire, grande roue, village du Père Noël, petit
  train, forêt lumineuse et emplacement du marché de Noël** (surveiller les **décisions du Maire
  `DEC2026-xxx`** et `ville-rodez.fr/sports-loisirs/culture-loisirs/animations/`, et les **horaires** des
  5 déambulations des Enjoliveurs) ; **Téléthon de Rodez et d'Onet** ; **stages de Noël** (MJC de Rodez sur
  Mapado, MJC d'Onet le 28/11, Patio, RAF, Stade Rodez Athlétisme) ; **« Mes vacances au musée » de Noël** et
  les animations du 23/12 au 04/01 (les trois agendas de musée s'arrêtent entre le 27/11 et le 16/12) ;
  **ciné-goûters du CGR** (4e veille sans rien) ; **Nuits de la lecture du 20 au 24 janvier 2027** (aucun
  programme local) ; **heures des 4 matchs N3F du ROC** (6e échec) et **calendrier de Rodez Basket** en
  Pré-Nationale masculine (4e échec — les deux demandent probablement un appel au club) ; les **4 réceptions
  de la Pré-Nationale du ROC** (07-08/11, 28-29/11, 12-13/12, 30-31/01), sans salle ni horaire publiés ;
  **programmes de janvier** des MJC, centres sociaux, médiathèques et musées (la série « Activités
  parents-enfants » du centre social de Rodez paraît **mois par mois vers le 21** : celle de décembre est
  attendue vers le 21/11) ; **carnavals 2027** (seul celui de Luc-la-Primaube est publié, le 13/03, hors
  fenêtre) ; **Terra Memoria**, à vérifier par téléphone au 05 65 44 69 27 (un avis en ligne dit « closed
  indefinitely », aucune fiche d'agenda ni article depuis septembre 2025).
- **Déjà repérés pour la fenêtre suivante (après le 17/02)** : rugby Rodez - Canton d'Alban et foot D3F
  Rodez - Troyes le 21/02, « Juste Iréna » au Théâtre des 2 Points le 23/02, « Numéro Deux » à La Baleine le
  24/02, handball N3F Muret et N1M Montpellier le 27/02, volley F1O/M1O le 27/02, quine de l'APE
  d'Escandolières à Goutrens le 28/02, **visite dansée de l'expo Nevelson le 18/02/2027** (3 représentations,
  un jour après la fenêtre de cette semaine).

### Veille du 04/11/2026

- **La leçon de la semaine : une erreur dans le briefing de l'orchestrateur se propage dans les conclusions
  des agents.** J'avais écrit que les vacances d'hiver de la zone C allaient du 20/02 au 08/03/2027 ; elles
  vont du **samedi 6 au lundi 22 février 2027** (vérifié : franceinfo, académie de Toulouse, arrêté JO du
  22/10/2025). Conséquences : la quinzaine entière tombait dans la fenêtre sans que personne ne la cherche,
  et un agent a signalé comme « incohérent » le stage « comédie musicale Encanto » de la MJC de Luc
  (08-12/02) au motif qu'il tombait « en période scolaire ». Un seul agent a relevé l'erreur, en citant ses
  sources. **À faire désormais au début de chaque veille : vérifier le calendrier scolaire de la zone C et
  l'inscrire dans le briefing.** Les cinq agents encore en cours ont été relancés avec la correction, ce qui
  a produit 3 entrées de février de plus et surtout des absences *établies* au lieu d'un angle mort.
- **`merge.py` a silencieusement annulé toute la passe de re-vérification.** 82 fiches rouvertes ce jour (dont
  77 des 85 de l'agent de re-vérification) ont gardé un `source_checked` périmé, parce que `fuse()` ne
  remplit que le vide et que la version de la base était « la plus complète ». Sans correction, la veille
  suivante aurait redemandé les 87 mêmes vérifications. **C'est désormais l'étape 7 de la procédure.**
- **Les deux motifs de corruption du 28/10 se sont reproduits à l'identique**, plus un troisième :
  1. `atelier-archi-maquettes-et-kapla-a-sainte-catherine_2026-10-14` a repris le titre et l'heure de
     l'expo « Pierres en mouvement » (même galerie, mêmes dates), dont l'`id` a disparu — **exactement le
     cas décrit le 28/10**.
  2. `marche-de-noel-de-bertholene_2026-12-13` a repris le titre, le lieu **et la commune** du marché de
     Noël de Pont-de-Salars (préfixe `salle-des-fe` sur 12 caractères), dont l'`id` a disparu.
  3. **12 fiches de la base qu'aucun agent ne ré-émettait ont été purement avalées** (5 matchs de volley au
     gymnase Frugère, l'escape game du musée Soulages, Extrem'Ados théâtre, l'accueil Mix'Art du vendredi,
     l'art floral du 05/12, la 2e séance de « Tourne fête », l'expo Pierres en mouvement, le marché de Noël
     de Pont-de-Salars). Le bloc `== IDS DISPARUS ==` de `qa.py --before` les a toutes trouvées : **c'est le
     contrôle le plus rentable, à lire ligne par ligne, chaque ligne devant être une suppression voulue.**
  Toutes rétablies depuis `avant.json`, avec leur `source_checked` d'origine.
- **`merge.py` ne peut pas garder deux séances d'un même spectacle le même jour au même lieu**, même quand
  les titres portent l'heure : `same_event()` renvoie vrai dès que le ratio des titres atteint 0,6, et
  « … (séance de 15 h) » et « … (séance de 19 h) » sont à 0,98. Quatre séances ont dû être réinsérées à la
  main après fusion (Vive la Magie 19 h, « Fabrique ta ville » 15 h, conte « Le Voyage de Cora » 11 h, et la
  lecture dans la cabane de Lucie Félix, qui avait en plus légué son horaire de 14 h 30 à l'exposition
  d'un mois qu'elle côtoyait). **Ne jamais compter sur la fusion pour les séances multiples : les ajouter
  après, directement dans `data/events.json`.**
- **Aubéria l'Atelier : la meilleure source de la semaine, et un champ de mines pour la fusion.**
  `auberia.fr/ateliers`, `/ateliers/noel` et surtout `auberia.fr/product/<id>/<slug>` donnent date, horaire,
  **âge minimum explicite** et tarif pour 27 ateliers datés de novembre, **relayés par aucun agenda Diffusio
  ni par tourisme-aveyron**. Mais l'atelier enchaîne deux à trois séances différentes par créneau au même
  endroit : la fusion en a avalé 4 et a laissé 3 `id` porteurs du titre d'un voisin. **Méthode retenue :
  après fusion, supprimer tout le bloc `venue == "Aubéria l'Atelier"` et le réinsérer tel quel depuis le
  fichier de l'agent** (aucun de ces `id` n'existait avant, donc aucun favori en jeu). Plus sûr et plus
  rapide que de rapiécer les titres un par un.
- **Noël à Rodez : l'emplacement est tranché — place Foch.** L'arrêté
  `ville-rodez.fr/uploads/2026/10/AG-2026-0847-ODP-C-S_Reglement-marche-de-noel_du-11-12-au-31-12.pdf`,
  illisible avec `pdftotext` (il ne rend que l'accusé préfectoral) mais **lisible page par page avec
  `pdftoppm -png -r 110` puis l'outil Read**, donne : marché **place Foch du 11/12 08 h au 31/12 19 h**,
  20 chalets, **fermé le 25/12**, lun-jeu 10 h-19 h, ven+sam 10 h-21 h, dim 10 h-20 h, entrée gratuite
  (« aucune voiture place Foch ou place Tristan Richard »). Deux agents l'ont lu indépendamment. Le tag
  `a-confirmer` est levé. **Restent introuvables pour la 6e veille** : patinoire (place de la Cité et
  Athyrium d'Onet), grande roue, village du Père Noël, petit train, forêt lumineuse, et les **horaires des
  5 déambulations des Enjoliveurs** (la DEC2026-303 dit « à déterminer sur la feuille de route » et aucune
  décision postérieure n'est parue). 561 actes réglementaires dépouillés, à jour au 03/11 (dernier
  AG-2026-0854, dernière décision DEC2026-304) ; 36 noms de `uploads/2026/{10,11,12}/2026_PROG-noel*`,
  `2026_VACnoel*` testés, tous en 404. Le visuel de la page « animations » est encore
  `uploads/2024/11/2025_NOEL.jpg`, avec un texte générique citant « forêt lumineuse » **sans aucune date**.
  ⚠️ Piège reconfirmé : « 6 déc.-4 janv., 27 chalets, grande roue » = **articles 12actu des 25/11 et
  04-05/12/2025**. `rodez-tourisme.fr/agenda/noel/` affiche l'édition 2025 pour la 6e veille.
- **Téléthon de Rodez et d'Onet : rien, 5e veille** (552 puis 561 actes, page d'accueil, `?s=telethon`,
  17 rubriques de commune de Centre Presse sur 3 pages de profondeur, 3 287 URLs d'articles). Mais la semaine
  a livré **4 Téléthons inédits** : Sébazac-Concourès 14-15/11 (avec initiation au pickleball dès 10 ans),
  la **boum du conseil municipal des enfants de Druelle le 20/11**, la kermesse sportive familiale et le
  quine de Pont-de-Salars les 5-6/12, et Goutrens le 28/11.
- **Sources nouvellement utiles**
  - **`alentoor.fr` : la trouvaille de la semaine.** **403 en WebFetch, 200 en `curl -sSL`.** Agenda par ville
    et par rubrique : `alentoor.fr/<commune>/agenda/<rubrique>?page=N` (`activites-enfants`,
    `activites-loisirs`, `spectacles`, `expositions`, `brocantes-vide-greniers`, `sports`), plus `/aujourdhui`
    et `/weekend`. **Chaque fiche de la liste porte son propre JSON-LD `Event` complet** (pas un `ItemList`) :
    `startDate` avec heure et fuseau, `offers.price`, `isAccessibleForFree`, adresse, et une `description`
    qui contient le programme détaillé. Il couvre les communes voisines et il est le **seul des huit
    agrégateurs testés à connaître le Festival Vive la Magie**.
  - **`baraqueville.fr` répond de nouveau (200)** — le REX du 23/09 la donnait injoignable :
    `/activites/evenements/` + fiches `/agenda/<slug>/`, affiches en `wp-content/uploads/AAAA/MM/`.
    **C'est par là qu'arrivent les cirques** : le Cirque Olympia des 14-15/11 vient de son affiche JPG.
  - **`vide-greniers.org/evenements/<Commune>-12` puis `/evenement/<id>`** : horaires, salle exacte,
    organisateur et gratuité des bourses aux jouets et braderies dans un rayon de 50 km.
  - **`theatredes2points.mapado.com`** (trouvé dans `minisite.moduleList` de `mjcrodez.mapado.com`) :
    27 ticketings de la saison du Théâtre des 2 Points, fiches `/event/<id>-<slug>` avec `entities.eventDates`
    et `ticketPrices` en centimes. ⚠️ **les titres préfixés d'un `*` sont les séances SCOLAIRES**
    (`*Juste Iréna` = 23/02 14 h 30) : à écarter systématiquement.
  - **MJC `loadmore_agenda` remarche** : il faut POSTER
    `action=loadmore_agenda&page=N&query=<la chaîne JSON du bloc `loadmore_agenda_params` de /agenda/>`.
    Sans `query` la réponse est vide — c'était le blocage constaté en début de session. 7 pages donnent tout
    l'agenda jusqu'en mai 2027. En revanche `mjcrodez.fr` renvoie sa **page d'accueil pour toute URL en
    `curl`** : passer par WebFetch.
  - **`tourisme-aveyron.com`** : le JSON-LD de la liste porte **`dateCreated`/`dateModified`** — plus besoin
    de décoder le suffixe `FMA` : filtrer `dateCreated >= <date de la veille précédente>` isole les fiches de
    la semaine (22 cette fois). Et **le filtre de dates `ReactWay[d]=~AAAA-MM-JJ~AAAA-MM-JJ` est désormais
    appliqué côté serveur** quand on le combine au filtre géo (67 fiches pour janvier-février au lieu de
    4 051) : le REX des 07 et 14/10 est périmé. C'est la méthode pour sonder un mois précis.
  - **`12actu.com/agenda?page=N` va maintenant jusqu'à la page 51** (1 092 événements, `startDate` max
    05/12/2027) : le blocage « s'arrête au 16/11 » du 28/10 est levé. `?categorie=` reste ignoré sur
    `/agenda` mais **marche sur `/rodez/agenda?categorie=famille&page=N`**. `12actu.com/recherche` est
    inutilisable en curl (100 % JS) mais **exploitable en WebFetch**. ⚠️ son **slug d'URL est recyclé**
    (« La cabane de Lucie Félix » vit sous `/agenda/exposition-loucidou-le-loup-et-les-5-sens-…`) et son
    champ `description` reprend parfois le titre de la fiche voisine.
  - **`ville-rodez.fr/agenda/?id1%5BcurrentPage%5D=N` marche en curl et reste le relais de la médiathèque**
    (9e veille sans `mediatheque.ville-rodez.fr`) : les deux séances « Lectures en famille » du 07 et du
    14/11 tenaient dans une seule fiche. La liste embarque un JSON `{"oiId":…,"url":"/fiche/agenda/…"}`
    plus fiable que les `href` du HTML, et chaque fiche porte `data-lat`/`data-lng`.
  - **`ville-rodez.fr` (accueil nu, curl)** portait `uploads/2026/10/Programme-Inauguration-Paul-Lignon.pdf`,
    absent de l'agenda, qui a livré trois animations gratuites du 04/11 (entraînement public du RAF avec
    dédicaces, portes ouvertes du stade, expo photos au jardin public jusqu'à fin novembre).
  - `starting11.com/fixtures/rodez-vs-<adversaire>` : date, journée, stade et coup d'envoi **en GMT**
    (+1 h en hiver) — remplace `api.sofascore.com` et `liguesdefoot.fr`, tous deux passés en 403.
  - `centrepresseaveyron.fr/recherche?q=…` en `curl -sSL` a donné la **première information sur Rodez Basket
    depuis 5 veilles** : le club joue **à l'Amphithéâtre**, J6 contre Jegun le samedi 07/11 à 20 h.
  - `judo-jra.ffjudo.com/evenement` confirme la Coupe Zone Nord Minimes au Dojo de Rodez le 10/01/2027.
- **Sources nouvellement bloquées ou faussées**
  - **`athle.fr/bases/liste.aspx` et `bases.athle.fr` : 502 du proxy sur 7 tentatives curl, 503 en WebFetch**
    — nouveau blocage, le calendrier FFA de l'Aveyron n'a pas pu être dépouillé cette semaine (régression par
    rapport au 28/10, où un seul appel rendait toute la saison).
  - **Les images statiques d'`onet-le-chateau.fr` sont 403 avec un User-Agent de navigateur et 200 sans
    aucun UA** — l'inverse exact de l'astuce notée le 28/10. Le programme du Patio n'a pu être relu que
    comme ça. Les pages restent en 418 en curl et passent en WebFetch.
  - **`foot-direct.com` décale systématiquement les matchs de National 2 d'un jour** : ne s'en servir que
    pour l'adversaire, jamais pour le jour. `onet-le-chateau.fr/evenements/page/N/` fait foi (OCF au
    samedi 18 h).
  - **Ne pas conclure à la disparition d'un récurrent d'Onet sur sa fiche individuelle**, qui n'affiche
    qu'une occurrence : lire la liste paginée. (« Un mercredi autrement » a lieu le 18/11 **et** le 16/12
    alors que sa fiche n'annonce que le 28/10.)
  - `moyrazes.fr` : la liste répond mais ses fiches sont en **erreur critique WordPress**.
  - `conservatoire-aveyron.fr` 502 (3e veille) ; `maisondulivre.com` et `terramemoria.fr` 403 ;
    `musees.aveyron.fr` et `aveyron.fr` répondent 200 avec un corps vide de 222 octets ;
    `mjc-onet*.fr` sans DNS ; `api-dofa.ffhandball.fr` 502 (6e veille) ; tous les domaines du basket
    aveyronnais sans DNS. `jds.fr/rodez/agenda/` répond mais ses listings Rodez sont vides : utile comme
    **test d'absence en une requête**.
- **Arbitrages tranchés cette semaine**
  - **Rodez Rugby - SO Millau du 08/11 : 15 h 30** (fiche de la Ville créée le 30/10 « dimanche 8 novembre à
    15 h 30 » + rugbyamateur, deux sources). Le **14 h 45** du programme municipal est l'heure des
    **animations d'inauguration** du stade rénové (défilé des sections jeunes et féminines, jeu-concours), ce
    qui explique précisément pourquoi ce match seul sort du 15 h 15 habituel. Un troisième agent citait une
    fiche Tourinsoft **plus ancienne** (`FMA-20260825153036044`), qui ne donne aucune heure : son objection
    tombe. **Leçon : comparer les horodatages `FMA` des fiches avant de les opposer.**
  - **Opéras du CGR** : le critère n'est pas le genre mais **l'heure de fin**. « Carmen » reste en base
    (séances de 15 h 45 et de 10 h 30, des matinées) ; « Le Crépuscule des Dieux » (03/02, 17 h 45, Wagner
    ≈ 5 h) et « Cosi fan tutte » (23/02, 19 h 45) sont écartés car ils finissent vers 23 h. Il n'y a donc
    pas d'incohérence à avoir des opéras en base et à en refuser d'autres.
  - **« NovAdo fait court » et « NovAdo invite le Conservatoire »** : les **deux pages officielles de la MJC**
    annoncent « Dimanche 15 novembre 2026 à 17:00 » au Théâtre des 2 Points, participation libre. Deux
    spectacles ne peuvent pas occuper la même salle à la même heure : les deux fiches ont été **fusionnées en
    une** (id `novado-fait-court_…` conservé), avec le doute consigné dans la description et le tag
    `a-confirmer`. À confirmer au 05 65 67 01 13.
  - **Bourse puériculture de l'APE à Souyri : le 15/11, pas le 21/11** (trois agents concordants ; le 21/11
    est la **gratounade de Pont-les-Bains**, un autre événement). L'`id` historique
    `…_2026-11-21_salles-la-source` est **conservé** malgré la date corrigée, pour ne pas perdre les favoris.
  - **VR « Outrenoir » au musée Soulages : interdite aux moins de 12 ans** (`rodez.tickeasy.com` :
    « interdit aux personnes souffrant d'épilepsie, au moins de 12 ans ») → `age_min` passé de 8 à 12.
  - **« Chambres adolescentes » finit bien le 22/11** (« Les Invisibles » démarre le 26/11) : tag levé.
  - **« Tourne fête » du 23/01** : spectacle de 35 min avec une 2e séance à 10 h 45, donc la séance de
    9 h 30 ne peut pas finir à 11 h 15 → `end_time` corrigé à 10 h 05.
- **Kefesh (croisement du 04/11)** : 123 fiches normalisées, 102 dans la fenêtre, 59 « manquants » **et** les
  43 que `same()` donnait pour présents ont été recomparés à la main. **6 ajoutés** (les 2 « Lectures en
  famille » de la médiathèque, l'entraînement public du RAF et les portes ouvertes de Paul-Lignon, la soirée
  roller de Sébazac, le rugby Canton d'Alban du 21/02), **1 correction**, **51 écartés** (≈ 40 adultes :
  conférences de musée, ateliers Trinquons, cafés des langues, concerts de bar, comedy, drag show, one man
  show ; hors cible : goûter allaitement, Mois du doc à thème adulte ; hors zone : « Le Club à Millau »).
  **Kefesh a encore eu raison seul** sur l'entraînement du RAF et les portes ouvertes. Deux pièges nouveaux :
  `same()` a masqué la soirée roller de **Sébazac** derrière une soirée Halloween de **Mayran** du même jour
  (il ne contrôle pas la commune), et **Kefesh décale ses slugs d'un cran sur les matchs du RAF**
  (`copie-de-raf-annecy…` porte le titre « RAF - FC Nantes ») : **ne jamais lire un slug Kefesh comme une
  confirmation**. Rappel toujours valable : ignorer par principe les dates de match données par Kefesh, mais
  recouper aussi notre propre base à la billetterie du club.
- **Vacances d'hiver (6-22/02/2027) : absence établie, pas un échec de collecte.** Trois agents ont cherché
  séparément : aucun programme de vacances publié (musées — l'agenda de Soulages va pourtant jusqu'au
  07/03 —, MJC et Mapado, Patio, CGR, médiathèques, Aquavallon, clubs sportifs). `rodezagglo.fr` n'a **aucune**
  fiche de février ; `12actu` n'a que **33 événements en février pour tout l'Aveyron** contre 595 en novembre.
  C'est cohérent avec les délais de publication constatés (musées et MJC ≈ 3 semaines, CGR ≈ 2 semaines) :
  **à rechercher à la veille de mi-janvier**, pas avant.
- **Janvier-février restent structurellement creux** (52 et 20 entrées) : même constat chez les agrégateurs.
  Les programmes de janvier des MJC, centres sociaux, médiathèques et musées ne sont pas parus. La série
  « Activités parents-enfants » du centre social de Rodez paraît mois par mois **vers le 21** : celle de
  décembre est attendue vers le 21/11.
- **Choix assumé sur le rugby** : les matchs de **Fédérale B** des 10/01, 17/01, 31/01 et 21/02 sont décrits
  **dans la description du match masculin du même jour** plutôt qu'en fiches propres, parce que `merge.py`
  fusionne deux rencontres du même jour au même stade. Les trois dates où la Fédérale B joue sans match de
  Fédérale 2 (08/11, 22/11, 13/12) ont bien leur fiche. Les matchs de **Fédérale 2 Féminine** portent tous
  `a-confirmer` : `rugbyamateur.fr` **réutilise les identifiants des matchs masculins** pour ses lignes
  féminines et aucune deuxième source ne les confirme.
- **À rechercher explicitement à la prochaine veille** : **patinoire, grande roue, village du Père Noël,
  petit train, forêt lumineuse** et les **horaires des 5 déambulations des Enjoliveurs** (surveiller les
  décisions `DEC2026-xxx`, les arrêtés `AG-2026-xxxx` et
  `ville-rodez.fr/sports-loisirs/culture-loisirs/animations/`) ; **Téléthon de Rodez et d'Onet** (6e veille) ;
  **stages de Noël** de la MJC de Rodez (offres « JPS2 » sur Mapado), de la MJC d'Onet (**inscriptions le
  28/11**), du Patio, du RAF et du Stade Rodez Athlétisme — l'absence est établie au 04/11, ils étaient
  attendus mi-novembre ; **« Mes vacances au musée » de Noël** et les animations du 23/12 au 04/01
  (`rodez.tickeasy.com` est l'outil pour prouver leur absence) ; **programme vacances de Noël 11-17 ans de la
  Ville** (chercher un `2026_VACnoel*.jpg` dans `uploads/2026/11|12`) ; **programme de décembre des
  « Activités parents-enfants »** du centre social (vers le 21/11) et des maisons de quartier ;
  **ciné-goûters du CGR** (5e veille) ; **Nuits de la lecture du 20 au 24 janvier 2027, thème « l'enfance »**
  (aucun programme local, à chercher début janvier) ; **heures des 4 matchs N3F du ROC** (7e échec) et des
  4 réceptions de Pré-Nationale, **calendrier de Rodez Basket** (une seule date obtenue, par la presse) ;
  **calendrier FFA de l'Aveyron**, non dépouillé cette semaine (`athle.fr/bases` en 502) ; **Terra Memoria**,
  à trancher par téléphone au 05 65 44 69 27 ; **téléphone de la médiathèque de Rodez**, sur lequel trois
  agents ont donné trois numéros différents.
- **Anomalies restées ouvertes** : heure de début de la soirée roller de Sébazac du 07/11 (la fiche n'écrit
  que « jusqu'à 18 h 30 ») ; heure et salle du quine Jean Auzel à Marcillac du 15/11 ; horaire de
  l'après-midi jeux de société de Laissac du 09/12 (fiche Tourinsoft qui se contredit, 14 h-16 h retenu
  d'après son corps de texte, à confirmer au 05 65 69 60 56) ; les **3 horaires de la visite dansée Nevelson
  du 18/02** et le tarif réel du **Festival Vive la Magie** ; « Quine gourmand » d'Agen-d'Aveyron du 28/11
  (« 14 h » dans le texte, « 20 h 30 » dans le champ horaire) ; le « Super quine du Rodez Rugby » du 13/11,
  classé à Onet-le-Château par l'agglo mais dont l'adresse (1 bd du 122e RI) est la salle des fêtes de
  **Rodez** — retenu à Rodez par deux agents ; **« Croire aux fauves » (24/11), supprimé le 28/10 pour
  annulation, est de nouveau listé** sur mjcrodez.fr, ville-rodez.fr, 12actu, unidivers, alentoor et
  tourisme-aveyron sans mention d'annulation : **ne pas le réintroduire sans appeler la MJC**
  (05 65 67 01 13). « La mère Noël est une rockeuse » (12/12, en réalité à Millau) revient de même chez les
  quatre agrégateurs : les deux suppressions antérieures sont justifiées, un garde-fou les retire désormais
  automatiquement après fusion.
- **Zone** : nouvelle commune en base, **La Loubière (7,6 km)**. Mesurées et dans le rayon mais sans rien à
  retenir : Calmont/Ceignac 9,6 km, Trémouilles 12,2 km, Manhac 13,5 km, Gramond 19,4 km. **Arvieu (19,1 km)
  et Goutrens (19,2 km) restent dans le rayon à vol d'oiseau mais à ≈ 30 km par la route** : question
  toujours à arbitrer avec le propriétaire du projet (9 activités en dépendent, dont la soirée Téléthon de
  Goutrens du 28/11).
- **Déjà repérés pour la fenêtre suivante (après le 24/02)** : « Les dimanches du Conservatoire » au musée
  Soulages le 28/02, handball N1M ROC - Montpellier et N3F Muret le 27/02, volley F1O/M1O le 27/02, quine de
  l'APE d'Escandolières le 28/02, sortie du club Jeux de société de la MJC au **Festival International des
  Jeux de Cannes du 25 au 28/02/2027** (ado 13-18 ans 100 €, enfant de moins de 13 ans gratuit — hors zone),
  « NovAdo fait son cinéma » les **6-7 mars 2027**, et le **carnaval de Luc-la-Primaube le 13/03/2027**
  (défilé en musique live, spectacle, boum, goûter — le seul carnaval publié de la saison).

### Veille du 11/11/2026

- **La leçon de la semaine : les trois motifs de corruption de `merge.py` se reproduisent chaque semaine à
  l'identique, et le seul contrôle qui les attrape tous est `qa.py --before` lu ligne par ligne.**
  Cette semaine : **19 `id` perdus et 3 `id` survivants porteurs du contenu d'un voisin** —
  `atelier-archi-…-sainte-catherine` reprenait le titre de l'expo « Pierres en mouvement » (**3e semaine
  consécutive, même galerie, mêmes dates**), `boules-de-noel-en-tissu-seance-de-9-h-30` portait
  « Couronne de Noël en tissu » (Aubéria), et `marche-de-noel-de-bertholene` portait le titre, le lieu
  **et la commune** de celui de Pont-de-Salars (**3e semaine, toujours le préfixe `salle-des-fe`**).
  Les 5 matchs de volley masculins avalés par leur homologue féminin du même jour au gymnase Frugère,
  les 6 ateliers Aubéria, Extrem'Ados théâtre avalé par Extrem'Ados danse, la séance de 19 h de Vive la
  Magie et celle de 10 h 45 de « Tourne fête » complètent la liste. **Méthode retenue, à refaire telle
  quelle : restaurer chaque `id` perdu depuis `avant.json` *ou*, mieux, depuis le fichier de l'agent qui
  l'a ré-émis** (un dictionnaire `id -> événement` construit sur les 8 fichiers d'agents, avec repli sur
  `avant.json`), puis **réécrire le contenu des `id` corrompus depuis la même source**.
- **`merge.py` a de nouveau annulé toute la passe de re-vérification : 132 `source_checked` ont dû être
  forcés** (contre 82 le 04/11). L'étape 7 n'est pas une précaution, c'est un passage obligé.
- **Nouveau motif de doublon, à ajouter aux contrôles : une fiche longue ré-émise avec sa date de début
  tronquée au `from` de la semaine devient un second événement.** `same_event()` ne compare que
  `date`, donc une expo du 15/10 au 31/12 ré-émise « du 12/11 au 31/12 » n'est jamais rapprochée de
  l'originale. 11 doublons de ce type cette semaine (Atelier Archi, Les 30 ans de La Menuiserie,
  expo Dess(e)ins, la cabane de Lucie Félix, **trois** fiches du même manège Dubief de la place du Bourg,
  Colinet ×2, l'atelier poterie du Patio ×2). **Contrôle à faire à chaque fusion : pour chaque paire de
  même commune dont les plages de dates se chevauchent et dont les titres sont à ≥ 0,72 de similarité,
  trancher à la main et garder l'`id` le plus ancien.** Corollaire pour le briefing des agents :
  **leur demander de ré-émettre une fiche longue avec sa date de début D'ORIGINE**, pas tronquée.
- **Les corrections d'un agent peuvent dégrader un champ déjà juste.** Trois `venue` précis ont été
  remplacés par des « (salle à confirmer) » venus d'une fiche plus pauvre
  (salle d'animations de Gages, salle des fêtes de Marcillac, espace parents-enfants de la rue
  Louis-Dausse). **Dans la passe de réconciliation, refuser tout remplacement d'une valeur précise par
  une valeur vague** — « X (à confirmer) », « Non communiqué », « Sur place » — même venu d'une source
  fraîche. Même piège sur les `description` : un agent a réécrit sans accents une description correcte.
- **Arbitrage inversé : « Je suis trop vert » (05/12) est à 17 h, pas à 20 h 30.** La décision du 28/10
  était fausse. Trois sources concordantes : `entities.eventDates` de
  `theatredes2points.mapado.com/event/731210-…` (= 2026-12-05T17:00), la page officielle
  `mjcrodez.fr/agenda/je-suis-trop-vert/` (« Samedi 5 décembre 2026 à 17:00 », 60 min, dès 7 ans) et la
  page `/theatre-des-2-points/agenda/je-suis-trop-vert/`. **Kefesh avait raison, et notre propre
  `description` disait déjà « de 17 h à 18 h » : relire ses propres descriptions avant de défendre un
  horaire.**
- **Noël 2026 à Rodez : l'absence est désormais EXPLIQUÉE, pas seulement constatée (7e veille).**
  La décision `DEC2026-271` attribue le lot « **Village féérique de Noël** » à **Eveniums Concept
  (Rodez), 99 995,50 € HT**, et l'appel à manifestation d'intérêt montre que 2026 passe par un
  **concessionnaire** : patinoire, grande roue, village du Père Noël, petit train et forêt lumineuse
  **ne feront donc plus l'objet d'arrêtés municipaux**. Inutile de continuer à les chercher dans les
  actes réglementaires : **surveiller Eveniums Concept, l'office de tourisme et la presse**. Seuls faits
  acquis : marché place Foch du 11/12 au 31/12 (`AG-2026-0847`) et les 5 déambulations des Enjoliveurs
  (`DEC2026-303`), dont les horaires restent « à déterminer sur la feuille de route » — aucune décision
  postérieure n'est parue (derniers actes au 10/11 : `AG-2026-0856`, `DEC2026-316`, tous des concessions
  de cimetière).
- **Sources nouvellement utiles**
  - **`ville-rodez.fr/wp-json/wp/v2/media?per_page=100&page=N&orderby=date&order=desc` : la trouvaille de
    la semaine.** L'API REST WordPress de la Ville **liste tous les fichiers déposés avec leur date** ;
    3 pages = 300 fichiers = tout depuis le 15/10. C'est **l'outil de preuve d'absence le plus net** pour
    les programmes municipaux, et c'est ainsi qu'a été trouvé
    `uploads/2026/10/2026_MERC12-17ans_NovDec.pdf` (programme « Les mercredis 12-17 ans », 5 dates).
    ⚠️ la base d'URL des fichiers est `/uploads/…`, **pas** `/wp-content/uploads/…` (qui répond 200 avec
    une page HTML : piège silencieux). ⚠️ **`&search=` est tokenisé par mot** et ne trouve pas
    `2026_VACtoussaintS2-Web.jpg` sur `search=toussaint` : **ne jamais prouver une absence avec `search`,
    seulement avec la liste chronologique.** Même API utile sur
    `baraqueville.fr/wp-json/wp/v2/media?per_page=40&orderby=date&order=desc` (ses fiches d'agenda sont
    vides, tout est dans l'affiche JPG) — c'est par là qu'arrive la tombola de Noël du 13/12.
  - **`ville-rodez.fr/quotidien/enfance-jeunesse/jeunesse/activites-extra-scolaires/`** (curl) porte les
    **PDF de programme ados** : à ouvrir à chaque veille, le prochain couvrira janvier-février.
  - **`vide-greniers.org/evenement/<id>` : son JSON-LD porte `eventStatus`** — c'est la **seule façon de
    détecter une annulation** (`EventCancelled` sur la bourse aux jouets de Muret-le-Château du 14/11,
    déjà en base, et sur le vide-grenier de Montrozier du 05/12). ⚠️ en revanche
    `vide-greniers.org/evenements/<Commune>-12` **ignore la commune** et sert un rayon fixe : une seule
    requête suffit, la liste va jusqu'en mai 2027.
  - **`rodez.tickeasy.com`** : la liste est en JS mais `curl -sSL https://rodez.tickeasy.com/` rend
    **les 6 tuiles produits en clair**, et `…/fr-FR/produits?fbq_zilzrtTY0J=<id>` rend chaque fiche avec
    ses tarifs. **Preuve d'absence la plus rapide pour les ateliers des musées** (aucun produit
    « Mes vacances au musée », aucun atelier daté).
  - **Fiches Tourinsoft « saison complète »** : une seule fiche porte tout un calendrier annuel dans son
    `description` JSON-LD — `…galerie-les-capucines-les-expositions-20262027…` a livré les 4 expos de la
    galerie avec leurs dates, `…stages-artistiques-pour-les-vacances-scolaires…` les 2 stages de Sonia
    Privat, et `…les-dimanches-du-conservatoire…` les 9 dates de la série. **Les chercher est très
    rentable.** ⚠️ cette dernière fiche est intitulée « Druelle-Balsac » alors que son corps dit
    **Rodez, 8 rue Sainte-Catherine** : le corps tranche.
  - **`athle.fr/bases/liste.aspx` remarche** (il était en 502 le 04/11) : l'URL avec
    `frmpostback=true&frmbase=calendrier&frmmode=1&frmespace=0&frmsaisonffa=2027&frmdate1=…&frmdate2=…&frmdepartement=012`
    rend les **25 compétitions FFA de l'Aveyron** de la saison en un appel `curl -sSL` (HTML **cp1252**).
    Et **`staderodez.athle.fr/asp.net/espaces.html/html.aspx?id=51371`** (curl, cp1252) donne la page
    complète de la Ronde de Noël : horaires, catégories, tarifs.
  - **`rochandball.com/wp-content/uploads/2026/09/3.jpg`** ouvert avec l'outil Read a livré les
    **5 réceptions de Pré-Nationale du ROC**, dont une inédite le 27-28/02.
  - **`my.weezevent.com/colinet-2026`** (curl) : dates officielles **et** mention « guichet fermé ».
    `espacegeorgesrouquier.fr` (accueil, `/cine-club` est en 404) : film et horaires du ciné-club de
    Goutrens. `ch-rodez.fr/evenement/…` pour les ateliers santé du CESU.
  - **Les fiches `12actu.com/agenda/<slug>` en curl** portent, hors JSON-LD, un bloc
    « Le programme / Bon à savoir / Tarifs / Prochaines dates » plus riche que le JSON-LD : c'est là que
    se trouvent les tarifs par tranche d'âge et les dates suivantes d'une série.
  - **Téléphone de la médiathèque-ludothèque de Rodez : 05 65 77 89 10**, 7 rue Camille-Douls
    (`ville-rodez.fr/sports-loisirs/culture-loisirs/mediatheque-ludotheque/`). Les deux autres numéros
    qui circulaient sont faux. 10e veille sans `mediatheque.ville-rodez.fr`.
- **Sources nouvellement bloquées, faussées ou à corriger dans le briefing**
  - **`alentoor.fr` a changé sa pagination et ses slugs de rubrique.** `?page=N` est **ignoré** (toutes
    les pages renvoient la page 1) : il faut **`?p=N`**. Les rubriques au pluriel `spectacles`,
    `expositions`, `brocantes-vide-greniers`, `sports` renvoient **404** ; les nouvelles sont au
    **singulier** (`spectacle`, `exposition`, `brocante-vide-grenier`, `sport`, plus `concert`,
    `festival`, `festivites`, `foire-salon`, `marche`, `theatre`, `visite`). Le plus simple :
    `alentoor.fr/<commune>/agenda?p=N`. Et **son JSON-LD de liste n'a plus ni `geo`, ni `offers.price`,
    ni `isAccessibleForFree`** : il faut ouvrir la fiche `…/agenda/<id>-<slug>`. Slugs de commune :
    `laissac` et `druelle` (pas `laissac-severac-l-eglise` ni `druelle-balsac`, qui sont en 404).
  - **`centrepresseaveyron.fr/aveyron/<commune>/page-N` ne filtre plus par commune** pour
    onet-le-chateau, luc-la-primaube, sebazac-concoures, olemps et bozouls (les 5 servent le même digest
    départemental) ; seul `/aveyron/rodez/page-N` filtre encore. Et sa **recherche s'est dégradée** :
    elle ne ramène quasi que des archives 2019-2025, y compris sur « telethon rodez 2026 ».
  - **`rodezaveyronfootball.com/classement-calendrier-2026-2027-ligue-2-bkt/` : 403 en curl et calendrier
    vide en WebFetch** — or c'est le `source_hint` que Kefesh donne pour **tous** les matchs du RAF, il ne
    prouve donc rien. Autorités de remplacement : `billetterie.rodezaveyronfootball.com` (source primaire)
    + **`fotmob.com/api/data/teams?id=4120`** (toute la saison, **en UTC**) + `starting11.com`.
  - `competitions.ffbb.com` répond 200 mais toutes ses pages `/ligues/occ/…` sont en **403 Cloudflare** ;
    `resultats.ffbb.com`, `occitanie.basketball`, `basketball-occitanie.fr`, `v2.ffbb.com` sans DNS.
    **Rodez Basket : 5e échec.** `mjc-onet.com` (le `.com`, contrairement aux `.fr` morts) répond mais
    sert **une page de printemps 2026** périmée. `onet-le-chateau.fr/wp-json` : 418 sans UA, 403 avec UA
    vide — l'inverse de ses images ; seul WebFetch passe. `aveyron.fr` et `musees.aveyron.fr` : 200 avec
    un corps de 222-228 octets (10e veille). `ted.europa.eu/…/pdf` : 0 octet.
  - **`alentoor.fr` et `tourisme-aveyron.com` recyclent des coordonnées d'une fiche à l'autre** : la
    randonnée du Téléthon du 29/11 est donnée à **Rignac** alors que la fiche dit **Belcastel** (19,6 km,
    en zone), et le quine de l'APE d'Escandolières du 28/02 à « Rignac, 43 allée des mots » alors que la
    fiche dit **salle des fêtes de Goutrens**. **Contrôler la plausibilité commune/adresse/coordonnée.**
  - **Aubéria recopie le corps de ses fiches sans le mettre à jour** : deux produits datés du 12/12 et du
    16/12 affichent tous deux « Quand : mercredi 9 décembre ». **Le titre/slug du produit tranche**
    (un produit = une séance datée). Et **`auberia.fr/ateliers` seule n'expose pas tout** : 4 produits de
    décembre n'apparaissent que dans les sous-rubriques `/ateliers/<bijoux|bougie|ceramique|couture|
    linogravure|noel|paper-kraft|peinture|vitrail>`.
- **Absences établies cette semaine (à ne pas re-chercher avant la date indiquée)**
  - **Stages de Noël : absence établie pour la 2e semaine.** `mjcrodez.mapado.com` expose ses 17
    ticketings au complet, **aucun code « JPS2 »**, et annonce que **les inscriptions aux stages de
    vacances n'ouvrent que le 29 novembre** — c'est la date à retenir, pas « mi-novembre ».
    `mjcrodez.fr/agenda/stages-vacances-de-noel/` sert encore l'édition **2022**.
    `rodezaveyronfootball.com/stages/` n'annonce que « vos stages de juillet ». MJC d'Onet : page de
    printemps 2026. Patio : agenda arrêté au 24/12.
  - **« Mes vacances au musée » de Noël et animations du 23/12 au 04/01 : rien** (agenda Soulages 8 fiches
    s'arrêtant au 03/12 pour les créneaux datés, Fenaille 6 fiches jusqu'au 16/12, Denys-Puech 2 fiches le
    06/12, et **`rodez.tickeasy.com` ne vend que 6 produits permanents**).
  - **Ciné-goûters du CGR : 6e veille sans rien.** `/avant-premiere/` n'a que 4 avant-premières,
    `/evenements/` qu'une accroche générique sans date, `/prochainement/` 14 titres jusqu'au 03/02 sans
    ciné-goûter. `cgrcinemas.fr/theaters/w1200-cgr-rodez` est le bon chemin (`/rodez/evenements/` est en
    404) mais ne porte que la grille tarifaire.
  - **Téléthon de Rodez et d'Onet : 7e veille sans rien**, sur les 182 fiches de `ville-rodez.fr/agenda`,
    les 67 d'`onet-le-chateau.fr` (qui en avait 104 le 04/11) et `onet-le-chateau.fr/?s=téléthon`
    (19 résultats, tous 2023-2025).
  - **Marchés de Noël communaux : seul Flavin (12/12) s'est publié cette semaine.** Toujours rien pour
    Onet, Sébazac, Olemps, Luc, Le Monastère, Marcillac et Baraqueville, après un balayage commune par
    commune de rodezagglo (260 fiches), alentoor (18 communes) et tourisme-aveyron (388 fiches).
  - **Vacances d'hiver (6-22/02/2027) : le creux est réel, et désormais chiffré par trois agrégateurs**
    — tourisme-aveyron 24 fiches en janvier et 18 en février, 12actu 27 et 14, alentoor 26 et 13, listes
    quasi identiques et déjà en base. **À rechercher à la veille de mi-janvier**, pas avant.
  - **Montrozier (espace archéologique) est fermé sur toute la fenêtre** : ses fiches ne listent des
    horaires que d'avril à octobre. **Terra Memoria** : toujours aucun événement daté, `terramemoria.fr`
    en 403 — à trancher au 05 65 44 69 27.
  - **Aucun cirque de passage, aucun carnaval, aucune chandeleur dans la fenêtre.** Les actes de Rodez ne
    portent que Zavatta (02-03/2026) et Amar (04-05/2026), passés. Le carnaval de Luc-la-Primaube est le
    **13/03/2027 à 15 h** (hors fenêtre, confirmé).
- **Arbitrages tranchés cette semaine**
  - **Super quine du Rodez Rugby (13/11) : à Rodez.** La fiche Tourinsoft s'intitule « … Onet-le-Château »
    et classe la commune à Onet, mais son adresse « 1 bd du 122e Régiment d'Infanterie » est la salle des
    fêtes de **Rodez**. **L'adresse tranche contre le titre et le champ commune.**
  - **Biathlon Trail de Laissac (17/01) : supprimé, hors zone.** Le 28/10 l'entrée avait été conservée
    avec les coordonnées du bourg de Laissac (19,8 km) ; `biathlon-trail.fr/coursesenfants.html` situe le
    départ à la **salle des fêtes de Sévérac-l'Église**, géocodée à **21,97 km**.
  - **Manège Dubief de la place du Bourg : une seule fiche**, celle de l'arrêté `AG-2026-0831`
    (02/10 → 03/01). Trois fiches concurrentes avaient fini en base.
  - **Colinet 2026 se joue bien les 20, 21, 27 et 28/11 à 20 h 30, et les 4 séances sont COMPLETES**
    (`my.weezevent.com/colinet-2026` : « le spectacle se jouera à guichet fermé »). **Conservées**, avec
    la mention « complet » dans le prix.
  - **« Croire aux fauves » (24/11) reste supprimé** : sa page officielle porte toujours « SPECTACLE
    ANNULÉ » et le spectacle est **absent des 27 ticketings de `theatredes2points.mapado.com`** alors que
    tous les autres titres de la saison y sont. La liste `/agenda/` de la MJC, `ville-rodez.fr` (2 fiches)
    et les quatre agrégateurs ont tort.
  - **« On court à la Baleine » : le 03/12 est réservé aux scolaires** (supprimé) ; le public c'est le
    **04/12 à 14 h** et le **samedi 05/12 de 14 h 30 à 19 h** (journée famille, ajoutée).
  - **« NovAdo fait court » et « NovAdo invite le Conservatoire » : fusion confirmée.** Les deux pages
    officielles de la MJC annoncent le **15/11 à 17 h dans la même salle**, et la page du festival y place
    en plus la restitution d'Extrem'Ados. Une seule fiche (id `novado-fait-court_…`), les deux volets
    décrits dedans, `a-confirmer` levé.
  - **Opéras et ballets du CGR, suite** : « Le Crépuscule des dieux » (03/02, 17 h 45, ≈ 5 h) écarté ;
    « Cosi fan tutte » a **disparu de la programmation**. « Casse-Noisette » du 01/12 à 20 h 15 (fin
    ≈ 22 h 30) est **conservé** — un ballet de Noël en soirée reste une sortie famille assumée.
  - **« Quine gourmand » d'Agen-d'Aveyron (28/11) : anomalie toujours ouverte.** La fiche Tourinsoft se
    contredit encore (« 14h - Salle des Fêtes » dans le corps, « Samedi : à 20h30 » dans le champ
    horaire) et **aucune deuxième source n'existe** (ni alentoor, ni 12actu). Laissée à 20 h 30 avec
    `a-confirmer`.
- **Zone** : nouvelles communes mesurées et retenues — **Belcastel 19,6 km**, Muret-le-Château 16,1 km,
  Balsac 11,7 km, Comps-la-Grand-Ville 13,2 km, Le Vibal 14,7 km, Valady 14,6 km. Rejetées avec leur
  distance : Castanet 20,2 · Pruines 20,4 · Cassagnes-Bégonhès 20,5 · Ségur 21,8 · **Sévérac-l'Église
  21,97** · Escandolières 22,9 · Espalion 24,8 · Naucelle et Salles-Curan 25,2 · Rullac-Saint-Cirq 25,6 ·
  Saint-Côme-d'Olt 26,5. **Arvieu (19,1 km) et Goutrens (19,1-19,2 km) restent dans le rayon à vol
  d'oiseau mais à ≈ 30 km par la route** : question toujours à arbitrer avec le propriétaire du projet.
- **À rechercher explicitement à la prochaine veille** : **patinoire, grande roue, village du Père Noël,
  petit train, forêt lumineuse** — mais **chez Eveniums Concept, l'office de tourisme et la presse**, plus
  dans les actes réglementaires (voir ci-dessus) ; les **horaires des 5 déambulations des Enjoliveurs** ;
  **Téléthon de Rodez et d'Onet** (8e veille) ; **stages de Noël, dont les inscriptions MJC ouvrent le
  29/11** et celles de la MJC d'Onet le 28/11 ; **« Mes vacances au musée » de Noël** et les animations du
  23/12 au 04/01 (`rodez.tickeasy.com` pour prouver l'absence) ; **programme vacances de Noël 11-17 ans de
  la Ville** (via l'API `wp-json/wp/v2/media`) ; **programme de décembre des « Activités parents-enfants »**
  du centre social, attendu **vers le 21/11**, et des maisons de quartier ; **ciné-goûters du CGR** ;
  **Nuits de la lecture du 20 au 24 janvier 2027** (aucun programme local, `nuitsdelalecture.fr/programme?departement=12`
  est vide) ; **heures des 4 matchs N3F du ROC** (8e échec) et des **5 réceptions de Pré-Nationale** ;
  **calendrier de Rodez Basket** (5e échec — un appel au club est probablement le seul moyen) ;
  **jour et stade des réceptions de Rodez AF 2** ; **confirmation des 3 matchs de Fédérale 2 Féminine**
  (toujours sans deuxième source) ; **fin des récurrents « bébés nageurs » d'Aquavallon** (deux agents en
  désaccord, base laissée au 23/01, à trancher au 05 65 77 85 50) ; **Terra Memoria** (05 65 44 69 27) ;
  et les **programmes de janvier-février**, à reprendre **mi-janvier**.
- **Déjà repérés pour la fenêtre suivante (après le 03/03/2027)** : « NovAdo fait son cinéma » les
  **6-7 mars 2027** (jury ados 12-18 ans, 4 séances), rugby Fédérale 2 Rodez - Mauguio-Carnon 07/03,
  « Mérou » 09/03, « Soirée cabaret danse » de la MJC 11/03, OCF 13/03 et 20/03, **carnaval de
  Luc-la-Primaube 13/03 à 15 h**, « Los Almanos » aux Capucines à partir du 11/03, RAF - Sochaux 12/03
  à 20 h, « Madame Bovary… » 16/03, Booder « Ah… l'École ! » 17/03, « Marguerite » à l'Athyrium 18/03,
  « N.Ormes » (cirque) 19/03, Rodez Rugby - Figeac 21/03, « Le journal de Maïa » 23/03,
  « Fin, fin et fin » à La Baleine 25/03, ROC N1M 03/04 et 02/05.

### Veille du 18/11/2026

- **Erreur de briefing à ne pas refaire : Rignac n'est PAS dans les 20 km.** Le briefing distribué aux agents
  la listait « ~19 km » ; le géocodage Nominatim de la mairie (44.4100 / 2.2884) donne **23,7 km**, et trois
  agents l'ont signalé indépendamment. Six fiches de Noël avaient déjà été rédigées et ont dû être retirées
  avant la fusion. **Vérifier chaque commune ajoutée à la liste du briefing avant de la diffuser.**
  Nouvelle commune mesurée et retenue : **La Loubière / Lioujas, 7,6 km** (absente de `docs/SCHEMA.md`).
  Belcastel re-mesuré à 19,4 km, Goutrens à 19,2 km, Boussac (12160) à **18,5 km** — tous en zone.
- **Le contrôle de pertes ne peut pas être automatisé naïvement.** `repair.py --apply` a d'abord rétabli
  d'un bloc les 45 `id` manquants et porté le fichier à 486 fiches : la moitié étaient des **doublons
  légitimes** (trois agents émettant le même atelier podcast sous trois `id` différents). La méthode qui
  marche, et qu'il faut refaire : pour chaque `id` perdu, **chercher dans la sortie un équivalent même
  commune / plages de dates qui se chevauchent / titre proche**, puis **relire la liste à la main**. Le
  classifieur automatique s'est trompé dans les deux sens :
  - il a pris pour des doublons des événements **réellement distincts** dont le titre ne diffère que d'un
    mot : `Accueil jeunesse Mix'Art les vendredis` vs `les mercredis` (r=0,95), **volley R1 masculine vs
    féminine** (r=0,89 et 0,92, 4 matchs perdus), **rugby Fédérale B 13 h 30 vs Fédérale 2 15 h 15** du
    même jour (r=0,84), **broderie vs macramé** (r=0,71) ;
  - il a pris pour des doublons des **séances sœurs avalées** dont l'homologue d'un autre horaire avait
    survécu : peinture sur céramique 17 h (le 14 h restait), broderie 14 h (le 10 h 30 restait),
    **Vive la Magie 19 h** (le 15 h restait, **2e semaine consécutive**), couronne de Noël en tissu.
  **Le filet qui attrape tout : à la fin, lister les fiches d'`avant.json` encore à venir et absentes de la
  sortie, et pour chacune chercher un jumeau même date + même heure + même lieu.** Zéro perte confirmée ainsi.
- **Piège nouveau et vicieux : une fiche corrompue sert d'alibi à la fiche qu'elle a écrasée.**
  `marche-de-noel-de-bertholene` portait (4e semaine) le titre, le lieu ET la commune de Pont-de-Salars ;
  du coup le classifieur a trouvé « Marché de Noël de Pont-de-Salars » dans la sortie avec r=1,00 et a
  déclaré la vraie fiche de Pont-de-Salars « déjà représentée ». **Les deux étaient perdues.**
  Toujours traiter `qa.py --before` (« COMMUNE DE L'ID ≠ CHAMP city ») **avant** le contrôle de doublons.
  Même motif sur `boules-de-noel-en-tissu-seance-de-9-h-30`, qui portait « Couronne de Noël en tissu »
  pour la **3e semaine** — et masquait la vraie fiche `couronne-de-noel-en-tissu`.
- **`merge.py` a de nouveau écrasé 76 `source_checked`** (132 le 11/11, 82 le 04/11). Étape obligatoire.
- **`pdfminer.six` est définitivement cassé ici** (`_cffi_backend` manquant, puis `pyo3_runtime.PanicException`
  de `cryptography`, y compris avec `python3 -I`, et `pip install cffi` ne répare rien). Les quatre agents
  qui ont eu des PDF à lire sont arrivés à la même solution : **`pdftotext -layout` (poppler, `/usr/bin/pdftotext`)**,
  et **`pdftoppm -r 130 -png` + l'outil Read** pour les PDF scannés. **Remplacer pdfminer par pdftotext dans le briefing.**
- **Sources nouvellement utiles**
  - **`aveyron-environnement.com/agenda/` (portail du CPIE du Rouergue) : la trouvaille de la semaine.**
    Agenda réel, filtrable, avec fiches `/evenements/<slug>/` complètes (horaires, tarif, lien HelloAsso,
    téléphone). Il a livré les 3 ateliers ruthénois du cycle 2026-27 : jeu de piste Biodiversité 09/12,
    pleurotes sur marc de café 23/01, sortie botanique 27/02. ⚠️ **le domaine est `cpie-rouergue.com`**, pas
    `.fr` (ENOTFOUND). ⚠️ une fiche peut porter « Millau » dans son chapeau alors que son titre et son
    calendrier disent Rodez : **le titre tranche**.
  - **Cinéma municipal « Le Fauteuil Rouge » à Baraqueville** (`baraqueville.fr/cinema/`, 14 km) : il publie
    sa programmation séance par séance et propose les **ciné-goûters** cherchés depuis 7 veilles au CGR.
    **À repasser chaque semaine.**
  - **`allocine.fr/salle/cinema-W1200/{evenements,avant-premiere,prochainement}/`** est la seule route qui
    rende les séances spéciales du **CGR Rodez** (son propre site et son API restent en 404 / JS pur).
    C'est par là qu'arrivent enfin l'avant-première « Astérix – Le Royaume de Nubie » (22/11) et
    « Des trésors plein ma poche » (10/12).
  - **`tourisme-aveyron.com` accepte une bounding box** : `ReactWay[geo]=<nord>~<est>~<sud>~<ouest>`.
    `…?ReactWay[d]=~2026-11-18~2027-03-10&ReactWay[geo]=44.54~2.84~44.16~2.31` réduit 125 pages à **38**,
    avec JSON-LD complet. Et la recherche plein texte est **`ReactWay[q]=`** (`[recherche]` et `[k]` sont ignorés).
  - **`mjcrodez.fr` : l'AJAX `admin-ajax.php?action=loadmore_agenda`** sort les 7 pages d'agenda d'un coup
    (son `wp-json` est en 401). Et **`mjcrodez.fr/actualite-sitemap.xml` / `agenda-sitemap.xml`** avec leurs
    `lastmod` sont l'outil de preuve d'absence le plus net pour les stages.
  - **`foot-direct.com/equipe/rodez-aveyron-football-ii`** donne les horaires des matchs N2 de la réserve,
    et **`footmercato.net/club/onet-le-chateau-football/`** la grille des confrontations de l'OCF.
  - **`vide-greniers.org`** : la fiche d'un événement **récurrent** renvoie tout le calendrier annuel dans
    son JSON-LD quelle que soit la date de l'URL.
  - **`mjc-onet.com` n'est plus périmé** (il sert la saison 2026-2027) et son `wp-json/wp/v2/media` est ouvert :
    **le retirer de la liste des sources bloquées.**
  - `rugbyamateur.fr` : **403 en curl, mais fonctionne en WebFetch.**
- **Sources nouvellement bloquées** : `lepetitjournal.net` (Cloudflare 403, en curl comme en WebFetch),
  `kefesh.com` (le `.com`, DNS/502 — le site reste `kefesh.fr`), `montrozier.fr` (502), `bertholene.fr` (reset),
  `valady.fr` (certificat TLS qui ne couvre pas le domaine), `mairie-sebazac.fr` (502), `caue-aveyron.com`,
  `cdos12.fr` (520), `kidiklik.fr/12` et `bougeenfamille.com/agenda/aveyron` (404),
  `aveyron-culture.com/agenda` (404), `competitions.ffr.fr` (redirige vers une appli 100 % JS).
  **`centrepresseaveyron.fr/aveyron/rodez/page-N` ne pagine plus** : les pages 2 à 6 sont strictement
  identiques à la page 1. **`rodez-tourisme.fr/agenda/les-sorties-a-rodez/` est rendu en JS** (illisible en
  curl) et puise dans le même Tourinsoft que `rodezagglo.fr` : **redondant, ne plus y passer 21 pages.**
  `ville-rodez.fr/agenda/?id1[currentPage]=N` exige **`curl -g`** (sinon « bad range in URL »).
- **Noël à Rodez : 8e veille, mais l'absence est désormais datée à quelques jours près.**
  La page `ville-rodez.fr/sports-loisirs/culture-loisirs/animations/`, **modifiée le 16/11**, dit mot pour mot
  « **Programme en cours d'élaboration** » tout en annonçant animations, ateliers, déambulations musicales,
  **forêt lumineuse** et marchés. Le bandeau **« Rodez en Fête »** (`uploads/2026/11/2026-noel-web2.jpg`) a été
  déposé le **16/11** et `2026_NOEL-Web-1.jpg` le 09/11, mais **aucun `*NOEL*prog*.pdf`** dans les 400 derniers
  médias (API `wp-json/wp/v2/media`, 09/10 → 17/11). `rodez-tourisme.fr/agenda/noel/` sert encore l'édition **2025**.
  `tourisme-aveyron.com?ReactWay[q]=patinoire` : **0 résultat dans tout l'Aveyron** sur la fenêtre.
  **Eveniums Concept** (titulaire du lot) : site retrouvé à **`eveniums-concept.com`** — ⚠️ il **répond 404 sur
  toutes ses pages tout en servant le bon contenu**, ne pas conclure à l'absence sur le code retour ; rubriques
  « Magie de Noël / Forêt Magique / Spectacle de Noël », mais **aucune mention de Rodez 2026**. Tél. 05 65 42 63 76.
  Un article de Centre Presse du 06/11 indique que les illuminations doivent être opérationnelles **pour le 3 décembre**.
  **Le programme est imminent : re-balayer l'API média et la page « animations » en priorité absolue le 25/11.**
- **Téléthon : enfin des prises, mais toujours rien à Rodez (9e veille).** Trouvés cette semaine :
  **« En marche pour le Téléthon » à Onet-le-Château** (28/11, 9 h 30, départ du Patio — 1re fois en 9 veilles),
  **concert de la chorale du Haut Ségala à l'église de Boussac** (28/11, 15 h, via l'affiche déposée sur
  `baraqueville.fr/wp-json/wp/v2/media`), le **défi sportif « spécial enfant » de Goutrens** (05/12, 15 h) et
  la randonnée de Fijaguet (06/12). À Rodez même : 0 occurrence dans les 173 fiches de l'agenda de la Ville,
  les 256 de Rodez Agglo, les 300 médias déposés depuis le 21/10 et les 355 fiches Tourinsoft de la zone.
- **Marchés de Noël communaux : la semaine du déblocage.** Sébazac-Concourès 22/11, Luc-la-Primaube 29/11,
  Clairvaux-d'Aveyron 05/12, **Village de Noël des Audacieuses Ruthénoises au Domaine de Combelles**
  (Le Monastère, 5-6/12 — il était au Haras en 2025, **changement de lieu**). Toujours rien pour Onet, Olemps,
  Sainte-Radegonde, Marcillac, Baraqueville. ⚠️ la fiche OT de Sébazac porte un `startDate` corrompu
  (« 26-12-22 ») : **lire la description avant de se fier aux dates du JSON-LD**.
- **Croisement Kefesh (18/11)** : 128 événements, 73 absents de la base, **52 dans la fenêtre**. Retenus : 7
  (3 ateliers CPIE, 3 séances « Place verte » au quartier Saint-Éloi, la soirée jeux de rôle « Sagas & Séries »
  de la MJC du 28/11, dont le **formulaire Google d'inscription de Roll'Dez fait office de page officielle**).
  Écartés et pourquoi : 6 soirées Beaujolais, 4 cafés des langues, 3 conférences du musée Soulages, Muriel Robin,
  Les Chevaliers du Fiel, Laurent Boyer ×2, Queerbaret ×2, concerts de bar — **adultes** ; « La Mère Noël est une
  rockeuse » — **Millau, hors zone** ; « Randonnée autour de la faune » (9 km, 215 m D+, 28 €) — **pas un public
  enfant** ; les 4 ateliers de Noël des **Escapades Créatives** (21/11, 28/11, 12/12, 18/12) — leur page officielle
  affiche « **Individuel adulte 45 €** » et aucun âge ; « Adieu monsieur Haffmann » — pièce adulte sans page officielle.
  **2 faux positifs du script** : RAF - Nantes (05/02) et RAF - Guingamp (12/02) **sont bien en base** — Kefesh
  écrit la commune du stade Paul-Lignon « **Vieussens** », ce que `kefesh.py` ne rapproche pas de « Rodez ».
  **Piste d'amélioration du script : normaliser « Vieussens » en « Rodez ».**
- **Arbitrages tranchés cette semaine**
  - **OCF - Anglet Genêts : dimanche 06/12 à 14 h 30 au stade de La Roque**, et non samedi 05/12 à 18 h.
    Deux sources contre la fiche Tourinsoft : la page de la mairie d'Onet (qui donne le stade et 14 h 30-16 h)
    et la grille des confrontations de footmercato (« Anglet Genets … 06 déc. »). Même famille d'erreur que le rugby.
  - **Deux bourses aux jouets distinctes à l'Athyrium**, et non un conflit de date : **05/12 9 h-16 h, APE des
    écoles publiques des 4 Saisons** (avec shooting photo de Noël) et **06/12 9 h-17 h, APEL Saint-Bernard**.
    Deux fiches vide-greniers.org (1045343 et 1036388), deux organisateurs, les deux `EventScheduled`.
  - **`handball-n3f-roc-aveyron-muret-hbc_2027-02-27` portait le match N1M ROC - Montpellier** : `id` renommé en
    `match-n1m-roc-handball-montpellier_2027-02-27_rodez` (il mentait déjà, la perte de favori était inévitable)
    et le N3F Muret réintroduit sous son propre `id`.
  - **« Bruits de Couloirs » est la troupe** (école de théâtre de La Primaube), **« Côté cour... côté jardin »
    le spectacle** : deux agents donnaient chacun un des deux noms. Titre fusionné.
  - Adresse de l'**Amphithéâtre de Rodez** harmonisée sur la variante majoritaire (**4 bd du 122e R.I.**,
    44.3533068 / 2.5681351) : 6 fiches portaient « 17 bd du 122e R.I. » et des coordonnées décalées.
  - **Supprimés** : les 2 quines de **Salmiech** (hors zone), le **Téléthon des pompiers de Baraqueville**
    (05/12) et le **marché de Noël de Baraqueville** (12/12) — leurs pages ont disparu, l'agenda municipal
    s'arrête au 27/11 et l'API média ne porte que la Tombola de Noël (tirage 13/12 14 h) ; vérifié deux fois.
- **Absences établies (ne pas re-chercher avant la date indiquée)**
  - **Stages de Noël : 3e semaine d'absence, mais la date est connue.** `mjcrodez.mapado.com` n'expose que
    9 billetteries, aucune n'est un stage, et le bandeau annonce l'ouverture des inscriptions le **29 novembre**
    (MJC d'Onet : **28 novembre**). L'actualité `stages-et-activites-decouverte-noel-2026` est en 404 ;
    celle de l'an dernier avait été publiée le **25/11**. **À reprendre le 25/11, c'est imminent.**
    Côté sport : `rodezaveyronfootball.com/stages/` n'annonce toujours que « vos stages de juillet ».
  - **« Mes vacances au musée » de Noël : inexistant.** Les fiches Tourinsoft de l'édition de Toussaint
    répondent **410 Gone** sur les quatre façades et aucune nouvelle n'a été créée ; `rodez.tickeasy.com` ne vend
    que **6 produits permanents**. Agendas : Soulages s'arrête au 13/12 pour les créneaux datés, Fenaille au 16/12,
    Denys-Puech au 06/12. **Rien du 23/12 au 04/01 côté musées** — mais la fenêtre n'est plus vide pour autant :
    ciné-club de Goutrens le 23/12, **expo de crèches à l'église d'Ayrinhac (Bertholène) du 20/12 au 03/01**,
    gospel à Saint-Amans le 01/01.
  - **Nuits de la lecture (20-24/01/2027, thème « L'enfance ») : aucun programme local.** L'API cartographique
    `nuitsdelalecture.fr/api/map/evenement/markers` fonctionne (8 512 points) mais **les 18 points autour de Rodez
    portent tous « Thème 2026 »** : c'est l'édition passée. `/api/map/evenement?departement=12` répond 504.
  - **Vacances d'hiver (6-22/02) : rien de neuf**, trois agrégateurs donnent des listes déjà en base.
    **Programmes de janvier-février : rien nulle part** (Ville, Patio, centre social, médiathèques).
    **Programme de décembre des « Activités parents-enfants » : toujours pas publié** (les 2 fiches Tourinsoft
    portent encore novembre). **À reprendre mi-janvier pour février.**
  - **Rodez Basket : 6e échec, mais la cause est trouvée** — le club a été **relégué en Prénationale masculine**
    pour 2026-2027 (Centre Presse). Site officiel **`rodezbasketaveyron.fr`** (répond 200) mais ses actualités
    s'arrêtent en **août 2025**. **Contacts : 06 65 12 73 30 / contact@rodezbasketaveyron.fr — un appel est
    probablement le seul moyen.**
  - **Aucun cirque de passage, aucun carnaval, aucune chandeleur, aucune galette en zone.** Seul « Sakatu Tseule »
    (02/12, Carcenac-Peyralès, dès 3 ans) est retenu. Carnaval de Luc-la-Primaube **13/03/2027**, hors fenêtre.
    **Montrozier reste fermé** jusqu'en avril ; **Terra Memoria** toujours sans événement daté (05 65 44 69 27).
  - **Haras de Rodez : 8e veille sans animation enfants** (Festi'Liens du 28/11 mis à part, déjà en base).
- **À rechercher explicitement le 25/11** : le **programme « Rodez en Fête » 2026** (API média + page
  « animations » + l'article « où sortir ce week-end » de Centre Presse du jeudi soir) ; les **horaires des 5
  déambulations des Enjoliveurs** (le contrat DEC2026/303 dit « à déterminer sur la feuille de route » — seul
  l'OT au 05 65 75 76 77 ou la mairie au 05 65 77 88 00 peuvent répondre) ; les **stages de Noël** (MJC Rodez
  le 29/11, MJC Onet le 28/11, Patio après le 24/12) ; le **programme de décembre des Activités parents-enfants**
  et des maisons de quartier ; le **programme vacances 11-17 ans de la Ville** ; les **ciné-goûters du Fauteuil
  Rouge de Baraqueville** (programmation hebdomadaire) ; les **marchés de Noël** d'Onet, Olemps, Sainte-Radegonde,
  Marcillac et Baraqueville ; les **heures des matchs N3F et Pré-Nationale du ROC** (9e et 2e échec) ;
  le **calendrier de Rodez Basket** (par téléphone) ; la **fin des bébés nageurs d'Aquavallon** (05 65 77 85 50) ;
  l'horaire de **Rodez AF 2 - Toulouse FC 2** du 07/03.

### Veille du 25/11/2026

- **La leçon de la semaine : le programme municipal de Noël existait depuis deux jours et aucune page du
  site ne le montrait.** `ville-rodez.fr/uploads/2026/11/2026_NOELprogramme.pdf` (12 pages) a été déposé le
  **23/11 à 13 h 16** et n'était lié **depuis aucune page** : la page « animations » affichait encore
  « Programme en cours d'élaboration », l'agenda Diffusio n'en portait rien, et la presse locale n'avait
  rien publié (13 requêtes Centre Presse → un seul article 2026, celui du 15/10 sur le marché ;
  5 recherches 12actu → 0 article de novembre-décembre). **Seule la liste chronologique de
  `wp-json/wp/v2/media` l'a trouvé**, et deux agents l'ont trouvé indépendamment par ce seul chemin.
  **C'est désormais LE premier geste de chaque veille** : `curl -sSL "https://www.ville-rodez.fr/wp-json/wp/v2/media?per_page=100&page=N&orderby=date&order=desc"`
  sur 3 à 4 pages, et lire les noms de fichiers un par un. Rappel : la base d'URL est `/uploads/…`,
  **jamais** `/wp-content/uploads/…`, et **`&search=` est tokenisé par mot : il ne prouve aucune absence.**
- **Noël 2026 à Rodez : l'énigme de 9 veilles est résolue, et la réponse est « non ».** Il n'y a **ni
  patinoire, ni grande roue, ni petit train, ni fête foraine**. Le « village féérique » attribué à Eveniums
  Concept (DEC2026-271, 99 995,50 € HT) est **l'occupation de tout le jardin public du 05/12 au 04/01**,
  inauguré le 05/12 à 17 h — c'est la « forêt lumineuse » annoncée, et la page produit « Forêt Magique » du
  concessionnaire décrit exactement ce décor. Ont été trouvés en plus : **feu d'artifice le 05/12 à 18 h 30**
  (parking de la salle des fêtes), **projection féérique sur la cathédrale, place d'Armes, du 18/12 au 02/01
  de 18 h à minuit** (lancement le 18/12 à 18 h avec la chorale du CRDA), boîte aux lettres du Père Noël
  (05→24/12), photo avec le Père Noël (19→24/12, 15 h-18 h), vitrines animées et sapin géant place de la
  Cité, jeux en bois place Raynaldy (12, 13, 19, 21/12), sculptures sur glace (12/12), 10 ateliers
  dessin/origami/maquillage au carrefour Saint-Étienne, 3 descentes en rappel de la mairie, arrivée du Père
  Noël le 23/12 à 15 h 30, « Chante avec le Père Noël » le 24/12 (2 séances), Rodez-Bamberg (18-20/12),
  Noël solidaire (05→26/12) et 8 rendez-vous de la médiathèque-ludothèque. **Le marché de Noël est corrigé :
  22 chalets** (et non 20), place Foch du 11 au 31/12, 10 h-19 h dim-jeu **et le 24/12**, 10 h-21 h ven-sam.
  Divergence assumée : l'arrêté AG-2026-0847 disait 20 chalets et dimanche 10 h-20 h ; **le programme, plus
  récent, fait foi**. **Les horaires des 5 déambulations des Enjoliveurs manquent toujours** : le programme
  confirme les 5 dates et donne enfin les synopsis, mais n'écrit que « déambulation dans les rues »
  (vérifié page par page en PNG). Seul l'office de tourisme (05 65 75 76 77) peut encore les donner.
- **Téléthon de Rodez : trouvé, après 10 veilles — et il était minuscule.** Deux actions seulement, toutes
  deux le 05/12 : la **vente solidaire place Charles-de-Gaulle** (opération Noël Solidaire de la Ville) et la
  **disco-roller déguisée du Rodez Roller Hockey à 20 h 30**. C'est pourquoi 10 veilles n'avaient rien
  trouvé : 0 occurrence de « Téléthon » sur les 162 fiches de l'agenda municipal, l'information n'est que
  dans le programme de Noël et dans un arrêté. **Le Téléthon de Luc-la-Primaube** (5 fiches) est venu d'un
  **article de Centre Presse du 24/11** : pour le Téléthon, la presse locale du lundi-mardi précédant le
  week-end national est la meilleure source, pas les agendas.
- **Arbitrage de la semaine : une fiche qui se contredit se tranche sur le faisceau, pas sur le corps du
  texte.** La fiche Tourinsoft de la disco-roller porte le 05/12 dans son champ date et « samedi
  12 décembre 2026 » dans son corps. Quatre indices contre un : le champ date, la clôture des réservations
  « avant samedi 5-12 16 h » (cohérente à 4 h d'un événement du 05/12, absurde une semaine avant le 12/12),
  le week-end national du Téléthon des 4-5/12 puisque l'événement est à son profit, et surtout
  **l'arrêté municipal AG 2026-0835 du 19/11** (« à l'occasion d'une disco roller, Amphithéâtre, 17 bd du
  122e RI, **le 05 décembre 2026 de 19 h à 24 h** »). Kefesh donnait aussi le 05/12. **Retenu : 05/12.**
  Trois agents sur quatre avaient conclu au 05/12, le quatrième au 12/12 sur la seule foi du corps de texte.
  **Quand une fiche se contredit, le nom et le contenu d'un arrêté municipal tranchent.**
- **CORRECTION DU REX DU 18/11 : l'Amphithéâtre de Rodez est au 17 boulevard du 122e Régiment d'Infanterie,
  pas au 4.** L'harmonisation de la semaine dernière sur « 4 bd » était fausse : le « 4 » vient du champ
  adresse mal formé de Tourinsoft (« BD du 122 Régiment d'Infanterie - 4 »). Les arrêtés de la Ville
  (AG 2024-0847, AG 2025-0670, AG 2026-0835) donnent tous le **17**. 22 fiches harmonisées.
  ⚠️ **Piège associé : la salle des fêtes de Rodez est au 1 bd du 122e R.I.**, sur le même boulevard — un
  remplacement en masse sur « 122e » lui attribue l'adresse de l'Amphithéâtre (5 fiches à rattraper cette
  semaine). Filtrer sur le `venue`, jamais sur l'adresse seule.
- **Les stages de vacances de la MJC de Rodez : trouvés, et la date d'ouverture annoncée était fausse.**
  **Les inscriptions ont ouvert le mardi 24/11 à 13 h 30, pas le 29/11** comme l'annonçait le bandeau.
  `mjcrodez.mapado.com` est passé de 9 à **44 billetteries, dont 34 codes JPS2** → 35 stages du 19 au 31/12
  (12 € + adhésion, guitare 50 €). Et surtout : **l'actualité s'appelle
  `stages-et-activites-decouverte-hiver-2026`, pas `…-noel-2026`** — c'est pourquoi elle répondait 404
  depuis trois veilles. **Chercher « hiver » autant que « noel » dans les slugs de la MJC.** Son flyer PDF
  donne les lieux délocalisés (tennis de table → Amphithéâtre, BMX → skate-park de Bourran) et un stage
  Minecraft dès 12 ans le 23/12 absent de la billetterie. La MJC d'Onet a publié son centre de loisirs
  21→31/12 (thème cirque et magie) sur `mjc-onet.com/wp-json/wp/v2/media`.
- **`merge.py` : le bilan de la semaine, et une erreur d'orchestration à ne pas refaire.**
  17 `id` disparus + 2 fiches corrompues au premier passage, puis **36 séances distinctes avalées** trouvées
  par un contrôle plus fin, et **2 corruptions supplémentaires que le comptage par créneau ne peut pas
  voir**. Au total **44 fiches rétablies, 4 réécrites, 99 `source_checked` forcés**.
  - **Le contrôle « créneaux réduits » de `qa.py` est trop bruyant pour être lu** (108 créneaux, dont la
    quasi-totalité sont le même événement émis par plusieurs agents). **Contrôle utile : regrouper d'abord
    les entrées par commune + titre à ≥ 0,75, puis comparer le nombre de groupes au nombre de survivants.**
    Il est passé de 108 lignes à 42, dont 36 vraies pertes.
  - **Ce contrôle a lui-même un angle mort** : quand une fiche corrompue occupe le créneau de celle qu'elle
    a écrasée, le compte est satisfait. Deux cas cette semaine : `telethon-de-luc-marche-et-velo` portait le
    contenu du feu d'artifice (et le feu d'artifice avait disparu), et
    `stage-de-noel-mjc-fabrication-couronne-de-porte-en-macrame-d` portait le titre du stage de dessin.
    **Le seul filet sûr reste de comparer le nombre total d'événements attendus à celui obtenu, et de relire
    la liste des « sortis » en vérifiant que chaque ligne est une suppression voulue.**
  - **⚠️ ERREUR D'ORCHESTRATION À NE PAS REFAIRE** : voyant un `id` disparu dont le jumeau portait le même
    titre, la même date et la même heure, j'ai conclu à un simple changement d'`id` et renommé le survivant.
    C'était faux pour le rugby : **les matchs de Fédérale B (13 h 30) et de Fédérale 2 (15 h 15) du même jour
    au stade Paul-Lignon sont DEUX rencontres distinctes, toutes deux déjà en base.** Le renommage a réparé
    la fiche de Fédérale 2 et détruit celle de Fédérale B (3 dates : 17/01, 31/01, 21/02). **Avant de
    renommer un survivant, vérifier que l'ancien id n'existait PAS dans `avant.json` : s'il y était, ce
    n'est pas un renommage, c'est une fusion de deux fiches réelles.** L'erreur a été attrapée par le
    comptage final des « supprimés volontairement », pas par `qa.py`.
  - **Classes de pertes confirmées cette semaine** (toutes déjà décrites les semaines passées, toutes
    revenues) : séances d'un même atelier à deux horaires (peinture sur céramique 14 h/17 h, broderie
    10 h 30/14 h, soda naturel, origamis, Vive la Magie 15 h/19 h — **3e semaine**, « Tourne fête »
    9 h 30/10 h 45) ; stages du même intitulé à deux tranches d'âge (escalade MJC 5-7 / 8-9 / dès 10 ;
    UpZone 4-6 / 7-9 / 10-12 / 13-16) ; volley masculin et féminin du même jour au gymnase Frugère
    (**3e semaine**) ; Mix'Art mercredis et vendredis (**2e semaine**) ; les 4 séances de 18 h du spectacle
    équestre de Combelles avalées par celles de 15 h ; et **le préfixe de lieu sur 12 caractères**, qui a
    encore fait communiquer `marche-de-noel-de-bertholene` et `marche-de-noel-de-pont-de-salars`
    (**5e semaine de suite**) et le quine de Bertholène avec celui de Mayran (deux « salle des fêtes »).
- **Sources nouvellement utiles**
  - **`pontdesalars.fr/agenda/<slug-tourinsoft>` relaie N'IMPORTE QUELLE fiche Tourinsoft de l'Aveyron
    en 200** (testé sur Montrozier, Salmiech, Valady, Clairvaux, Agen-d'Aveyron, Le Monastère).
    **C'est devenu le meilleur contournement des mairies injoignables et des pages détail de
    tourisme-aveyron**, passées 100 % JS.
  - **`rodezaveyronfootball.com/2026/11/le-programme-du-week-end-N/`** : la liste hebdomadaire de toutes
    les équipes du RAF avec date, heure et stade exacts. Elle a corrigé l'horaire des réceptions de la
    réserve en National 2 (**14 h 30 et non 15 h**) et situe les réceptions D3F au **Stade de Vabre**.
  - **`12actu.com/sport/rugby/rodez-rugby/calendrier-resultats?team=rodez-rugby-f1-2026&journee=N`** : le
    calendrier FFR complet de la **Fédérale 2 Féminine** (poule 1, J1→J14) avec dates, horaires et sens
    domicile/extérieur. **C'est la deuxième source cherchée depuis 4 veilles.** Elle établit que
    `rugbyamateur.fr` recopie bel et bien le calendrier masculin sur ses lignes féminines : les Ruthénoises
    jouaient **à** Saint-Orens le 22/11 quand notre base disait domicile. Deux agents l'ont trouvée
    indépendamment et ont conclu à l'identique : 13/12 Labruguière 15 h ✔, 07/02 Camarès-Lacaune-
    Saint-Affrique 15 h ✔ (tags `a-confirmer` levés), **07/03 corrigé en Ras Novas RCM/MUC à 14 h**
    (Mauguio-Carnon n'est pas dans la poule) et **J10 Rodez - Stade St Orennais le 28/02 à 15 h ajouté**.
  - **`leclubrodez.com` + son `wp-json/wp/v2/etn` (31 fiches) = la source primaire du Club**, dont la salle
    est **en travaux 20 mois** : sa saison est 100 % itinérante, d'où les fiches « Le Club à … ».
    ⚠️ ses séances scolaires ne sont pas signalées comme telles mais par leur tarif (6 €/élève) et leurs
    horaires (10 h et 14 h 30) : « Les Facéties de Béber et Zinzin » et « Bal des enfants » de mars sont
    scolaires. Comme chez `theatredes2points.mapado.com`, où ce sont les titres préfixés d'un `*`.
  - **`nuitsdelalecture.fr/api/map/evenement/markers` a basculé sur l'édition 2027** (les 18 points
    « Thème 2026 » du 18/11 ont disparu) : **1 seul événement en zone**, « Lecture, entre émotion et
    partage » par les lycéens du lycée Foch, **librairie Maison du Livre, Rodez, 21/01 18 h 15**.
    `nuitsdelalecture.fr/node/<id>` rend la fiche complète d'un marqueur.
  - `aveyron-environnement.com/agenda/` (CPIE) a livré la **Nuit de la chouette du 13/03/2027** ;
    `reseau.bibliotheque.baraqueville.fr/evenements` couvre 7 médiathèques du Ségala ;
    `escapades-creatives-ateliers.netlify.app` expose tout son calendrier dans `const ateliers=[…]`
    alors que **la page rendue affiche « Aucun atelier à venir »** ; `zamcreatif.fr/ateliers` cache ses
    dates dans un bloc JS `var D={…}` en bas de page (le HTML visible n'en montre aucune) ;
    `rochandball.com/billetterie-…` porte le calendrier N1M en clair dans son JavaScript.
  - **`mjcrodez.fr` répond correctement en curl avec un User-Agent de navigateur** (deux agents le
    confirment) : le REX du 28/10 « renvoie sa page d'accueil pour toute URL en curl » est **périmé**.
    De même `rodez-tourisme.fr/offres/<slug>/` est lisible en curl.
- **Sources nouvellement bloquées ou dégradées**
  - **`12actu.com/agenda` et `/rodez/agenda` sont passés derrière Cloudflare** (« Just a moment… », 403
    même avec User-Agent) ; `/rodez/agenda?categorie=…` est 403 **même en WebFetch**. Seuls
    `12actu.com/agenda` nu et `12actu.com/recherche` passent en WebFetch. **L'agenda 12actu n'est plus
    dépouillable par pagination** et sa liste mélange désormais fiches d'événements et articles millavois.
  - **`tourisme-aveyron.com` a changé de gabarit : plus aucun JSON-LD `Event` ni `dateCreated` sur ses
    listes comme sur ses fiches** (0 bloc Event sur 26 pages, 693 résultats), et ses pages détail sont
    100 % JS en curl. **La méthode `dateCreated` des REX du 04 et du 11/11 est morte. Remplacement validé :
    filtrer sur l'horodatage encodé dans l'identifiant `TFO…-FMA-AAAAMMJJhhmmss`**, qui isole exactement
    les fiches créées depuis la veille précédente (40 fiches ≥ 18/11 sur 406). Sa bounding box rend
    693 résultats mais **406 slugs uniques sur 34 pages** (doublons entre pages).
  - **`alentoor.fr/sainte-radegonde` sert la commune des Deux-Sèvres** (Thouars, Oiron) : slug inutilisable.
  - **Les sous-pages d'`eveniums-concept.com` sont en 403** (seul l'accueil passe) ; **`…/index.php/<chemin>`
    répond** (404 mais contenu complet) là où `/<chemin>` renvoie un vrai 403.
  - **`v1.scorenco.com` : les widgets intégrés par le ROC sont cassés** (chunks `_next` en NoSuchBucket) et
    `scorenco.com` est vide en curl comme en WebFetch → **source définitivement abandonnée**.
  - Nouveaux blocages : `mjcrodez.fr/wp-json` (401 `rest_login_required`), `ticketmaster.fr` (403),
    `cc-conques-marcillac.fr` (reset + 404), `espacegeorgesrouquier.fr` (403 en curl, OK en WebFetch),
    `www.salles-la-source.fr` (plus de DNS), `lespetitsdebrouillards.org/occitanie` et `lpo.fr/agenda` (404),
    `francas12.fr` (pas de DNS), `la-baleine.eu/le-krill-cafe-culturel/` (404),
    `musee-soulages-rodez.fr/fr/recherche` et `/fr/visiter/famille/` (404),
    `ville-rodez.fr/…/la-mediatheque-ludotheque/` (404 : la bonne URL est `/mediatheque-ludotheque/`),
    `upzone360.fr`, `haras-rodez.com`, `gymclubruthenois.fr`, `judoclubruthenois.fr` (sans DNS),
    et **tous les domaines du basket aveyronnais sans exception** (`occitanie.ffbb.com`, `extranat.ffbb.com`,
    `v2.ffbb.com`, `basketaveyron.fr`, `aveyron.ffbb.com`, `comite12basketball.fr`).
    ⚠️ `sentiers-sauvages.fr` est **un élevage de chats**, sans rapport avec les Sentiers Sauvages du
    Monastère, qui n'ont pas de site. `centrepresseaveyron.fr/recherche` ne rend plus que des archives
    2024-2025. **`mediatheque.ville-rodez.fr` : 12e veille sans accès** (passer par ville-rodez.fr).
- **Absences établies avec chiffres (ne pas re-chercher avant la date indiquée)**
  - **« Mes vacances au musée » de Noël : inexistant** (0 occurrence de « vacances » sur les 3 agendas de
    musées — Soulages 8 fiches, Fenaille 2, Denys-Puech 3 ; `rodez.tickeasy.com` toujours à 6 produits
    permanents et **en mode « Maintenance/TEST »**, désormais servi par Vivaticket). Mais la fenêtre du
    19/12 au 04/01 n'est pas vide côté musées : **atelier « carte de vœux » au Denys-Puech le 03/01
    14 h-17 h** et **visite guidée du Fenaille le 03/01 14 h 30**, les deux gratuites. **Rien du 23/12
    au 02/01.** ⚠️ les ateliers Fenaille et Denys-Puech annoncés dans le programme de Noël **n'ont aucune
    date publiée** (réservation `billetterie.rodez-tourisme.fr`) : à reprendre.
  - **Ciné-goûters du CGR : 8e veille sans rien** (0 occurrence de « goûter » sur les 3 routes allociné ;
    il n'affiche qu'une offre permanente « jeune public 5 € toute l'année », sans dates).
    **Le seul vrai ciné-goûter de Noël est à Goutrens** (« L'enfant du désert », 23/12 15 h, dès 7 ans,
    5 €/3 €) ; **le cinéma municipal de Baraqueville reste la meilleure piste** pour ce format.
  - **Vacances d'hiver (06→22/02) : le robinet ne s'est PAS ouvert, et on sait enfin pourquoi** —
    `mjcrodez.fr/stages-vacances` écrit que **« le programme est édité environ trois semaines avant les
    vacances »**, soit **vers le 16/01**. Chiffres : 44 billetteries Mapado sans aucun code postérieur à
    JPS2 ; **Aubéria 0 produit daté après le 30/12 sur 76 produits** (toutes les sous-rubriques
    dépouillées, 7 inédites) ; **Patio 0 activité après le 24/12 sur 58 fiches** ; tourisme-aveyron
    13 fiches sur la quinzaine dont 11 déjà en base ou adultes ; alentoor `activites-enfants` 6 fiches
    seulement en janvier-mars. **En janvier, en revanche, le robinet s'est ouvert** (50 fiches
    tourisme-aveyron contre 24 au 18/11) mais tout était déjà couvert. **Reprendre à la veille du 13 ou
    du 20 janvier.**
  - **Programme ados / vacances de la Ville : rien** (aucun `2026_VACnoel*` ni successeur du
    `2026_MERC12-17ans_NovDec.pdf` sur les 400 derniers fichiers de l'API média, 16/10 → 24/11).
    **Maisons de quartier** : seul `2026_GourganNOV-FLY.pdf`, aucun programme de décembre.
    **Série « Activités parents-enfants » du centre social : la parution « vers le 21 » n'a pas eu lieu**,
    les 2 fiches Tourinsoft n'affichent encore que novembre.
  - **Aquavallon : 0 article 2026 sur les deux titres de presse** (derniers : 19/10/2026 pour la Toussaint,
    16/12/2024 pour Noël) et 0 occurrence de « nocturne » ou « Noël » sur les deux pages du pôle aquatique.
    **Aucune animation de vacances annoncée.** En revanche la question des **bébés nageurs est tranchée** :
    `rodezagglo.fr/…/le-pole-aquatique/les-activites` dit « tous les samedis de 9 h à 12 h (hors vidange) »
    **sans date de fin**, et la session Aquanat court **du 30/11/2026 au 20/03/2027** → `end_date` portée à
    la fin de fenêtre. La fin au 23/01 qui traînait depuis deux veilles n'était appuyée par aucune page.
  - **Basket (7e échec) et heures des matchs N3F du ROC (10e échec)** : tous les domaines FFBB sont morts
    ou en 403, `api-dofa.ffhandball.fr` est injoignable depuis 8 veilles, la Ligue Occitanie ne publie pas
    d'horaires et les widgets du club sont cassés. **Acquis utiles obtenus par la presse** : Rodez Basket
    joue **le samedi à 20 h à l'Amphithéâtre**, poule avec Cugnaux, Valence-Condom, TOAC, Jegun et Cahors ;
    le calendrier image du ROC confirme les 4 réceptions N3F (05-06/12, 09-10/01, 16-17/01, 27-28/02) mais
    **ne donne que des week-ends**. **Les deux demandent un appel : 06 65 12 73 30 pour le basket.**
    Ne pas y consacrer une nouvelle passe de recherche web.
  - **Athlétisme** : sur les 21 compétitions FFA de l'Aveyron de la fenêtre, **une seule à Rodez** (Ronde
    de Noël du 06/12, dont les courses enfants sont **gratuites** à 9 h 45, 9 h 55 et 10 h 05).
  - **Marchés de Noël : il n'en manque plus que 4** (Onet-le-Château, Sainte-Radegonde, Marcillac-Vallon,
    Baraqueville), établis absents sur les 58 fiches d'Onet et les 19 fiches « marché de Noël » en zone de
    tourisme-aveyron. Trouvés cette semaine : Le Monastère 29/11, Trémouilles 29/11, Olemps 13/12, centre
    équestre de Bozouls 20/12. **Carnavals 2027 : seul celui de Luc-la-Primaube (13/03, 15 h) est publié** ;
    celui de Rodez s'est tenu les 6-7/03 en 2026 et son arrêté ne paraît qu'en février → **à chercher à la
    veille de mi-février**. **Mardi gras tombe le 16/02/2027, en pleines vacances d'hiver.**
- **Arbitrages et corrections de fond**
  - **« Croire aux fauves » (24/11) : définitivement supprimé.** 0 occurrence sur les 6 pages AJAX de
    mjcrodez.fr, sur les 120 fiches de ville-rodez.fr et sur les 22 billetteries du Théâtre des 2 Points.
    Il est maintenant hors fenêtre : le dossier est clos. **« La mère Noël est une rockeuse » (12/12) est
    encore listée à Rodez par deux fiches alentoor** alors qu'elle se joue à **Millau** : le garde-fou
    reste nécessaire.
  - **« Tourne fête » à la médiathèque de Luc le 19/12 : deux séances, pas une.** La fiche dit mot pour mot
    « Deux séances de 30 minutes sont prévues à 17h et 18h » alors que son champ structuré dit « de 17h00
    à 18h00 ». Un agent avait lu le champ, un autre le texte. **Quand le champ horaire d'une fiche Tourinsoft
    ressemble à une plage, vérifier dans le corps s'il ne s'agit pas de deux séances.**
  - **4 descriptions factuellement fausses rattrapées** par la re-vérification, toutes contaminées par une
    fiche voisine lors d'une veille précédente : bougeoir de Noël céramique, couture suspensions de Noël,
    quine gourmand d'Agen-d'Aveyron, jeux de société de Laissac. **Relire les descriptions des fiches dont
    `qa.py` signale un écart slug/titre, même quand l'écart paraît anodin.**
  - **Écarté : « Les Incontournables #5 » du 29/01 à Baraqueville** (concert rock/metal, Ultra Vomit) —
    la fiche dit « individuel tout public : de 28,8 € à 45,9 € », buvette et « dispositif de réduction des
    risques en milieu festif », et **ne porte aucune mention d'âge ni de jeune public**. L'`age_min` 13 et
    l'audience « ados » étaient une inférence d'agent. **Un prix d'entrée adulte et une absence totale de
    mention d'âge valent exclusion**, comme pour les concerts écartés par le croisement Kefesh.
  - **19 fiches sans `url`** : ce sont celles dont la seule page existante est la fiche d'agenda où
    l'information a été lue. `url` = `source` est la bonne réponse, `validate.py` exigeant le champ.
- **Croisement Kefesh (25/11)** : 129 fiches, **107 dans la fenêtre**, 57 jugées présentes (56 vraiment,
  **1 faux positif**), 50 manquantes dont **8 retenues → 12 entrées**, **40 écartées** (26 adultes
  établis — dont 8 ateliers dégustation Trinquons —, 5 soirées de bar, 3 ateliers des Escapades Créatives
  à « individuel adulte 45 €/30 € sans aucun âge », 3 rendez-vous d'un studio de pilates, 1 rencontre avec
  un photographe documentaire pris pour un auteur jeunesse, 1 programme-cadre départemental, 1 hors zone).
  **0 correction : les 4 écarts vérifiés à la source donnaient tous raison à notre base** (soirée pyjama
  UpZone à 18 h et non 19 h, RAF - Reims bien au 07/12 20 h 45, Red Star 02/01, Annecy 22/01).
  **Kefesh a eu raison seul** sur le stage d'escalade UpZone du 28/12 et sur la disco-roller.
  Nouveau faux positif de `same()` : **deux ateliers Aubéria différents du 23/12 à 14 h** ont été
  confondus par sa seconde branche (lieu + heure + ratio ≥ 0,35).
  **4 améliorations à apporter à `scripts/kefesh.py`** : (1) normaliser « **Vieussens** » en « Rodez »
  (Kefesh nomme ainsi la commune du stade Paul-Lignon, ce qui fait ressortir tous les matchs du RAF en
  « manquants » à chaque veille) ; (2) contrôler la commune dans `same()` ; (3) **durcir la seconde branche
  de `same()` de 0,35 à ~0,55** ; (4) ajouter un `--since` filtrant sur la fenêtre de veille plutôt que
  sur `today`, pour ne plus ressortir les 22 fiches postérieures à la fenêtre.
- **Zone** : nouvelle commune mesurée et **retenue : Camboulazet 17,1 km**. Confirmées en zone : Combelles
  2,5 ; Sainte-Radegonde-Mas Ruas 6,2 ; Souyri 7,9 ; Balsac 11,8 ; Montrozier-Gages 11,6 ; Trémouilles
  13,0 ; Pont-de-Salars 14,7 ; Valady 14,8-16,5 ; Clairvaux-La Garrigue 15,5 ; Marcillac 16,1 ;
  Bertholène-Le Clocher 16,7 ; Mayran 16,8 ; Bozouls-centre équestre 18,3 ; Salmiech 18,6 ; Arvieu 19,1 ;
  Laissac 20,0 (limite). **Refusées** : Mouret 20,8 ; **Nauviale 20,2-22,1** (deux mesures, hors zone dans
  les deux cas) ; Villefranche-de-Panat 31,0 ; Almont-les-Junies 35,3 ; Prades-Salars 23,2 (ateliers
  céramiques dès 6 ans, dommage) ; Escandolières 22,9 (mini-tournoi Mario Kart du Téléthon).
  **Arvieu (19,1 km) et Goutrens (19,2 km) restent dans le rayon à vol d'oiseau mais à ≈ 30 km par la
  route** : question toujours à arbitrer avec le propriétaire du projet.
- **Anomalies restées ouvertes** : heure du **quine gourmand d'Agen-d'Aveyron du 28/11** (fiche qui se
  contredit, 14 h dans le texte et 20 h 30 dans le champ, 0 deuxième source sur 12actu et alentoor) ;
  horaire de l'**après-midi jeux de société de Laissac du 09/12** (la même contradiction 14 h-16 h /
  14 h 30-17 h 30 sur les deux sources, seul le 05 65 69 60 56 peut trancher) ; **la visite dansée Nevelson
  du 18/02 a disparu de sa source** — la fiche Tourinsoft a été réécrite en « Conférence : l'art de
  l'assemblage… » et l'événement n'est plus ni dans l'agenda du musée, ni dans la billetterie, ni dans la
  recherche plein texte : **conservée avec `a-confirmer`, à supprimer si rien ne ressort la semaine
  prochaine** (05 65 73 82 60) ; **stade des 4 réceptions D3F du RAF** (le programme du week-end du club
  dit Stade de Vabre, la fiche Tourinsoft de la Ville dit Paul-Lignon) ; horaire de **Rodez AF 2 - Toulouse
  FC 2 du 07/03** ; `colinet-2026-a-l-amphitheatre-de-rodez_2027-01-07_rodez`, dont **aucune date de
  janvier n'apparaît sur `my.weezevent.com/colinet-2026`** (qui n'annonce que les 4 séances de novembre,
  toutes à guichet fermé) ; tarif enfant du **Festival Vive la Magie** (ticketmaster en 403, « 35 à 62 € »
  chez alentoor, deux séances confirmées le 20/01 à 15 h et 19 h) ; **Terra Memoria**, toujours non tranché
  (fiche groupes 2026 active chez tourisme-aveyron, « closed temporarily » sur WhichMuseum, site mort) —
  **seul le 05 65 44 69 27 peut répondre**.
- **À rechercher explicitement à la prochaine veille** : les **horaires des 5 déambulations des Enjoliveurs**
  (office de tourisme 05 65 75 76 77) ; les **dates des ateliers des musées Fenaille et Denys-Puech** du
  programme de Noël ; le **programme de vacances 11-17 ans de la Ville** et celui des **maisons de
  quartier** (API média) ; les **« Activités parents-enfants » de décembre** du centre social, toujours pas
  parues ; les **animations de Noël d'Aquavallon** ; les **4 marchés de Noël manquants** (Onet,
  Sainte-Radegonde, Marcillac, Baraqueville) ; les **ciné-goûters** du CGR et de Baraqueville ; le
  **tarif du stage d'escalade UpZone** du 28-31/12 (non publié, 06 86 40 93 97) ; le **calendrier de Rodez
  Basket** et les **heures des N3F du ROC**, par téléphone uniquement. **Les stages des vacances d'hiver
  sont attendus vers le 16/01 : ne pas les chercher avant la veille du 13 ou du 20 janvier.**
- **Déjà repérés pour la fenêtre suivante (après le 17/03/2027)** : « Marguerite » à l'Athyrium 18/03,
  « N.Ormes » (cirque) 19/03, Rodez Rugby - Figeac 21/03, OCF 20/03, « Le journal de Maïa » 23/03,
  « Fin, fin et fin » à La Baleine 25/03, « Nouveaux voisins » 26/03 (séance scolaire à écarter),
  ROC N1M 03/04 et 02/05, Rodez Rugby - Verne Vergt 11/04, expo « Los Almanos » aux Capucines jusqu'au
  22/04, exposition Dropy au Denys-Puech jusqu'au 30/05, Stefan Rinck au Fenaille jusqu'au 11/04.

### Veille du 02/12/2026

- **La leçon de la semaine : les trois agendas Diffusio des musées de Rodez agglomération n'avaient
  jamais été dépouillés, et ils contenaient à eux seuls 27 fiches jeune public.**
  `musee-denys-puech.rodezagglo.fr/agenda/` (14 fiches), `musee-fenaille.rodezagglo.fr/agenda/`
  (14 fiches) et `musee-soulages-rodez.fr/fr/agenda/` (9 fiches) **n'ont pas de pagination réelle**
  (`?id1[currentPage]=2` sert une coquille vide, md5 identique à la page 3) : tout est sur la page 1,
  liens détail en `/fiche/agenda/<slug>_TFO…/`. **Quatre agents indépendants (A, B, E, G) les ont
  trouvés la même semaine**, ce qui dit assez qu'ils manquaient. À inscrire comme **passage obligatoire**
  de la routine, au même rang que l'API média de la Ville. Compléter avec **`rodez.tickeasy.com`**
  (lisible **en curl**, 403 en WebFetch) : c'est la seule source qui donne le **tarif et la tranche
  d'âge exacte** des ateliers jeune public des trois musées (5-7 ans 2,50 €, dès 8 ans et dès 12 ans 5 €).
  `billetterie.rodez-tourisme.fr` n'a que 2 produits et **n'ouvre les ateliers de Noël que le 8 décembre**.
- **Les ateliers des musées « sans date » du programme de Noël : trouvés, et ils étaient en page 5-6 de
  l'agenda de la Ville.** 12 fiches Tourinsoft créées le **17/11**, liées depuis **aucune page musée**,
  noyées dans `ville-rodez.fr/agenda/?id1[currentPage]=5` et `=6`. Plus la fiche **« Mes vacances de Noël
  au musée Soulages » créée le 30/11**, qui porte tout le programme jeune public daté. **La lacune du
  23/12 au 02/01, ouverte depuis 3 veilles, est comblée.** ⚠️ **Chaque atelier du Fenaille existe en deux
  versions** — « à 4 mains (4-6 ans) » 11 h-12 h 15 à 3 € **et** « pour tous (7-99 ans) » 14 h-16 h à 5 € —
  donc **deux fiches à chaque fois** ; et la fiche « sculpture » porte **deux dates sur une seule fiche
  Tourinsoft** (23 et 29/12), donc une entrée par date.
- **Deux séries mensuelles gratuites repérées, que Kefesh ne signale pas correctement** : au Denys-Puech,
  chaque **1er dimanche du mois** comporte **deux** rendez-vous (atelier en continu 14 h-17 h **et** visite
  guidée de l'expo Dropy 16 h-17 h) ; au Fenaille s'ajoute une **visite participative Rinck 14 h 30**.
  Déjà publiées jusqu'en mai. C'est le seul vrai contenu neuf de février-mars.
- **Patinoire d'Onet : trouvée après 3 veilles, et sur une seule page au monde.**
  `onet-le-chateau.fr/evenements/patinoire-2/` — patinoire **synthétique**, 16/12 14 h-18 h puis **tous les
  jours du 19 au 31/12 de 14 h à 18 h** (16 h 30 les 24 et 31), **2 €** patins compris, gants obligatoires.
  Absente des 190 fiches de l'agglo, des 562 fiches départementales **et** de la presse. **Morale : pour
  Onet, la page `/evenements/<slug>/` existe parfois sans être dans la liste `/evenements/page/N/`.**
- **`merge.py` : 50 pertes et 8 écrasements sur place, le pire bilan depuis le début.** Sur 349 entrées de
  collecte, la fusion a rendu 554 fiches là où 491 au minimum devaient survivre.
  - **Les 8 écrasements sur place sont le danger réel** et aucun contrôle par créneau ne les voit : un `id`
    conservé dont le **contenu** a été remplacé par celui d'une autre fiche. **Le contrôle qui les attrape
    est de comparer, pour chaque `id` présent avant ET après, la similarité des deux `title` : en dessous
    de 0,9, la fiche a été écrasée.** Les 8 cas : `telethon-de-luc-marche-et-velo` (contenu du feu
    d'artifice, **2e semaine de suite**), `marche-de-noel-de-bertholene` (contenu de Pont-de-Salars,
    **6e semaine de suite**), `lancement-de-la-projection-feerique…`, `match-roc-handball-muret-hbc-n3f`
    (contenu du N1M Montpellier), `stage-mjc-escalade-5-7-ans` (contenu de corps-voix-chant) et
    **les 3 fiches `rugby-federale-b-*`** (contenu de la Fédérale 2 de 15 h 15). La réparation est
    mécanique : `ev[i] = avant[id]`, puis réappliquer les corrections de la semaine par-dessus.
  - **Classes de pertes, toutes déjà décrites, toutes revenues** : deux séances du même atelier
    (soda Aubéria 10 h 30/17 h, peinture céramique 14 h/17 h, broderie 10 h 30/14 h, Tourne fête 17 h/18 h
    et 9 h 30/10 h 45, Vive la Magie 15 h/19 h — **4e semaine**, Chante avec le Père Noël matin/après-midi) ;
    stages du même intitulé à deux tranches d'âge (escalade MJC 5-7 / 8-9 / dès 10, UpZone 4-6 / 7-9 /
    10-12 / 13-16, cirque, dessin, théâtre) ; **« Le Trésor des Corsaires » 15 h et 18 h, les 4 dates
    avalées** (identique au 25/11) ; **volley masculin et féminin du même jour au gymnase Frugère
    (4e semaine)** ; **Fédérale 2 (15 h 15) et Fédérale B (13 h 30) du même jour au stade Paul-Lignon
    (2e semaine)**.
  - **Le contrôle « groupes par date + commune, titres regroupés à ≥ 0,75 » recommandé le 25/11 est bien
    plus lisible que `qa.py --inputs`**, mais il faut le compléter par **la liste brute des `id` disparus
    filtrée sur `(end_date ou date) >= hier`** : c'est elle qui donne les 50 pertes en une page. Le script
    est dans le scratchpad (`pertes.py`) ; **il mériterait d'entrer dans `scripts/`.**
  - **Et toujours : `merge.py` garde ce qui finit « après hier ».** 5 fiches terminées le 01/12 ont passé la
    fenêtre et ont dû être retirées à la main (3e semaine de suite).
- **Croisement Kefesh (02/12)** : 111 fiches dans la fenêtre, 61 appariées, **50 manquantes dont 6 retenues
  → 8 entrées**, 44 écartées (**26 adultes** dont 8 ateliers dégustation Trinquons, 4 conférences, 10 soirées
  de bar, 2 cabaret, 2 humour ; **20 déjà en base sous un autre titre** ; 1 hors zone ; 1 sans public jeune).
  **0 correction retenue sur la foi de Kefesh : les 7 écarts examinés donnent tous raison à la base.**
  Kefesh a eu raison seul sur « Ramène ta fraise » et sur les 6 fiches de musée.
  - **Les 4 correctifs appliqués à `scripts/kefesh.py` fonctionnent** (alias Vieussens → Rodez : les matchs
    du RAF ne ressortent plus en « manquants » ; contrôle de commune ; seconde branche de `same()` durcie
    à 0,55 ; `--since`/`--until` sur la fenêtre). **Reste un défaut à corriger** : `same()` **n'exige pas
    l'égalité des dates** sur la première branche, si bien que les **séries mensuelles homonymes** sont
    comptées « appariées » à tort (3 cas : visites Dropy du 07/02, du 07/03 et visite Saint-Valentin
    appariées à celle du 06/12). Correctif : n'apparier sur le titre que si la date est identique, ou si
    elle tombe dans `[date, end_date]` **et** que `days_of_week` est compatible.
  - ⚠️ **`age_min: 1 / age_max: 15` est la valeur PAR DÉFAUT de Kefesh** quand la fiche ne dit rien :
    elle ne qualifie jamais une fiche de jeune public (cas « Cyclistes, brillez ! », visite Saint-Valentin
    « dessins coquins », conférences, matchs). **Et le champ `time` de Kefesh contredit régulièrement son
    propre descriptif** (rugby : `15:00` dans le champ, « match à 15h15 » dans le texte) : préférer le texte.
  - **Kefesh est fiable sur la commune**, contrairement à `alentoor.fr` : il situe lui-même « La Mère Noël
    est une rockeuse » à « Le Club à **Millau**! ». Le garde-fou de 2 semaines est levé : l'API
    `leclubrodez.com/wp-json/wp/v2/etn` donne **salle René Rieux, 6 rue Paul Bonhomme, Millau** — les fiches
    Tourinsoft et alentoor affichaient l'adresse du **siège** du Club à Rodez alors que leurs coordonnées
    GPS pointaient déjà sur Millau.
- **Alerte méthode majeure : la pagination de `tourisme-aveyron.com` plafonne à ~34-35 pages / ~435 slugs,
  quelle que soit la fenêtre demandée.** Avec `ReactWay[d]=~2026-12-02~2027-03-24` **on ne dépasse pas le
  11 décembre** : janvier à mars sont purement invisibles. **Il faut découper la fenêtre en sous-périodes**
  (6 tranches cette semaine). Sans ça, la moitié de la fenêtre n'est jamais balayée — et cela explique
  probablement une partie des angles morts de février-mars des veilles précédentes.
- **Sources nouvellement utiles**
  - **`olemps.fr/agenda/?id1[currentPage]=N`** : agrégateur Tourinsoft **géolocalisé**, 233 résultats sur
    10 pages jusqu'en octobre 2027, avec distances et catégories. **Seule source** où figuraient
    « Le journal de Maïa » et l'expo « Le Chant de l'encre ».
  - **`zamcreatif.fr/ateliers?format=json-pretty`** (API Squarespace) : 24 produits avec **titre, prix au
    centime et descriptif**, à recouper avec les blocs JS `var D={…}` (dates) et `var E={…}` (début/fin ISO
    + intervenante) en bas de page. **21 ateliers de janvier à mars 2027, invisibles dans le HTML rendu :
    la seule source non vide de la moitié neuve de la fenêtre.** Les URL `/ateliers/<slug>` répondent 404.
  - **`ecole-de-danse.fr`** (école Camille Vigier / AmalgamA, Rodez) : **embarque le flux Instagram avec les
    légendes complètes dans l'attribut `alt` des images** — c'est là, et nulle part ailleurs, qu'étaient la
    date, l'horaire et le tarif de « Ramène ta fraise ». **Et l'organisateur avait corrigé 14 h → 15 h six
    jours avant Kefesh** : lire le post le plus récent, pas le premier.
  - **Les arrêtés municipaux de l'API média de `ville-rodez.fr` sont une source d'événements**, pas
    seulement de vérification : `AG-2026-0859` a donné les horaires de la fête du Gym Club (14 h-23 h 30),
    un autre le plateau de roller derby du 13/12, et `AG 2026-0874` **toutes** les dates de Ligue 2 2027
    (3e source concordante). 78 des 85 fichiers déposés depuis le 20/11 sont des arrêtés : les lire.
  - **`rodezaveyronfootball.com/post-sitemap3.xml`** contourne le `wp-json` en 401.
    **`ffvbbeach.org/ffvbapp/resu/vbspo_calendrier_export.php?saison=2026/2027&codent=LILR&calend=COMPLET`**
    = CSV de toute la ligue (1 955 lignes) : **lève définitivement la confusion volley masculin/féminin**
    et a prouvé que la R1 féminine du 09/01 était un déplacement. **`foot-direct.com`** a corrigé **4 dates
    ET 4 horaires** de l'OCF. `action12.net/event/<slug>` pour les courses. `rochandball.com/billetterie-…`
    porte les 9 réceptions N1M et les tarifs en clair dans son JavaScript.
  - **`centrepresseaveyron.fr/recherche` remarche et rend les articles du jour** (le REX du 25/11 la disait
    limitée aux archives 2024-2025) ; les **pages de commune `/aveyron/<commune>/`** sont encore meilleures.
    **Pour le Téléthon, la presse du lundi-mardi reste la seule source** : 5 communes nouvelles cette
    semaine (Calmont, Onet-Village, Camboulazet, Olemps reprécisé, Druelle-Balsac).
  - **`pontdesalars.fr/agenda/<slug>/` exige le slash final** (sinon 301 non suivi) : 72 fiches lues sans
    un échec. **`12actu.com/agenda/<slug>` passe désormais en WebFetch** (pages de détail seulement).
    **`staderodez.athle.fr` n'est plus bloqué.** **`rugbyamateur.fr` : 403 en curl, 200 en WebFetch.**
- **Sources nouvellement bloquées ou dégradées**
  - **`pdfminer.six` n'est PAS installable dans cet environnement** (le REX du 30/09 le recommande à tort,
    et trois agents l'ont constaté). **Utiliser `pdftotext -layout`**, et `pdftoppm -r 110 -png` + l'outil
    **Read** pour les PDF vectorisés en images et les arrêtés scannés. **Corriger la section « PDF » plus haut.**
  - **`rodez.tickeasy.com` : 403 en WebFetch, 200 en curl** — exactement l'inverse de `rugbyamateur.fr`.
    Quand une source refuse un outil, **essayer systématiquement l'autre** avant de la déclarer morte.
  - **`oazis.app` mélange des communes de la Mayenne** (Évron, Montsûrs, Vaiges, Bais) : filtrer sur la commune.
  - Les deux fiches Tourinsoft « Activités parents-enfants » du Centre social de Rodez sont passées en
    **410 Gone** (et 404 sur les relais) après la dernière séance de novembre — mais **le programme de
    décembre existait**, dans des fiches **réécrites le 25/11** : chercher la fiche réécrite, pas l'ancienne.
  - Nouveaux blocages : `velocite-rodez.fr` et ses 2 variantes (sans DNS), `eveniums-concept.com`
    (certificat TLS invalide), `luclaprimaube.fr` (502), `auberia.fr/products.json` (404 : pas une boutique
    Shopify, passer par `/ateliers` + ses 17 sous-rubriques), `musees.aveyron.fr` (100 % JS → Montrozier et
    Terra Memoria non couverts), `unidivers.fr/rodez` (plus d'agenda), `mjcllp.fr` (export Wix, 0 donnée).
    **`onet-le-chateau.fr/evenements/` ne fait plus que 5 pages / 58 fiches** (pas 9) et **la pagination
    glisse d'une page à chaque quinzaine : ne jamais mettre une URL `page/N/` en `source`.**
- **Absences établies avec chiffres (ne pas re-chercher avant la date indiquée)**
  - **Les 4 marchés de Noël manquants n'existent pas.** Onet-le-Château, Sainte-Radegonde,
    Marcillac-Vallon et Baraqueville, établis absents sur **4 sources indépendantes** : 58 fiches d'Onet,
    **562 fiches** de tourisme-aveyron (02→20/12, 36 pages), ~190 fiches de l'agglo, ~130 résultats de
    presse. **Dossier clos — sauf que Marcillac en avait bien un**, trouvé par la presse : **samedi 12/12,
    10 h-18 h, sous les platanes du tour de ville**, avec 9 fiches à la clé (jeux + réalité virtuelle,
    2 séances de Furoshiki, couture, calèche du Père Noël, concert à Saint-Martial, son et lumière).
    **Morale : « absent des agendas » ne veut pas dire « inexistant » ; seule la presse locale le dit.**
  - **Horaires des 5 déambulations des Enjoliveurs : absence définitive, 4e veille.** Absents du programme
    PDF, des 12 pages de l'agenda Ville (~160 fiches, 0 fiche déambulation), de l'agglo, des 562 fiches
    départementales, des 300 fichiers de l'API média, **de l'arrêté AG 2026-0869 lu page à page en image**
    (il ne cite les 5 dates que pour neutraliser 5 places de stationnement) et de 43 résultats de presse.
    La presse du 01/12 ne donne que les dates (12, 13, 19, 20, 22/12). **Ne plus y consacrer de temps :
    seul le 05 65 75 76 77 peut répondre.** `time: null` + `a-confirmer`.
  - **Pas de patinoire, de grande roue, de petit train ni de fête foraine à Rodez : désormais sourcé par
    une citation du maire** (Centre Presse, 01/12 : « la grande roue, la patinoire et le petit train » non
    renouvelées, « il a fallu faire des choix »). La cascade bleue sur la cathédrale non reconduite. Clos.
  - **Aucun cirque de passage** de décembre à mars (20 résultats de presse + 871 fiches départementales).
  - **Ciné-goûters du CGR : 9e veille sans rien** (6 rubriques « Évènements », 5 avant-premières, 23 films).
    **Le cinéma municipal de Baraqueville et Goutrens restent les seules pistes de ce format.**
  - **Basket : 9e échec.** Le site du club est joignable mais **figé à août 2025**, 0 calendrier 2026-27,
    980 résultats de presse dépouillés, tous les domaines FFBB morts ou en 403.
    **Heures des N3F du ROC : 11e échec** (`api-dofa.ffhandball.fr` en 502). **Les deux demandent un appel :
    06 65 12 73 30 pour le basket. Ne plus y consacrer de passe web.**
  - **Programme de vacances 11-17 ans de la Ville et programmes des maisons de quartier : toujours rien.**
    **400 fichiers** de l'API média dépouillés un par un (19/10 → 01/12) : 0 `2026_VACnoel*`, 0 successeur
    de `2026_MERC12-17ans_NovDec.pdf`, 0 programme d'hiver. `2026_NOELprogramme.pdf` **re-déposé le 01/12
    est identique** à celui du 23/11. Seul `2026_GourganDEC-PROG.pdf` (30/11) est paru — **déposé dans
    `uploads/2026/09/`, pas `2026/11/` : ne jamais se fier au mois du chemin.** Saint-Éloi et les
    Trois-Cités : **32 motifs d'URL testés, 32 × 404.**
  - **Vacances d'hiver (06→22/02) : le robinet reste fermé, confirmé sur 10 sources.** 44 billetteries
    Mapado inchangées (34 codes JPS2, **0 postérieur**), Aubéria 30 ateliers dont le dernier le 30/12,
    Patio 0 après le 24/12, Escapades Créatives 0 après le 18/12, 69 pages d'agendas pour **5 fiches**
    seulement entre le 06 et le 22/02, 0 porte ouverte ni séance d'essai sportive (62 résultats de presse,
    270 fiches), 0 tournoi jeunes hors Coupe Zone Nord minimes du 10/01. **`mjcrodez.fr/stages-vacances`
    annonce « environ trois semaines avant » : reprendre à la veille du 13 ou du 20 janvier, pas avant.**
  - **Aquavallon : 0 animation de Noël, 0 nocturne, 0 stage** (les deux pages du pôle aquatique relues
    intégralement). Bébés nageurs (« tous les samedis 9 h-12 h hors vidange ») et session Aquanat
    30/11/2026 → 20/03/2027 reconfirmés. ⚠️ **mais aucune de ces deux `end_date` n'est publiée nulle part** :
    ce sont des conventions de veille, à assumer comme telles.
  - **Onet-le-Château : 0 événement jeune public entre janvier et mars 2027** sur 58 fiches (le premier est
    EGO le cachalot, 09/06). **Carnavals 2027 : un seul publié**, Luc-la-Primaube 13/03 15 h ; **aucun
    carnaval de Mardi gras (16/02/2027)**, celui de Rodez n'ayant son arrêté qu'en février. **0 galette des
    rois, 0 Chandeleur, 0 bourse aux jouets nouvelle** sur 309 fiches de janvier-mars.
  - **Ados 11-15 : 0 e-sport, 0 escape game, 0 atelier vidéo/podcast/radio, 0 programme d'espace jeunes**
    à Olemps, Sébazac, Le Monastère et Baraqueville. La tranche reste la plus pauvre de la base (50 fiches).
- **Arbitrages et corrections de fond**
  - **La « visite dansée » Nevelson du 18/02 est supprimée**, sur le constat concordant de **3 agents** :
    fiche Tourinsoft réécrite en « Conférence : l'art de l'assemblage », absente de l'agenda du musée
    (9 fiches), de la billetterie tickeasy (9 produits), des 12 pages de ville-rodez.fr, des 21 pages de
    rodez-tourisme et des 22 pages de tourisme-aveyron. ⚠️ **Piège notable : une WebSearch sur « visite
    dansée Nevelson » renvoie un résumé AFFIRMATIF** (« le 18 février 2027, trois représentations, Ashley
    Chen ») en recyclant l'ancien titre de la fiche et un dossier de presse du Centre Pompidou-Metz.
    **Ne jamais confirmer un événement sur le résumé d'une WebSearch sans ouvrir la page.**
  - **Désaccord entre agents sur « Colinet » du 07/01, tranché en conservant la fiche avec `a-confirmer`.**
    Un agent concluait à la suppression (la programmation officielle de l'Amphithéâtre, 12 spectacles
    jusqu'en octobre 2027, ne la comporte pas ; Weezevent ne vend que les 4 dates de novembre), un autre
    à la conservation (`rodez-tourisme.fr` l'annonce encore « sous réserve de confirmation »).
    **Règle retenue : on ne supprime pas une fiche qu'une page officielle vivante annonce encore ; on la
    garde avec `a-confirmer` et on écrit la contradiction dans la `description`.** À revoir la semaine
    prochaine. Son adresse était fausse (route de Moyrazès → **17 bd du 122e R.I.**).
  - **Le stade des réceptions D3F du RAF reste non tranché** : le programme du week-end du club (23/10) dit
    **Stade de Vabre**, les 5 fiches Tourinsoft de la Ville disent **Paul-Lignon** avec horaires, et aucun
    « programme du week-end » postérieur au 25/10 n'est publié. Paul-Lignon conservé + `a-confirmer`.
    **Relire `rodezaveyronfootball.com/2026/12/le-programme-du-week-end-16/` (puis -17, -18…) le vendredi
    précédant chaque réception.**
  - **Anomalie du 07/03 tranchée** : Rodez AF 2 - Toulouse FC 2 **à 15 h est correct**. Les réceptions de la
    réserve sont à **14 h 30 de novembre à février** puis **repassent à 15 h à partir de mars** — le
    calendrier D3F suit exactement la même bascule. Ce n'est pas une erreur, c'est un changement de saison.
  - **La disco-roller du Téléthon reste au 05/12**, malgré un agent proposant le 12/12 sur la foi du
    descriptif du club : l'arrêté **AG 2026-0835**, le programme municipal de Noël **et** Kefesh disent tous
    le 05/12. **Rappel du 25/11 confirmé : quand une fiche se contredit, l'arrêté municipal tranche.**
  - **4 descriptions contaminées** rattrapées par la re-vérification (peinture céramique 14 h, qui décrivait
    une descente en rappel de l'hôtel de ville ; broderie du matin, qui recopiait la séance de 14 h ;
    atelier Boules de Noël du Denys-Puech, qui décrivait la visite guidée ; Fédérale 2 du 21/02, qui
    décrivait la Fédérale B). **Toutes sur des fiches jumelles** — c'est la signature constante.
  - **20 descriptions de stages MJC affirmaient trois choses fausses** (« le tarif n'est pas encore
    affiché », « la réservation ne se fait pas en ligne », « aucun flyer n'est publié ») : le flyer existe
    depuis le 10/11, le tarif est 12 € + adhésion, et **les inscriptions en ligne sont ouvertes depuis le
    24/11 13 h 30**. Réécrites en bloc. **Leçon : une description qui affirme une absence se périme ;
    préférer « au <date>, … » ou ne rien affirmer.**
  - **Zone** : **Sévérac-l'Église est à 22,0 km et donc HORS ZONE**, alors que la commune fusionnée
    `Laissac-Séverac-l'Église` est listée en zone à 20,0 km — cette distance est celle du **bourg de
    Laissac**. Le Laissac Biathlon Trail du 17/01 part de la salle des fêtes de Sévérac-l'Église : écarté.
    **Pour une commune fusionnée, mesurer le village où l'événement a lieu, pas le chef-lieu.**
  - **218 fiches sur 592 portent `a-confirmer`** (37 %), en grande partie les horaires non publiés des
    visites Famille du musée Soulages, des déambulations et des réceptions D3F. **C'est honnête mais élevé :
    il faudrait que l'application distingue visuellement ces fiches** (anomalie à corriger côté app).
- **Anomalies restées ouvertes** : horaires des **visites Famille et Express du musée Soulages** des 24, 29,
  30 et 31/12 (publiés nulle part, et la fiche agenda dit « 7-14 ans, 1 h » quand la billetterie dit
  « 6-12 ans, 45 min » — 05 65 73 82 60) ; **tarif du stage d'escalade UpZone du 28-31/12** (06 86 40 93 97,
  `upzone360.fr` sans DNS) ; horaire de l'**après-midi jeux de société de Laissac du 09/12** (la
  contradiction est **interne à une seule fiche Tourinsoft `TFO496840475075`** — descriptif 14 h-16 h,
  champ 14 h 30-17 h 30 — les deux « sources » n'en sont qu'une ; 14 h-16 h retenu, 05 65 69 60 56) ;
  **date de la Détox du Causse du 03/01** (page athle.fr en 404, finishers n'annonce que « début janvier ») ;
  **fin d'exploitation du manège de la place du Bourg** (programme « jusqu'au 24/12 » vs arrêté AG-2026-0831
  « jusqu'au 03/01 ») ; **Terra Memoria tranché** : ouvert **uniquement aux groupes sur demande** auprès de
  l'office Terres d'Aveyron (forfait 200 €), donc **à ne pas proposer aux familles**.
- **Déjà repérés pour la fenêtre suivante (après le 24/03/2027)** : « Fin, fin et fin » à La Baleine 25/03,
  « Nouveaux voisins » 26/03 (scolaire, à écarter), « Pâques buissonnières » 25/03 et « Coupelle à trésors »
  27/03 chez ZAM, ROC N1M 03/04 et 02/05, Rodez Rugby - Verne Vergt 11/04, « L'homme canon » au Théâtre des
  2 Points 27/04, expo « Los Almanos » aux Capucines jusqu'au 22/04, Dropy au Denys-Puech jusqu'au 30/05,
  visites du 1er dimanche d'avril (04/04) et de mai (02/05) au Denys-Puech, séjour 14-17 ans de la Ville aux
  vacances d'avril. ⚠️ **le musée Fenaille ferme du 30/03 au 10/07/2027** pour travaux.

### Veille du 09/12/2026

- **La leçon de la semaine : une « absence établie sur 4 sources » peut être fausse, et deux agents sur le
  même sujet peuvent conclure l'inverse l'un de l'autre.** Le **marché de Noël de Baraqueville du 12/12**
  avait été déclaré inexistant le 18/11 **et** le 02/12 (58 fiches d'Onet, 562 fiches départementales,
  190 fiches d'agglo, 130 résultats de presse) ; l'agent C a reconduit cette conclusion cette semaine en
  interrogeant `baraqueville.fr/wp-json/wp/v2/agenda?per_page=100`, l'agent E l'a contredite. Vérification
  de l'orchestrateur : **il existe bel et bien**, et il est sur l'agenda officiel, mais seulement via
  `https://www.baraqueville.fr/activites/evenements/?jsf=jet-engine:grid-event&pagenum=N`
  (`curl -g`, 2 pages) — **l'endpoint `wp-json/wp/v2/agenda` ne rend pas tout**. ⚠️ **Règle à appliquer :
  une absence n'est établie que si l'URL interrogée est celle que le site utilise lui-même pour paginer ;
  et quand deux agents se contredisent, trancher soi-même sur la source, jamais à la majorité.**
- **Le cinéma municipal « Le Fauteuil Rouge » de Baraqueville clôt la chasse de 10 veilles au ciné-goûter.**
  `https://www.baraqueville.fr/cinema/` publie la programmation séance par séance avec les mentions
  « ciné-goûter » : **« L'île des souvenirs » le 09/12 à 14 h 30, 5 € petits et grands**, puis Le Noël
  d'Ernest et Célestine (16, 19, 23/12), Billie à la croisée des mondes (26, 27, 30/12), Scrooge (12/12),
  Gabin (02/01). Deux agents l'ont trouvé indépendamment. ⚠️ **ses slugs sont recyclés** : la fiche du
  ciné-goûter vit sous `/cinema/cine-gouter-le-monde-a-lenvers/`. Programmation publiée jusqu'au 03/01.
  **À repasser chaque semaine — c'est désormais LA source de ce format**, le CGR Rodez n'en ayant toujours
  aucun (10e veille, 3 routes Allociné relues).
- **Le programme 12-17 ans des vacances de la Ville, introuvable depuis 6 veilles, est trouvé — et son nom
  de fichier ne ressemble pas aux précédents.** `uploads/2026/12/2026-vacdecembre.jpg`, déposé le **07/12**,
  lié depuis `/quotidien/enfance-jeunesse/jeunesse/activites-extra-scolaires/` : 8 journées (21→24 et
  28→31/12), curling, patinoires de Castres et de Toulouse, raquettes à Laguiole, fromagerie Jeune Montagne,
  futsal, bowling. Inscriptions `animrodez@gmail.com`, 05 65 75 67 73, **tarif non publié**.
  **À noter : chercher aussi les JPG `*vac*` et `*decembre*`, pas seulement les PDF `2026_VAC*` / `2026_MERC*`.**
- **`merge.py` : 94 pertes, 11 écrasements sur place, 9 doublons d'id.** Le bilan est désormais prévisible
  et la réparation mécanique. **Deux scripts à utiliser tels quels, dans cet ordre :**
  1. **`python3 scripts/pertes.py --before <avant.json> --from <début> --inputs <fichiers d'agents> data/events.json`**
     (**nouveau, ajouté au dépôt cette semaine** — il remplace la demi-douzaine de contrôles ad hoc des REX
     précédents). Ses six blocs : `IDS DISPARUS` (chaque ligne doit être une suppression voulue),
     `IDS ECRASES` (titre avant/après < 0,90 : la fiche a été remplacée par une voisine),
     `COMMUNE DE L'ID != city` et `SLUG DE L'ID != title` (signatures d'une fusion ratée),
     `CRENEAUX AVALES`, `DOUBLONS DE PLAGE`, `FINIT AVANT LA FENETRE`.
  2. une passe de réparation : `ev[i] = agents[id] or avant[id]` pour les écrasés, puis restauration de
     tous les `id` perdus encore à venir, puis **relecture à la main** de la liste des disparus.
  **Les blocs `CRENEAUX AVALES` et `IDS ECRASES` produisent beaucoup de faux positifs** quand deux agents
  émettent le même événement avec un `age_min` ou un titre légèrement différents : les lire, pas les appliquer.
- **Nouveau motif de perte, le plus coûteux cette semaine : deux agents qui trouvent le même événement
  l'émettent sous deux `id` différents, et `merge.py` n'en rapproche aucun.** 9 paires cette fois
  (stand des APE Monteil-Cambon, Nuit des Icares, cinéma de Noël de Clairvaux, deux journées 12-17 ans,
  stage de danse orientale de Baraqueville, vide-grenier de Gages, « Nouveaux voisins » et le théâtre enfants
  de la MJC du 28/12, dont l'`id` tronqué `…-couronne-de-porte-en-macrame-d` portait le contenu du théâtre).
  **Contrôle qui les attrape : le bloc `DOUBLONS DE PLAGE` de `pertes.py`.** Méthode de résolution :
  remplir les champs vides du gardé depuis le jeté, fusionner les `secondary_sources`, puis supprimer.
  **Garder l'`id` déjà présent dans `avant.json` quand il y en a un.**
- **Corollaire pour le briefing des agents** : leur demander de **reprendre l'`id` exact de la base** quand
  ils re-trouvent un événement déjà présent. L'agent D avait refait l'`id` de la séance de 14 h des
  marque-places ; l'orchestrateur l'a rendu à la main avant la fusion.
- **`merge.py` a de nouveau écrasé 81 `source_checked`** (76 le 18/11, 132 le 11/11). L'étape 7 reste obligatoire.
  **131 champs** ont dû être réappliqués après fusion, et **136 désaccords entre agents** laissés à la base.
- **Arbitrages tranchés cette semaine**
  - **Détox du Causse (03/01) : la fiche FFA tranche contre un agent.** `athle.fr/competitions/detox-du-causse/356954`
    (la nouvelle URL ; l'ancien identifiant numérique long est en 404) liste **exactement trois épreuves** :
    Cardabelle 5 km à 5 €, Détox du causse 18 km **à 10 h** à 15 €, Drainante du causse 12 km **à 10 h 30**
    à 10 €. Le « 8 parcours à partir de 8 h 30 » proposé par l'agent sport est faux. **Retenu : 10 h.**
    La Cardabelle est en revanche bien **« la course des jeunes, dès 14 ans »**.
  - **Rugby Rodez - GS Figeac du 21/03 : la fusion du 02/12 avait avalé la Fédérale 2.** L'`id`
    `rugby-federale-2-rodez-gs-figeac` portait le titre et l'horaire de la **Fédérale B** et le match de
    l'équipe première manquait. Les deux sont maintenant en base (**Fédérale B 12 h 30, Fédérale 2 14 h 15**),
    l'`id` mensonger renommé en `rugby-federale-b-…` (il n'avait qu'une semaine). ⚠️ **le 21/03 porte trois
    rencontres au stade Paul-Lignon** (F2 14 h 15, FB 12 h 30, D3F foot 15 h) : à reconfirmer au 05 65 68 54 52.
  - **`onet-le-chateau.fr/evenements` NE fait PAS foi pour le jour d'un match**, contrairement au REX du
    04/11 : il décale les 5 réceptions de l'OCF d'un jour (samedi au lieu de dimanche). Centre Presse du
    06/12, footmercato et foot-direct concordent sur le **dimanche**. La base était juste.
  - **Opéra « Cosi fan tutte » du 23/02 supprimé** : 19 h 45 en VOST, ≈ 3 h, fin vers 23 h → au-delà du
    plafond de ~22 h 30 retenu le 04/11, comme « Le Crépuscule des dieux ».
  - **« Des trésors plein ma poche » (10/12) supprimé** : la grille réelle des séances du CGR
    (`allocine.fr/_/showtimes/theater-W1200/d-<date>/p-N/`, relue jour par jour du 09 au 16/12) n'en porte
    aucune séance. **Cette route `/_/showtimes/` est la seule qui donne la grille réelle du CGR** : la page
    `/prochainement/` annonce des titres qui ne sont jamais programmés.
  - **Doublons de série du musée Denys-Puech** : `1er-dimanche-de-mars-visite-de-l-expo-dropy` et
    `visite-de-l-exposition-dropy-…-7-mars` étaient le même rendez-vous ; la série porte désormais
    uniformément le second schéma (`visite-de-l-exposition-dropy-un-trait-de-caractere-<jour>`), l'atelier
    du même dimanche gardant `1er-dimanche-de-<mois>-…`.
  - **Laissac Biathlon Trail du 17/01 : définitivement hors zone.** Deux agents indépendants : 12actu et
    alentoor l'annoncent à « Laissac-Sévérac l'Église, avenue de la Plaine », mais Nominatim place cette
    avenue à **Sévérac-l'Église (22,0 km)** et `action12.net` écrit « revient à Sévérac l'Église ».
    **athle.fr l'étiquette à tort « Laissac ».** À refuser chaque semaine.
  - **« Le journal de Maïa » (23/03) écarté** : 12actu et alentoor le donnent public, `mjcrodez.fr` écrit
    « uniquement en séances scolaires ». **« Nouveaux voisins, nouveaux amis » (26/03, 20 h 30, dès 7 ans)
    est en revanche bien public** — la note du 02/12 qui le classait scolaire était fausse.
  - **Marché de Noël de Pont-de-Salars** : fin **17 h 30** et arrivée du Père Noël en traîneau à 15 h avec
    mère Noël, lutins et alpagas (Centre Presse du 08/12, plus frais que la fiche Tourinsoft).
  - **« Noël Solidaire » de Rodez** : la plage 05→26/12 était fausse, la fiche officielle du 08/12 donne
    **12, 16, 21-23 et 26/12**. Plage ramenée au 12→26/12.
  - **Prix de la « Journée des enfants » d'Aubéria du 23/12 : 10 €, pas 15 €** (créneaux de 30 min, contre
    18 € pour les créneaux d'1 h du 16/12). Kefesh annonçait « 14 h, 15 € » : **faux sur les deux valeurs.**
  - **4 descriptions contaminées** rattrapées, dont `keskili-le-tout-petit-histoires-0-3-ans_2026-12-19`,
    qui décrivait « Onlikoinou » 3-6 ans à 11 h 30 alors que ses champs disent 0-3 ans à 10 h 30 — les deux
    séances se suivent le même matin à la même médiathèque, signature habituelle du piège.
  - **Adresse de « Chez Cécile & Aimé » harmonisée** (2 boulevard Flaugergues, 44.3483227 / 2.577385) :
    deux variantes de `venue` et deux couples de coordonnées coexistaient. Idem **rue Louis-Dausse**
    (44.3596 / 2.57287 retenu, contre 44.3481 / 2.5676 sur les fiches « mercredis 12-17 ans »).
- **Sources nouvellement utiles**
  - **`baraqueville.fr/activites/evenements/?jsf=jet-engine:grid-event&pagenum=N`** (curl `-g`) : l'agenda
    officiel complet, avec horaires et tarifs en clair. **Plus fiable que `wp-json/wp/v2/agenda`.**
    Et **`baraqueville.fr/cinema/`** + fiches `/cinema/<slug>/` pour Le Fauteuil Rouge.
    ⚠️ `baraqueville.fr/activites/culture/cinema/` est en 404.
  - **La page 1 de l'agenda `tourisme-aveyron.com` embarque la liste JSON complète (~1 150 couples
    `{oiId,url,title}`, dates lisibles dans le suffixe `_AAAAMMJJ`)** : une seule requête couvre toute la
    fenêtre, `re.findall(r'\{"oiId":"(.*?)","url":"(.*?)","title":"(.*?)"\}')`. **Le découpage en tranches
    de 2-3 semaines imposé le 02/12 n'est plus nécessaire** — mais janvier-mars y reste pauvre de toute
    façon : `rodezagglo.fr` et `olemps.fr/agenda` sont meilleurs pour 2027.
  - **`12actu.com` passe en `curl -sSL` avec un User-Agent de navigateur** (`Mozilla/5.0 … Chrome/131`),
    et `?page=N` fonctionne : le blocage Cloudflare du 25/11 est levé. Repères de pagination :
    p. 1 ≈ 09/12, p. 10 ≈ 12/12, p. 20 ≈ 19/12, **p. 27-30 = janvier**, p. 37-38 = avril, p. 47 = déc. 2027.
  - **`https://www.auberia.fr/sitemap.xml`** : la seule liste exhaustive des produits (366) — `/ateliers`
    et ses 16 sous-rubriques en cachent, dont les « Journées des enfants ». `products.json` toujours 404.
  - **`https://www.lemonastere.fr/fiche/agenda/<slug-tourinsoft>/`** : deuxième relais Tourinsoft, utile
    quand `pontdesalars.fr/agenda/<slug>/` répond 404.
  - **`mjc-onet.com/download/<slug>/?wpdmdl=<id>`** : les PDF de la MJC d'Onet (l'id se lit dans le HTML de
    `/download/<slug>/`) — c'est par là qu'arrive le programme du **Mix'Art 11-17 ans** (4 journées 21→24/12).
  - **`mjcrodez.fr` sert du brotli sur certaines pages** : `curl --compressed` obligatoire
    (`/jeunesse/novado/` est illisible sans). Son `agenda-sitemap.xml` reste l'outil de preuve d'absence.
  - **`allocine.fr/_/showtimes/theater-W1200/d-<AAAA-MM-JJ>/p-<n>/`** : la grille réelle des séances du CGR
    Rodez, jour par jour — la seule façon de prouver qu'un titre annoncé n'est pas programmé.
  - **`la-baleine.eu/programmations/<slug>/`** (WebFetch) et `onet-le-chateau.fr/evenements/<slug>/` pour
    les tarifs détaillés de La Baleine et de l'Athyrium.
  - **`nuitsdelalecture.fr/api/map/evenement/markers` exige `curl -sSL`** (301 sans `-L`) : 3 518 points,
    2 en zone pour l'édition 2027 (Rodez 21/01, Bozouls 22/01) **plus Clairvaux-d'Aveyron le 23/01 à 18 h 30**.
  - **`athle.fr/competitions/<slug>/<id-court>`** : les anciens identifiants numériques longs sont en 404.
  - **`musee-fenaille.rodezagglo.fr/agenda/`** a ouvert janvier-mars (Mercredis cultur'actifs 20/01, 24/02,
    17/03 ; Journée de l'écriture manuscrite 23/01 en 3 séances). ⚠️ **les fiches du Denys-Puech exigent un
    slash final** (sans slash : corps vide de 3 octets), et les slugs des 3 musées doivent porter le suffixe
    `_TFO12202-FMA-…`. **La billetterie Rodez Agglo n'ouvre que le 5 janvier 2027** pour ces ateliers.
- **Sources nouvellement bloquées ou dégradées**
  - **`onet-le-chateau.fr` : ses images sont maintenant 403 SANS User-Agent et 200 AVEC** — l'inverse exact
    du REX du 04/11, qui est donc à ignorer. Ses pages restent en 418/403 en curl → WebFetch.
    `…/wp-json/wp/v2/media?search=Patio&_fields=date,source_url` est exploitable (sans `_fields`, tronqué).
  - **`fotmob.com/api/data/teams?id=4120` répond 401** : la 2e source Ligue 2 est perdue.
    **`rodezaveyronfootball.com` est 403 en curl sur toutes ses pages**, `post-sitemap3.xml` compris
    → WebFetch systématiquement.
  - **`centrepresseaveyron.fr/recherche?q=` ne rend plus que 5 résultats, tous des archives** → inutilisable,
    passer par les pages de commune `/aveyron/<commune>/`. Sa pagination `page-N` ne fonctionne plus.
  - **`alentoor.fr` a servi des 503 Varnish sur tout le domaine pendant ~20 min** puis est revenu :
    **réessayer avant de conclure à un blocage.**
  - Nouveaux blocages : `mediatheque.bozouls.fr` (certificat TLS expiré), `francas12.fr` et
    `centresocialrodez.fr` (502 via le proxy), `sebazac-concoures.fr` (connexion réinitialisée),
    `bowlingdurouergue.fr` (**plus de DNS**), `lm-calligraphie.com` (403 en WebFetch comme en curl),
    `mjcrodez.fr/wp-json/wp/v2/agenda` (401), `aquavallon.fr` (502), `upzone360.com` (page 100 % JS vide).
  - **`tourisme-aveyron.com` sert des fiches périmées sans horodatage** : `marche-de-noel-de-baraqueville-baraqueville_TFO528303895595`
    n'a pas de suffixe `-FMA-AAAAMMJJ…`, donc aucun moyen de dater sa création. **Une fiche Tourinsoft sans
    horodatage est suspecte : la recouper sur le site de la commune avant de la saisir ou de l'écarter.**
- **Absences établies avec chiffres (ne pas re-chercher avant la date indiquée)**
  - **Vacances d'hiver (06→22/02) : le robinet est toujours fermé, et c'est désormais chiffré par 5 agents.**
    MJC de Rodez : **49 billetteries Mapado, 36 codes JPS2, 0 JPS3**, `/stages-vacances` affiche encore
    octobre et annonce « environ trois semaines avant » ; Aubéria : **366 produits au sitemap, aucun daté
    après le 30/12** ; Patio : **54 médias listés**, dernier programme sept.-déc. (le précédent janvier-mars
    datait du 14/01) ; Escapades Créatives : rien après le 18/12 ; les 3 musées : **35 fiches, 0 atelier
    « Mes vacances au musée » entre le 06 et le 22/02** ; sport : 0 stage, 0 porte ouverte, 0 séance d'essai
    sur 246 fiches d'agglo, 178 de la Ville, 44 d'Onet. **Seul stage de février déjà publié : « manga et
    Harry Potter » du 06/02, déjà en base. Reprendre à la veille du 13 ou du 20 janvier, pas avant.**
  - **Pâques 2027 (dimanche 28 mars) : aucune chasse aux œufs, aucune animation**, après **399 fiches 12actu**
    (p. 21→39, 21/12→11/04), **372 fiches alentoor** (16 communes × 3 pages), 36 fiches vide-greniers.org,
    12 pages-communes de Centre Presse (~590 liens). En 2024 c'était au Haras, en 2025 au parc de Vabre le
    25/04 : **à rechercher à la veille de fin février.**
  - **Carnavals 2027 : seul Luc-la-Primaube (13/03, 15 h)**. **Aucun arrêté `AG-2027-*`** sur les 400 derniers
    fichiers de l'API média de la Ville : celui de Rodez (6-7/03 en 2026) ne paraît qu'**en février**.
    Aucun cirque de passage (aucun arrêté 2027), aucune galette des rois, aucune Chandeleur.
  - **Programmes de janvier des maisons de quartier et des centres sociaux : toujours rien** (seul
    `2026_GourganDEC-PROG.pdf` du 30/11). **Aquavallon : 0 animation, 0 nocturne, 0 stage** (page du pôle
    aquatique relue : seule la session Aquanat 30/11→20/03). **Olemps, Sébazac, Le Monastère et Baraqueville :
    0 espace jeunes daté** (`olemps.fr/jeunesse` et `ville-rodez.fr/jeunesse` en 404). **0 e-sport, 0 escape
    game daté** (la fiche « Escape Game géant Lupin » est en 410 Gone).
  - **Rodez Basket : aucune passe web consacrée, conformément à la consigne** — le **06 65 12 73 30** reste
    le seul moyen. **Heures des matchs N3F du ROC : non recherchées** (12e veille théorique).
  - **Patinoire d'Onet : aucune prolongation après le 31/12** (confirmé, + tél. 05 65 77 25 39).
    Aucun spectacle au Domaine de Combelles après le 30/12. Tarif du stage d'escalade UpZone du 28-31/12
    toujours introuvable (06 86 40 93 97).
- **Croisement Kefesh (09/12)** : 91 fiches dans la fenêtre, 52 appariées, 39 « manquantes » dont
  **4 retenues → 4 entrées** (fête de Noël des 2-8 ans au Bowling du Rouergue le 16/12, 3 ateliers de
  calligraphie LM Calligraphie les 14/01, 04/02 et 04/03 — **Kefesh a eu raison seul sur les quatre**),
  **1 correction de fond** (prix d'Aubéria du 23/12) et **1 écart révélé** (les marque-places du 15/12 ont
  **trois créneaux**, 14 h, 16 h et 18 h, la base n'en avait qu'un). **32 écartées** : 12 déjà en base sous
  un autre titre, 17 adultes (2 dédicaces et une rencontre d'autrice de polars à la Maison du Livre,
  6 ateliers dégustation Trinquons, 2 conférences, Les Chevaliers du Fiel, Laurent Boyer, soirées de bar,
  quine et pinard), 2 hors cible, 1 hors zone (« La mère Noël est une rockeuse », que **Kefesh situe
  lui-même à Millau** — il reste fiable sur la commune, contrairement à alentoor).
  - **Correctif appliqué à `scripts/kefesh.py`** (défaut relevé le 02/12) : sur la branche « titre », une
    fiche longue de la base ne couvre plus la date Kefesh que si ses `days_of_week` concordent, ou, à défaut
    de `days_of_week`, si l'heure est identique. Les séries mensuelles homonymes ne passent plus pour appariées.
  - **Défaut restant** : la visite insolite Dropy de la Saint-Valentin (14/02, Denys-Puech) n'a été appariée
    qu'à la visite guidée **Nevelson du musée Soulages** (fiche longue 17/10→07/03, `dow=[3,6,7]`, titres
    à ≥ 0,6) : elle était donc masquée. **Piste : exiger aussi la concordance du `venue` sur la branche
    « titre », pas seulement celle de la commune.** (Elle est de toute façon écartée : « dessins coquins »,
    « sous le signe de la séduction », public adulte, même conclusion que le 02/12.)
  - Rappel toujours valable : **`age_min: 1 / age_max: 15` est la valeur PAR DÉFAUT de Kefesh** et ne
    qualifie jamais une fiche de jeune public.
- **Anomalie à corriger dans l'application** : **196 fiches sur 585 (33 %) portent `a-confirmer`**, affiché
  comme un badge `#a-confirmer` indistinct des autres tags dans `app.js` (ligne 335). Ces fiches ont une
  date ou un horaire non confirmé par une page officielle : **il faudrait les distinguer visuellement**
  (pastille, texte « à confirmer » sur la carte) plutôt que de les noyer dans la liste des mots-clés.
  C'est la seule anomalie applicative connue, inchangée depuis le 02/12.
- **À rechercher explicitement à la prochaine veille** : les **programmes de janvier** des maisons de
  quartier, centres sociaux, médiathèques et du Patio (API média de la Ville + `onet-le-chateau.fr`) ;
  la suite de la **programmation du Fauteuil Rouge de Baraqueville** (publiée seulement jusqu'au 03/01) ;
  les **ciné-goûters du CGR** (11e veille) ; le **tarif du programme 12-17 ans de la Ville** (05 65 75 67 73) ;
  les **horaires des 5 déambulations des Enjoliveurs** (05 65 75 76 77, 5e veille — ne plus chercher sur le web) ;
  les **horaires des visites Famille et Express du musée Soulages** des 24, 29, 30 et 31/12 (05 65 73 82 60,
  10e veille) ; le **calendrier de Rodez Basket** et les **heures des N3F du ROC**, par téléphone uniquement ;
  la **reconfirmation des trois rencontres du 21/03 à Paul-Lignon** (05 65 68 54 52). **Les stages des
  vacances d'hiver sont attendus vers le 16/01 : la veille du 13 ou du 20 janvier est la bonne.**
  **Les chasses aux œufs de Pâques (28/03) sont à chercher à partir de fin février.**
- **Déjà repérés pour la fenêtre suivante (après le 31/03/2027)** : rugby Fédérale 2 Rodez - Verne Vergt
  11/04, ROC N1M 03/04 et 02/05, « L'homme canon » au Théâtre des 2 Points 27/04, visites du 1er dimanche
  d'avril (04/04) et de mai (02/05) au Denys-Puech, expo « Los Almanos » aux Capucines jusqu'au 22/04,
  Dropy au Denys-Puech jusqu'au 30/05, séjour 14-17 ans de la Ville aux vacances d'avril, EGO le cachalot
  à Onet le 09/06. ⚠️ **le musée Fenaille ferme du 30/03 au 10/07/2027** pour travaux : rien à proposer
  après le 29/03 (l'expo Stefan Rinck s'arrête bien le **28/03**, et non le 11/04 comme l'écrit alentoor).

### Veille du 16/12/2026

- **Correction d'une erreur de la procédure elle-même : Salmiech est EN ZONE (18,6 km), pas hors zone.**
  La liste « Exclus car au-delà de 20 km » plus haut dans ce fichier cite Salmiech à tort ; Nominatim le
  mesure à **18,75 km** et le REX du 25/11 à 18,6 km. L'orchestrateur avait recopié l'exclusion dans le
  briefing des agents, et deux agents ont failli écarter le **seul cirque de passage de la fenêtre**
  (« Cirque Récré Magic avec le Clown Ybos », Salmiech, 23/12, 5 €/7 € avec goûter). ⚠️ **Ne plus écarter
  Salmiech. Mesurer, ne pas se fier à la liste.** Hors zone confirmés : Sévérac-l'Église (22,0), Ségur (21,8),
  Vimenet (28,7), Rignac (23,7), Le Père Noël à la Transformerie de Laissac (21,4 — mais la médiathèque de
  Laissac, 19,8, et la place du Foirail, 20,1, restent retenues).
- **`12actu.com` : le paramètre `?categorie=` est passé en 403 Cloudflare**, alors que **`?page=N` nu répond
  200** en `curl -sSL` avec un UA Chrome. Deux agents l'ont constaté indépendamment. **Nouveaux repères de
  pagination (ils glissent d'environ 1 page par jour)** : p. 1 ≈ 16/12, p. 16 ≈ 31/12, p. 17-39 = janvier,
  p. 41-59 = février, p. 60-77 = mars, **p. 82 = 07/04**, p. 95 = 30/04. ⚠️ **une fiche `/agenda/<slug>` peut
  rediriger (301) vers un article sans rapport** : les données de la liste (JSON-LD) sont justes, la page de
  détail non — recouper avant d'en faire une `source`.
- **Piège du calendrier FFA : `frmsaison=2026|2027` rend l'année civile 2026.** L'URL du REX du 07/10
  (`bases.athle.fr/asp.net/liste.aspx?…&frmsaison=2026|2027`) donne les dates **de l'an dernier** (Détox du
  causse « 04 janvier », Laissac Biathlon « 18 janvier »). La bonne URL est
  **`https://www.athle.fr/bases/liste.aspx?frmbase=calendrier&frmmode=1&frmespace=0&frmdepartement=012&frmsaison=2027`**
  (`bases.athle.fr` redirige 302 vers `www.athle.fr/bases/`).
- **`rugbyamateur.fr` lu par WebFetch MENT** : il inverse recevant/visiteur et normalise les horaires
  (« Saint-Orens reçoit Rodez » le 28/02, « 15 h 00 » le 07/03 — deux prompts différents, même erreur).
  Le site est 403 Cloudflare en curl, donc WebFetch est la seule route : **ne plus le croire seul.**
  **Remplacement validé : `12actu.com/sport/rugby/rodez-rugby/calendrier-resultats?team=rodez-rugby-{m1,m2,f1}-2026&journee=N`**
  (curl + UA navigateur), net et fiable. La base avait raison, aucune correction appliquée.
  ⚠️ **le REX du 30/09 qui fait de `rugbyamateur.fr` la source qui « fait foi » est donc à nuancer.**
- **🔴 Les deux meilleurs relais Tourinsoft des REX du 25/11 et du 09/12 sont morts** :
  `pontdesalars.fr/agenda/<slug>/` et `lemonastere.fr/fiche/agenda/<slug>/` répondent **200 avec un corps de
  0 à 20 octets** sur toute fiche valide (31 slugs testés par deux agents, avec et sans `--compressed`,
  slash final, http1.1) — et **404 pour une fiche inconnue, donc le code retour ne révèle pas la panne**.
  Seules les racines `/agenda/` répondent encore.
  **🟢 Remplacement validé, c'est le relais universel : `https://www.tourisme-aveyron.com/fr/diffusio/agenda/<slug-tourinsoft>/` en WebFetch**
  (100 % JS en curl). Il sert **n'importe quelle** fiche avec son JSON-LD complet (description intégrale,
  `geo` lat/lng, `offers.price`, `contactPoint`, `dateCreated`/`dateModified`) et son bloc « Ouverture »
  **rend toute la série de dates** d'une fiche récurrente — c'est ainsi qu'ont été trouvées les 13 séances
  des Ateliers des sons et les 4 dates d'« Adieu monsieur Haffmann ». 36 fiches lues sans un échec.
  **Règle de routage des fiches Tourinsoft** : `ville-rodez.fr/fiche/agenda/<slug>` pour les **TFO12202**
  (Rodez), `rodezagglo.fr/fiche/agenda/<slug>/` pour les autres communes de l'agglo (**TFO12133** Luc,
  **TFO12090** Druelle-Balsac, **TFO12264** Sébazac, **TFO12176** Onet — que `ville-rodez.fr` déclare
  « cette fiche n'existe plus »), `tourisme-aveyron.com/fr/diffusio/agenda/` pour tout le reste.
  ⚠️ `rodezagglo.fr/fiche/agenda/<slug>` répond **410 Gone** pour une fiche hors agglo : **ne pas en conclure
  que l'événement est supprimé.**
- **Le Fauteuil Rouge de Baraqueville : le site a été réorganisé et les « ciné-goûter » ont DISPARU.**
  La programmation n'a pas avancé (toujours 26 séances jusqu'au **03/01**, `article:modified_time` = 29/10).
  Les slugs ne sont plus recyclés — ce sont de vrais slugs de film (`/cinema/gabin/`) et
  `/cinema/cine-gouter-le-monde-a-lenvers/` est **404**. **Zéro occurrence de « goûter » dans les 265 Ko de la
  page et dans les 5 fiches film rouvertes, et plus aucun tarif publié nulle part.** Les fiches de la base qui
  annoncent un ciné-goûter à 5 € (Ernest et Célestine 16/19/23/12, Billie 26/27/30/12, Gabin 02/01) reposent
  donc sur une page qui ne le dit plus : **à confirmer au 05 65 71 11 68.**
- **CGR Rodez : la chasse au ciné-goûter est close après 12 veilles, et c'est prouvé, pas supposé.**
  `allocine.fr/_/showtimes/theater-W1200/d-<date>/p-<n>/` relu jour par jour du 16 au 23/12 (15 films/jour,
  ~120 séances) : **le dépouillement de tous les champs `tags`, `experience`, `event` et `comment` ne rend que
  `InfinityVision`, `3d`, `French`, `Original`, `Accessible`, `Subtitled` — il n'existe aucun champ
  « événement »**. `allocine.fr/salle/cinema-W1200/avant-premiere/` sert la grille ordinaire (filtre
  inopérant) et **`cgrcinemas.fr/evenements/` répond « Il n'y a pas d'évènements dans le cinéma sélectionné »**.
  **Ne plus chercher.**
- **`merge.py` : 91 disparitions, 8 écrasements réels, 62 restaurations.** Le bilan reste prévisible et
  `pertes.py` l'attrape intégralement. **Méthode qui a marché cette semaine, à reprendre telle quelle :**
  1. pour chaque id disparu, chercher dans la sortie un événement **même jour + même heure + même lieu** avec
     un titre à ratio ≥ 0,72. S'il en existe un, c'est un **jumeau** (deux agents, deux id) → ne pas restaurer.
     Sinon c'est une **perte** → restaurer depuis le fichier d'agent, sinon depuis `avant.json`.
  2. ⚠️ **l'exception qui fait tout le piège** : si le « jumeau » survivant figure aussi au bloc
     `IDS ECRASES`, ce n'est pas un jumeau — c'est une fiche voisine **écrasée sur place**, et il faut alors
     restaurer **les deux** (remettre son propre contenu à l'id écrasé, puis réinsérer l'id disparu).
     8 cas cette semaine, tous des paires du même jour au même endroit : la projection féerique du 18/12 vs
     son lancement, l'escalade 5-7 ans du 21/12 vs corps-voix-chant, le macramé du 28/12 vs l'éveil théâtral,
     **les 3 doublés rugby Fédérale 2 / Fédérale B** (17/01, 31/01, 21/02), le **N1M vs la Pré-Nationale du
     27/02**, et le **volley R1 féminine 16 h vs masculine 19 h du 20/03**.
- **Motif de perte le plus coûteux, confirmé pour la 2e semaine : deux agents trouvent le même événement et
  l'émettent sous deux id différents.** **14 paires cette fois** (contes des Conteuses à la coccinelle ×3,
  Noël au centre équestre de Vors ×3, Gym Mini de Luc ×4, stage Sonia Privat du 03/04 ×3, atelier badge et
  visite Dropy du 04/04, Bis Repetita, vide-grenier Calandreta, quine AOB Quilles, ROC-GFCA, yoga de Noël,
  Ronde des crèches). **Le briefing demandait déjà de reprendre l'`id` exact de la base — cela ne couvre pas
  les événements NOUVEAUX, que personne n'a encore nommés.** Pas de remède en amont : c'est à l'orchestrateur
  de les apparier après fusion, par le contrôle « même jour + même heure + même lieu ».
- **`merge.py` a de nouveau écrasé 173 `source_checked`** (81 le 09/12, 76 le 18/11). **L'étape 7 reste
  obligatoire** et c'est le plus gros chiffre à ce jour. **201 champs** ont dû être réappliqués après fusion.
- **Arbitrages tranchés cette semaine**
  - **Atelier gravure sur tétrapack de ZAM : la date du 12/02 était fausse.** ZAM n'a aucun atelier ce jour-là ;
    les **deux séances sont le même jour, vendredi 26/02** (14 h 30-16 h 30 et 18 h-20 h), **45 € par séance**
    et non « pour les deux ». L'`id` `…-seance-1_2027-02-12` a été renommé `…-soir_2027-02-26` (il n'avait que
    deux semaines). Source : `zamcreatif.fr/ateliers?format=json-pretty`.
  - **Patinoire de l'Athyrium : elle s'arrête le 30/12, pas le 31.** `onet-le-chateau.fr/evenements/patinoire-2/`
    écrit maintenant « du samedi 19 au mercredi 30 décembre » + « fermeture les 24 et 31 décembre » (la page a
    changé depuis le 09/12 ; deux lectures WebFetch concordantes). Téléphone : **garder le 05 65 77 25 39 de la
    base**, un agent proposait le 05 65 77 25 00 (standard de la mairie).
  - **Les 3 ateliers LM Calligraphie : `a-confirmer` levé.** Page officielle enfin trouvée —
    `ville-rodez.fr/fiche/agenda/cours-de-calligraphie-latine-rodez_TFO12202-FMA-20260818120228766/` : cycle
    14/01, 04/02, 04/03, 08/04, 13/05, 10/06, **18 h 30-20 h 30**, 20 € enfant / 25 € adulte, lieu « La Maison -
    Cécile et Aimé ». `lm-calligraphie.com` reste 403. (Ces 3 fiches venaient du croisement Kefesh du 09/12.)
  - **« Noël Solidaire » éclaté en dates isolées** (16, 21, 22, 23 et 26/12) conformément à la règle « jamais de
    plage pour des dates non régulières ». L'`id` de la base est conservé pour le 16/12, `end_date` remise à
    `null` — **attention, l'agent avait laissé la plage 16→26/12 sur cette fiche, ce qui réaffichait tout.**
  - **Noël des enfants de Pont-de-Salars (19/12) : 4 corrections** par Centre Presse du 14/12, plus frais que la
    fiche Tourinsoft du 23/11 qui servait de source — spectacle **« Le Chevalier et le Dragon » par Turlututu &
    Compagnie** (et non « Le cheval et le dragon »), **à la salle des fêtes**, goûter **17 h 30**, Père Noël
    **17 h 45**. Deux agents l'ont trouvé indépendamment.
  - **Les 2 ateliers Soulages du 29/12 sont COMPLET** (`rodez.tickeasy.com`) ; ceux du 31/12 restent ouverts.
  - **Expo Stefan Rinck** : sa `description` annonçait encore « jusqu'au 11 avril » contre un `end_date` au
    **28/03**. Réécrite. **Le musée Fenaille ferme du 30/03 au 10/07/2027** (bandeau du site) : rien après le 29/03.
  - **Nuit de la lecture de Clairvaux (23/01)** : la fiche officielle s'intitule maintenant **« Lecture
    gourmande »** et non plus « Théâtre à Contre Voix / l'enfance ».
  - **Le programme Mix'Art 11-17 ans** : la fiche-parapluie `vacances-de-noel-au-mix-art-pour-les-ados_2026-12-21`
    **supprimée** au profit des 4 fiches journalières (21→24/12), plus précises. Tarif enfin publié : **3 à 10 €
    par jour selon le quotient CAF**, + 5 € les 22 et 23/12.
  - **« Gym Mini en famille » (10/02)** : 4 agents, 2 contre 2 sur `booking_required`, tous sur la **même** fiche.
    Retenu `false` + tag `a-confirmer` : la fiche n'écrit que « Renseignements », jamais « inscription
    obligatoire » (05 65 42 30 33 / 06 83 27 34 08). **Quand des agents se contredisent sur une seule source,
    relire la source, pas compter les voix.**
  - **Doublons de la base résolus** : expo « Monde perçu / Monde révélé » à Bozouls (deux `id`, celui de la base
    gardé), « Fin, fin et fin » à La Baleine, conte musical « ZAL » à La Primaube, les 3 séances « Billie » et
    les 3 « Ernest et Célestine » du Fauteuil Rouge, les paires « vacances-12-17-ans-… » / « 12-17 ans : … »,
    et **`stage-de-noel-mjc-poterie-4-6-ans_2026-12-21` dont le titre disait « dès 7 ans »** : renommé
    `…-poterie-des-7-ans` (la séance 4-6 ans vit sous `…-poterie-4-a-6-ans`).
  - **« Marguerite » (18/03), « Concert du Nouvel An » (24/01, COMPLET depuis le 30/11) et l'Amphithéâtre de
    Rodez en entier** : écartés, rien de jeune public dans la fenêtre. L'arrêté **AG-2026-0891** (lu en image
    avec `pdftoppm` + Read) donne **toute la saison 2027 du 1er semestre** : aucun spectacle jeune public.
  - **« Le Carnaval des animaux »** (fiche La Baleine déposée dans le lot de la saison 26-27) annonce « mardi
    17 mars **2026** » : édition précédente, absente du calendrier de saison. **Le piège du millésime, encore.**
- **Sources nouvellement utiles**
  - **`https://www.jds.fr/artistes/rodez-aveyron-football-31071_N`** : calendrier Ligue 2 complet du RAF, dates,
    horaires et domicile/extérieur jusqu'en mai 2027. **Remplace `fotmob.com/api/data/teams?id=4120`, passé en 401.**
  - **`https://www.ffvbbeach.org/ffvbapp/resu/vbspo_calendrier_export.php?saison=2026/2027&codent=LILR&calend=COMPLET`** :
    CSV du volley, 12 réceptions du MJC Rodez dans la fenêtre avec journée et horaire. **C'est lui qui a révélé
    le doublé féminine 16 h / masculine 19 h du 20/03.**
  - **`brocabrac.fr/12/<commune>/` et `/12/<commune>/<id>-<slug>`** : JSON-LD avec `geo`, `offers.price` et
    horaires — **c'est la source primaire derrière les fiches « Brocante » d'alentoor**, et plus fiable que
    `vide-greniers.org` (qui ignore la commune demandée et sert un rayon fixe de 41 dates).
  - **`https://nuitsdelalecture.fr/api/map/evenement?id=<id>`** (query string, pas `/evenement/<id>` qui est en
    404) : détail complet en GeoJSON, avec `field_age`. ⚠️ **les timestamps valent minuit Paris, l'API ne donne
    jamais l'heure** — elle n'est lisible que dans `field_texte`. 4 669 points cette semaine (3 518 le 09/12),
    **exactement 3 en zone** : Rodez 21/01, Bozouls 22/01 (18 h 30, 2-5 ans, 05 65 48 51 52), Clairvaux 23/01.
  - **`ville-rodez.fr/uploads/<AAAA>/<MM>/DEC<AAAA>-<n>-Mediatheque-<slug>.pdf`** : les **décisions du maire**
    « contrat de cession de spectacle » annoncent les spectacles **avant** l'agenda. C'est par là qu'est arrivé
    « Babil en Scène » du 21/01, seul événement jeune public de janvier à la médiathèque.
  - **`ville-rodez.fr/quotidien/enfance-jeunesse/jeunesse/activites-extra-scolaires/`** (noter `/quotidien/`,
    pas `/au-quotidien/`) : tous les PDF/JPG jeunesse en cours et les téléphones.
    **`/au-quotidien/solidarite/les-maisons-de-quartier/` est en 404.**
  - **`baraqueville.fr/agenda/<slug>/`** : les fiches ne portent **que l'affiche en JPEG**
    (`wp-content/uploads/<AAAA>/<MM>/<slug>.jpeg`) — WebFetch n'en tire rien, il faut extraire l'URL de l'image
    du HTML puis la lire avec l'outil **Read**. ⚠️ **l'agenda ne fait plus qu'UNE page** : `?pagenum=2` et `=3`
    renvoient le même fichier (md5 identique) ou « No data was found ». 10 fiches jusqu'au 06/03.
  - **`mjc-onet.com/wp-sitemap.xml`** → `mec-events-sitemap.xml` (92 fiches) : preuve d'absence pour la MJC
    d'Onet. ⚠️ `www.mjc-onet.com` est en 301, utiliser le domaine sans `www` ou `-L`. **Et le slug
    `/download/mixartvacshiver/` ment : il sert le programme de décembre.**
  - **`mjcrodez.fr/wordpress/wp-admin/admin-ajax.php`, `action=loadmore_agenda`** (`max_page` = 4 cette semaine) ;
    **`mjcrodez.mapado.com/` (racine) rend les 36 stages JPS2 en une requête** avec date, heure et tranche d'âge :
    la façon la plus économique de re-vérifier les 36 fiches MJC.
  - **`zamcreatif.fr/ateliers?format=json-pretty`** (Squarespace) : les 26 produits avec titre, URL et
    date + horaire en clair dans l'`excerpt`. Fiches détail en `/ateliers/p/<slug>`.
  - **`alentoor.fr/<commune>/agenda/activites-enfants`** (et `?p=N`) : la rubrique enfants remarche.
    ⚠️ les slugs valides sont **`/druelle`** et **`/laissac`**, pas `/druelle-balsac` ni `/laissac-severac-l-eglise` (404).
  - `la-baleine.eu/programmations-sitemap.xml` (WebFetch ; **curl tombe en `Recv failure` sur tout le domaine**) :
    153 fiches avec date de dépôt — la façon la plus rapide de voir toute la saison.
  - **`bozouls.fr/fr/vivre-bozouls/culture-loisirs/calendrier-des-manifestations`** : calendrier mois par mois en
    texte, plus complet que `/fr/actualites/agenda` (5 fiches). **`moyrazes.fr` : les actualités de la commune
    sont dans « À la une » de l'accueil, avec une affiche JPG dans `uploads/sites/9/<AAAA>/<MM>/` — son
    `/agenda` ne liste QUE les communes voisines et ne prouve aucune absence pour Moyrazès.**
- **Sources nouvellement bloquées ou dégradées**
  - **`mediatheque.ville-rodez.fr` : 503 en WebFetch et « connection reset by peer » en curl, sur `/`, `/agenda`
    et `/agenda/`, après 4 tentatives étalées sur la session par deux agents.** Passer par la pagination de
    `ville-rodez.fr/agenda/`.
  - **`ladepeche.fr/communes/<commune>/` répond 200 mais sert le fil régional entier** (Toulouse, Gaillac, Lot)
    sans filtrer : 485 URL sur 12 pages, **0 événement aveyronnais**. Inutilisable.
  - **`centrepresseaveyron.fr/aveyron/<commune>/` reste la meilleure route et la source la plus fraîche**
    (335 articles sur 16 communes, 2 corrections d'horaire cette semaine) mais **les pages se recouvrent
    fortement** et la pagination est morte.
  - **`onet-le-chateau.fr` : 418 anti-DDoS en curl sur les pages ET sur `/wp-json` (403 avec UA), 200 en WebFetch.**
    ⚠️ **ses slugs `/evenements/<slug>/` sont recyclés d'une édition à l'autre** : la fiche « Un mercredi
    autrement » du 16/12 affiche aujourd'hui « mercredi 28 octobre 2026 ». **Toujours recouper la date sur la
    liste `/evenements/`** (4 pages / 37 fiches cette semaine, pas 9/104).
  - **`rodezaveyronfootball.com` : 403 en curl sur toutes ses pages** → WebFetch ; et le tableau de
    `/classement-calendrier-2026-2027-ligue-2-bkt/` est **chargé en JS, donc vide** (seule la D3F est lisible).
  - **`rodezagglo.fr/agenda/?id1[currentPage]=N` renvoie une image JPEG de 4 627 octets** pour toutes les pages :
    le chemin à paginer est bien `/informations-pratiques/agenda-des-manifestations/?id1[currentPage]=N`
    (15 pages, 224 fiches).
  - Nouveaux blocages : `conservatoire.rodezagglo.fr` (502 proxy), `lespetitsdebrouillards-occitanie.org` (502),
    `sonia-privat.fr` (502), `hexagone-mineral.fr` (pas de DNS), `espace-archeologique-montrozier.fr` (pas de DNS),
    `moyrazes.fr/agenda/<slug>` (erreur WordPress 500), `starting11.com` (403), `worldfootball.net` (402),
    `www.domaine-combelles.com` (502 — **le bon domaine est `domainedecombelles.com`**), `combelles.com` (site
    parking, le vrai est `combelles-equitation.fr`), `reseau.bibliotheque.baraqueville.fr` (7 médiathèques,
    **0 animation datée**). `terramemoria` / Terra Memoria : fiche tourisme-aveyron en **410 Gone**.
  - **« Maison du Peuple » : la salle de ce nom est à MILLAU, pas à Rodez** — à retirer de la liste des lieux
    de la famille B, elle fait perdre une recherche chaque semaine.
  - ⚠️ **`fotmob.com` affiche les coups d'envoi en UTC** : « 19:00 » = 20 h à Paris. Ne pas corriger un horaire
    de Ligue 2 sur cette base.
- **Absences établies avec chiffres (ne pas re-chercher avant la date indiquée)**
  - **Vacances d'hiver (06→22/02) : 7e constat, robinet toujours fermé.** MJC de Rodez : `agenda-sitemap.xml`
    **298 fiches** sans `lastmod` > 18/11 hors spectacles, `actualite-sitemap.xml` **82 actualités**,
    **44 billetteries Mapado / 36 titres JPS2 / 0 JPS3**, `/stages-vacances` affiche encore octobre ; MJC d'Onet
    **92 fiches, 0 fiche 2027** ; Aubéria **417 URL au sitemap, rien après le 30/12** ; Escapades Créatives
    **5 ateliers, rien après le 18/12** ; les 3 musées **38 fiches d'agenda, 0 atelier « Mes vacances au musée »** ;
    sport **0 stage / 0 porte ouverte / 0 séance d'essai** sur 222 fiches Ville + agglo ; agrégateurs
    **631 fiches 12actu, 397 alentoor, 96 fest.fr, 89 unidivers : 0**. **Seules nouveautés de février cette
    semaine : Gym Mini du 10/02, l'atelier famille « Écran et imaginaire » du 10/02 et l'atelier d'Anim'à Moy
    du 20/02.** ⚠️ **repère historique nouveau : l'actualité « stages février 2026 » de la MJC était datée du
    02/02/2026** — la publication peut donc être bien plus tardive que le 16/01 espéré. **Reprendre au 13 ou
    au 20/01, sans compter dessus.**
  - **Pâques 2027 (28/03) : toujours zéro en zone**, après 631 fiches 12actu, 397 alentoor, 1 392 fiches
    départementales et 36 fiches vide-greniers. **Acquis utile : `ville-rodez.fr/…/animations/` confirme noir sur
    blanc « La chasse aux œufs — Rendez-vous aux Haras » mais sans aucune date** : le lieu 2027 est donc connu.
    La seule de l'Aveyron est à Vimenet le 28/03 (28,7 km). **Repasser fin février.**
  - **Carnavals 2027 : toujours le seul Luc-la-Primaube (13/03, 15 h).** Aucun arrêté `AG-2027-*` sur les
    300 derniers fichiers de l'API média (le plus récent est AG-2026-0893 du 11/12) ; la page « animations » de
    la Ville annonce un carnaval **sans date**. **Galettes des rois et Chandeleur : 0 en zone** sur 305 fiches
    12actu et 171 fiches en zone de tourisme-aveyron.
  - **Programmes de janvier des maisons de quartier, centres sociaux, médiathèques et du Patio : toujours rien**
    (recherche n° 1 de la semaine, 3 agents). API média de la Ville : 300 derniers fichiers + **12 requêtes
    `search=`** → seul `2026_GourganDEC-PROG.pdf` du 30/11 ; **10 noms de fichiers plausibles testés en direct,
    10 × 404**. Patio : **45 à 90 médias listés**, dernier programme sept.-déc. 2026. **Les dépôts précédents du
    programme janvier-mars du Patio datent du 14/01/2026 et du 07/01/2025 → l'attendre à la 1re ou 2e semaine de
    janvier**, en cherchant aussi des **JPG**, pas seulement des PDF.
  - **Tarif du programme 12-17 ans des vacances : toujours non publié (7e veille)** — `2026-vacdecembre.jpg`
    relu à l'image, aucune mention de prix. **Les 8 horaires sont confirmés et concordent avec la base.**
  - **Ados 11-15 : 0 e-sport, 0 escape game, 0 atelier vidéo/podcast, 0 programme d'espace jeunes** pour Olemps,
    Sébazac, Le Monastère et Baraqueville, sur **216 fiches olemps.fr + 227 lemonastere.fr + 37 Onet + 10
    baraqueville.fr + 298 sitemap MJC + 92 MJC Onet**. Seul rendez-vous ados de la fenêtre : « NovAdo fait son
    cinéma » des 6-7/03, déjà en base.
  - **Aquavallon : 0 animation, 0 nocturne, 0 stage** (seule la session Aquanat 30/11→20/03, inchangé depuis le
    09/12). **Rodez Basket : 8e échec, aucune passe dédiée** conformément à la consigne — constaté au passage que
    `12actu.com/sport/basket` n'a **aucune sous-page club**. **Heures des N3F du ROC : 13e veille sans résultat**
    (calendrier en image qui ne donne que des week-ends). **Déambulations des Enjoliveurs : 6e veille, le
    05 65 75 76 77 reste le seul moyen.** **Horaires des visites Famille/Express du musée Soulages : 11e échec,
    et ce n'est pas un défaut de recherche** — l'étape « sélection de la date » de `rodez.tickeasy.com` est
    100 % JavaScript et aucun endpoint JSON n'est référencé dans le HTML (05 65 73 82 60).
- **Croisement Kefesh (16/12)** : **89 fiches dans la fenêtre, 50 appariées, 39 « manquantes »**, dont
  **11 étaient en réalité déjà en base sous un autre titre** (échecs d'appariement du script : « Découverte des
  échecs » = `initiation-au-jeu-d-echecs-a-la-ludotheque`, « Faubourg », les 2 gravures de la Galerie Réplique,
  le stage UpZone, l'atelier du 1er dimanche de janvier, Aurélia, Viva!, et 3 matchs du RAF), **22 écartées
  comme adultes ou hors cible** (7 ateliers dégustation Trinquons, Les Chevaliers du Fiel, Laurent Boyer,
  conférence Soulages du 13/01, Café des Langues, goûter allaitement, et 9 soirées de bar) et **6 retenues →
  7 entrées** : les **4 séances de yoga des Apprentis Sages** des 20/12 et 03/01 (**Kefesh a révélé seul que
  chaque date porte DEUX créneaux** : yoga enfant 4-11 ans à 9 h 30 à 15 €, yoga famille 3-11 ans à 11 h en duo
  20 € / trio 25 €, 06 77 86 49 84), le **yoga de Noël de la salle Mirabaï** (22/12, 10 €/enfant, 15 €/famille,
  06 48 36 57 33), et **les deux rendez-vous du 04/04 au Denys-Puech**. **Kefesh a eu raison seul sur 6 fiches.**
  Il a aussi confirmé **RAF - Dijon du 02/04** et **ROC - GFCA du 03/04**, que l'élargissement de la fenêtre au
  07/04 faisait entrer et que les agents A et F ont retrouvés à la source le même jour.
  - **Les 2 yogas n'ont AUCUNE page officielle** : `sport-sante-rodez.fr` ne mentionne aucun cours enfant (le
    studio ne fait qu'héberger « Les Apprentis Sages »), et ni l'association ni la salle Mirabaï n'ont de site.
    → `source` = fiche Kefesh + tag `a-confirmer`. **Les tarifs et les âges viennent du corps de la fiche
    Kefesh, pas de ses champs** — qui portent le `1-15` par défaut.
  - **Défaut de `kefesh.py` toujours là, et c'est bien le `venue` qu'il faut exiger** (piste du 09/12) : les
    visites Dropy des 07/02 et 07/03 au **Denys-Puech** s'apparient à la visite guidée **Nevelson du musée
    Soulages** (fiche longue 17/10→07/03, `dow=[3,6,7]`, titres à ≥ 0,6). Elles sont en base, donc sans dégât
    cette fois, mais le masquage est systématique.
  - **Faux appariement à l'envers** : le « Marché de Noël » du 19/12 **à L'Éphémère** (un bar, « avec les
    vignerons du collectif Contre-Pente » — donc adulte) a été apparié au **marché de Noël de la place Foch**.
    Le résultat est juste par accident. **Relire les appariements, pas seulement les manquants** : le contrôle
    utile est « fiche Kefesh appariée dont le lieu diverge de la fiche de base » (23 cas, 2 à examiner).
  - Rappel toujours valable : **`age_min: 1 / age_max: 15` est la valeur PAR DÉFAUT de Kefesh.**
    Et **Kefesh reste fiable sur la commune**, contrairement à alentoor.
- **Anomalie à corriger dans l'application** : **174 fiches sur 503 (35 %) portent `a-confirmer`**, affiché
  comme un badge `#a-confirmer` indistinct des autres tags dans `app.js` (ligne 335). Ces fiches ont une date,
  un horaire ou un tarif non confirmé par une page officielle : **il faudrait les distinguer visuellement**
  (pastille, mention « à confirmer » sur la carte). Seule anomalie applicative connue, inchangée depuis le 02/12
  — et la proportion monte (33 % le 09/12).
- **À rechercher explicitement à la prochaine veille** : les **programmes de janvier** des maisons de quartier,
  centres sociaux, médiathèques et du Patio (API média de la Ville, chercher `2027_*`, `*MERC*`, `*PROG*`,
  `*FLY*` **et des JPG** ; `onet-le-chateau.fr/wp-json/wp/v2/media?search=Patio`) ; la **suite de la
  programmation du Fauteuil Rouge** (arrêtée au 03/01) **et la confirmation des ciné-goûters à 5 €**
  (05 65 71 11 68) ; le **tarif du programme 12-17 ans** (05 65 75 67 73) ; les **horaires des visites Famille
  et Express du musée Soulages** (05 65 73 82 60) ; le **calendrier de Rodez Basket** (06 65 12 73 30) et les
  **heures des N3F du ROC** ; l'**horaire du Noël au centre équestre de Vors** (05 65 71 10 10) ; le **tarif de
  la formation « Aide ton voisin »** (07 82 59 43 10) ; la **reconfirmation des trois rencontres du 21/03 à
  Paul-Lignon** (05 65 68 54 52) ; la **12e édition du salon minéraux d'Olemps** des 27-28/03 (`hexagone-mineral.fr`
  sans DNS). **Les stages des vacances d'hiver : reprendre au 13 ou au 20/01, sans compter dessus (cf. le repère
  du 02/02/2026). Les chasses aux œufs de Pâques (28/03) : à partir de fin février, et le lieu est déjà connu
  (les Haras).**
- **Déjà repérés pour la fenêtre suivante (après le 07/04/2027)** : rugby Fédérale 2 + Fédérale B
  Rodez - Verne Vergt 11/04 (15 h 15 / 13 h 30) ; D3F Rodez - Olympique Lyonnais 11/04 15 h, Clermont 09/05,
  Marseille 30/05 ; N1M ROC - US Crauroise 02/05 16 h et 29/05 ; N2 Rodez AF 2 - Castanet 17/04 et
  OCF - Colomiers 11/04 ; **les 24 h du Monastrail le 10/04 au Monastère** (FFA 357938) ; Trans Aubrac 17-18/04 ;
  « L'homme canon » au Théâtre des 2 Points 27/04 ; La Baleine « Maldonne » 13/05 et **« EGO le cachalot »
  09/06** ; Aurélia à Luc-la-Primaube 29/05 ; expo « Bleues » aux Capucines 29/04→26/05 ; **Dropy au
  Denys-Puech jusqu'au 30/05** avec les 1ers dimanches de mai (02/05) ; marché aux puces de Baraqueville 11/04 ;
  Estivada de Sébazac 23-25/07. ⚠️ **le musée Fenaille est fermé du 30/03 au 10/07/2027.**

### Veille du 23/12/2026

- **⚠️ La famille E (agrégateurs et presse) n'a PAS tourné cette semaine.** Son agent est resté bloqué
  **66 minutes sur une demande d'autorisation d'exécution de commande** sans jamais dépasser sa première
  étape (« je commence par lire le briefing »), puis a été arrêté. Il n'a produit aucune fiche.
  **Conséquence à garder en tête pour la veille du 30/12** : le balayage paginé de **12actu, alentoor, fest.fr,
  unidivers, oazis et Centre Presse** n'a pas eu lieu en tant que tel — les constats d'absence chiffrés qui
  s'appuient sur 12actu (468 fiches) et sur le relais agglo (175 fiches) viennent de l'agent C, qui a fait ce
  balayage de son côté, mais **les communes mal couvertes (Flavin, Calmont/Ceignac, Agen-d'Aveyron,
  Sainte-Radegonde, Druelle-Balsac, Valady, Goutrens, Mayran, Muret-le-Château, Comps-la-Grand-Ville, Arvieu,
  Salmiech, Le Vibal, Montrozier) n'ont été vues que par les agendas institutionnels**, et la relecture de la
  presse locale pour les corrections d'horaire n'a pas été faite. **À reprendre en priorité la semaine
  prochaine.** Enseignement de méthode : **vérifier au bout de 25-30 minutes que chaque agent a réellement
  commencé** plutôt qu'attendre son rapport — ici, 5 agents sur 6 avaient fini quand le 6e n'avait rien fait.

- **🔴 Erreur du REX du 16/12 corrigée : `lefauteuilrouge.fr` n'est PAS le cinéma de Baraqueville, c'est le
  Fauteuil Rouge de BRESSUIRE (79300, Deux-Sèvres).** 0 occurrence de « Baraqueville » ou « Aveyron » dans ses
  136 Ko, 25 de « Bressuire ». Il sert Ernest et Célestine, Billie et Gabin parce que ce sont des sorties
  nationales : toute l'enquête du 16/12 portait sur le mauvais cinéma. **La bonne source est
  `baraqueville.fr/cinema/`**, et c'est celle que la base a toujours utilisée (0 occurrence de
  `lefauteuilrouge` dans le fichier d'avant-fusion).
  → Les deux conclusions du 16/12 tombent : **aucune fiche à 5 € n'était à retirer** (recherche « goûter » sur
  les 503 fiches : 15 résultats, **zéro à Baraqueville** ; les prix y étaient « Tarifs du cinéma municipal »),
  et **le ciné-goûter existe** : « **À la poursuite de l'Affreunard** », mercredi **13/01/2027 à 14 h 30**,
  **5 € pour petits et grands dès 3 ans** (3 courts-métrages, 44 min) — le **seul tarif publié** de toute la
  programmation. ⚠️ son lien recycle un vieux slug (`/cinema/cine-gouter-le-monde-a-lenvers/`), affiche et
  texte sont bien ceux de l'Affreunard. **L'API AlloCiné de la salle est `theater-W2121`** (et non W1200, qui
  est le CGR de Rodez) : programmation recoupée séance par séance, **accord parfait sur 23 dates jusqu'au
  31/01** ; **41 dates interrogées du 01/02 au 08/03, toutes vides**.
- **⚠️ Piège nouveau et coûteux : une commune fusionnée peut avoir un bourg en zone et l'autre hors zone.**
  Le **Laissac Biathlon Trail du 17/01** a de vraies courses enfants gratuites (800 m éveil athlé 10 h 15,
  1 500 m poussins 10 h 25, sprint benjamins 9 h 30, mass start minimes 10 h, `biathlon-trail.fr`), mais le
  départ est à la salle des fêtes de **Sévérac-l'Église** — le site écrit lui-même « ~25 km à l'est de Rodez »,
  Nominatim donne **21,9 km**. L'agent A l'a émis sous `city = Laissac-Séverac-l'Église`, ce qui le faisait
  passer pour le bourg de **Laissac** (19,8 km, en zone) ; l'agent F l'avait écarté de lui-même.
  **Écarté. Géocoder le LIEU, jamais la commune.**
- **`merge.py` : 41 disparitions, 7 écrasements, 41 restaurations, 470 champs réappliqués, 135 `source_checked`
  réécrasés.** Le bilan reste strictement prévisible et `pertes.py` l'attrape intégralement. **Les 7 écrasements
  sont tous des paires du même jour au même endroit**, et **5 sur 7 sont les doublés du stade Paul-Lignon et du
  gymnase Frugère** : Fédérale B / Fédérale 2 des 17/01, 31/01 et 21/02 (13 h 30 écrasé par 15 h 15), N3F
  ROC-Muret / N1M ROC-Montpellier du 27/02, volley R1 féminine 16 h / masculine 19 h du 20/03. Les deux autres :
  le stage MJC macramé 10 h du 28/12 écrasé par le théâtre enfants 14 h, et **le quine de l'ECVD de
  Marcillac-Vallon écrasé par le quine des Restos du Cœur de Rodez** (deux « Salle des fêtes de… », préfixe
  identique sur 12 caractères — exactement le motif annoncé par `qa.py`).
  **Les doublés sportifs du même jour sont donc à vérifier en priorité après chaque fusion.**
- **⚠️ `reconcile.py` : ne pas oublier le champ `date` lui-même.** La réconciliation des champs listée à
  l'étape 4 de la procédure (`time`, `end_time`, `end_date`, `age_min`…) **ne mentionne pas `date`**, et
  `merge.py` ne le réécrit jamais puisqu'il n'est pas vide. **3 corrections de date ont ainsi failli être
  perdues** cette semaine (Téléthon de Pont-de-Salars, quine de l'école privée d'Agen-d'Aveyron, expo Dropy).
  **Ajouter `date` à la liste des champs à comparer.**
- **Motif de perte le plus coûteux : toujours « deux agents, deux id ».** 5 paires cette fois, toutes
  rattrapées **avant** la fusion par un contrôle « même jour + même heure + même ville + titre ≥ 0,55 »
  croisé avec la base (quine de l'APEL Sainte-Angèle, Nuit de la lecture de Clairvaux, salon minéraux d'Olemps,
  Trail des Prés Verts, portes ouvertes du collège des Quatre-Saisons). **Faire ce contrôle en amont coûte
  beaucoup moins cher que de réparer après fusion : à systématiser.**
  Et **une fiche-parapluie peut masquer 8 fiches datées** : l'agent C a cru « manquant » le spectacle équestre
  « Le trésor des corsaires » et l'a émis en plage 27→30/12 à 15 h, alors que la base portait déjà les
  **8 séances** (15 h et 18 h du 27 au 30/12). Écartée avant fusion.
- **Arbitrages tranchés cette semaine**
  - **Galette des rois d'Olemps (10/01) : « 8 € adulte / 6 € enfant » est une interprétation non fondée.**
    La fiche officielle donne **deux prix, 8 € et 6 €, tous deux pour « Entrée + galette des Rois + boisson »,
    sans dire à quelle catégorie ils correspondent**. Base conservée. ⚠️ la fiche est enregistrée sous le code
    commune d'**Onet-le-Château** (`TFO12176`) et écrit « Route d'Argent, 12510 Onet-le-Château », alors que la
    salle 7-77 est à **Olemps** (le GPS y tombe) : `city = Olemps` retenu. **`olemps.fr` publie la page de
    l'événement mais ni tarif ni horaire** : la fiche Tourinsoft reste la source.
  - **Trail des Prés Verts (06/03)** : la fiche agglo publiée le **21/12** (lue par A et par F) dit **gratuit** ;
    la base portait « Non communiqué (inscription sur place) ». Corrigé. Inscriptions « prochainement ».
  - **Téléthon de Pont-de-Salars, « Déviation » : déplacé du 24/01 au dimanche 04/04/2027 à 15 h**, salle des
    fêtes (fiche Tourinsoft, deux agents concordants). **Id renommé** (la date de l'id doit suivre celle de
    l'événement). Idem pour le **quine de l'école privée d'Agen-d'Aveyron, passé du 30 au 31/01** avec
    **quine des enfants à 13 h 30** puis adultes à 14 h.
  - **Aubéria redate ses produits en recyclant leur id.** Le produit 24806869 est passé du slug
    `…-mercredi-23-decembre-14h-17h` au slug `…-mercredi-27-janvier-14h-17h` : **l'atelier duo couture du 23/12
    n'existe plus**, il est devenu celui du 27/01. Fiche du 23/12 supprimée. **Vérifier la date dans le slug du
    produit, pas seulement son id.**
  - **Quine de l'APE de Souyri (24/01)** : la mairie de Salles-la-Source l'annonce chez elle, la base le place à
    Marcillac-Vallon. **La fiche officielle Tourinsoft tranche pour Marcillac-Vallon** (« salle des fêtes de
    Marcillac Vallon », GPS 44.4717 / 2.4651). L'agenda de Salles-la-Source ne faisait que relayer une commune
    voisine — comme le fait `moyrazes.fr`.
  - **Atelier Soulages « Une ville en pièces » du 29/12 : la mention COMPLET a disparu** de `rodez.tickeasy.com`
    alors que « Une maison en pièces » (5-7 ans) la garde. Fiche rouverte sans « COMPLET », prix remis à 5 €,
    tag `a-confirmer` (☎ 05 65 73 82 60).
  - **Expo Stefan Rinck : `end_date` au 28/03 confirmée par 3 pages, et l'origine de l'erreur « 11 avril » est
    identifiée** — une fiche Tourinsoft doublon « 500 ANS CLOCHER CATHÉDRALE - Exposition Stefan Rinck »
    (`TFO12202-FMA-20260306092134565`, créée en mars 2026) annonce 11/12/2026 → 11/04/2027, incompatible avec la
    fermeture du musée Fenaille du 30/03 au 10/07/2027.
  - **Doublon « Gabin » du 02/01 au Fauteuil Rouge** (`cinema-gabin_` et `gabin-au-cinema-le-fauteuil-rouge_`) :
    supprimé. Les ids `cinema-scrooge_2026-12-23` et `cinema-gabin_2027-01-03` n'ont pas de doublon.
  - **`rugby-feminin-rodez-mauguio-carnon_2027-03-07` porte le titre « Rodez - Ras Novas RCM/MUC »** : écart de
    slug hérité d'une veille précédente, **pas un écrasement** (l'adversaire a changé, le titre est juste).
    Laissé tel quel : renommer coûterait les favoris sans rien apporter.
- **Sources nouvellement utiles**
  - **`12actu.com/sport/rugby/rodez-rugby/calendrier-resultats?team=rodez-rugby-{m1,m2,f1}-2026&journee=N`** :
    le **JSON-LD `SportsEvent` de la page donne tout le calendrier** (recevant/visiteur et heure locale en
    clair), **y compris pour `f1`**. C'est le remplaçant définitif de `rugbyamateur.fr`, qui ment en WebFetch.
    Horaires 2027 : **Fédérale 2 à 15 h 15, Fédérale B à 13 h 30, et 14 h 15 / 12 h 30 le 21/03.**
    ⚠️ il faut `curl -sSL` **et** `https://www.12actu.com/…` : sans le `www`, 301 vers 0 octet.
  - **`https://www.ville-rodez.fr/uploads/2026/12/DEL2026259-Tarifs-2027.pdf`** — la délibération « Tarifs 2027 »
    du conseil municipal du 16/12, en ligne le 22/12, **clôt une question ouverte depuis 7 veilles** : ALSH ados
    11-17 ans **2 / 2,50 / 4,50 € la demi-journée** pour les Ruthénois selon le quotient familial (hors Rodez
    2,50 / 3 / 5 €), forfait année 35/40/65 € ; Accueil Jeunes cotisation 2 €/an + carte 15 €/an, sorties
    intra-muros 2 €, hors-murs 3 ou 8 € ; maisons de quartier 2 € par activité ; médiathèque-ludothèque
    **gratuite** pour les Ruthénois. **Les délibérations tarifaires de décembre sont donc la route à suivre
    chaque année pour les tarifs jeunesse.**
  - **`AG-2026-0891-ODP-S_spectacles-saison-2027_1er-semestre…pdf`** (corps en image, lu avec `pdftoppm` + Read)
    donne **toute la saison 2027 du 1er semestre de l'Amphithéâtre** : Vive la Magie 19→21/01, Rotary 24→26/02,
    Booder + Goldmen 16→19/03, Légion Étrangère 31/03→02/04, Baldetti/Ladesou 06→09/04, Julien Clerc 20→23/04,
    Moscato 26→28/05. Aucun jeune public hors ce qui est déjà en base, mais **les dates sont sécurisées**.
  - **`onet-le-chateau.fr/wp-json/wp/v2/media?after=…&_fields=date,source_url`** en **WebFetch** (403/418 en
    curl) : c'est par là qu'ont été trouvées les **portes ouvertes du collège des Quatre-Saisons du 16/01**
    (affiche PNG déposée le 18/12). ⚠️ **les images d'`onet-le-chateau.fr` renvoient 403 en curl sauf avec
    `-H "Referer: https://www.onet-le-chateau.fr/"`.**
  - **`brocabrac.fr` : passer par `https://brocabrac.fr/app.php/12/` et `…/app.php/12/<commune>/` en WebFetch.**
    En curl, `/12/...` sert systématiquement la page d'accueil (111 588 o, md5 identique pour `/12/` et
    `/12/rodez/`) et les fiches redirigent en boucle en WebFetch. 13 événements dans tout l'Aveyron sur la période.
  - **`agenda-des-sorties.com/detail.php?id=<id>`** : a remplacé `hexagone-mineral.fr` (sans DNS) pour le
    **salon minéraux d'Olemps** (27/03 10 h-19 h, 28/03 10 h-18 h, 4 € dès 12 ans, gratuit en dessous accompagné).
  - **`baraqueville.fr` pagine de nouveau** : `…/activites/evenements/?jsf=jet-engine:grid-event&pagenum=2`
    (l'ancienne remarque « sert le même fichier » n'est plus vraie). ⚠️ `baraqueville.fr/agenda/page/2/` = 404
    et `baraqueville.fr/agenda-sitemap.xml` = 404 bien qu'il figure à l'index.
  - **`mjcrodez.fr/stages-vacances` énonce enfin la règle** : « **le programme est édité environ trois semaines
    avant les vacances** ». Vacances d'hiver au 06/02/2027 → **publication attendue vers le 15-20 janvier**.
  - **`scorenco.com/basket/clubs/rodez-basket-aveyron-2q0p`** : enfin une route vivante pour **Rodez Basket**
    (classement à jour, 10 journées jouées). Le club s'appelle **Rodez Basket Aveyron**, joue en
    **Pré-Nationale masculine** (et non N3), son site `rodezbasketaveyron.fr` répond 200 mais est figé à
    août 2025. Les matchs sont en JS ; l'API est `https://cache.scorenco.com/api/rest/<endpoint>` + un GraphQL.
    **Piste pour la prochaine veille : extraire l'endpoint du bundle Next.js de scorenco.**
  - **`nuitsdelalecture.fr/api/map/evenement` ne marche qu'avec le `www`** (sans, 301 vers du HTML).
    **5 602 événements** cette semaine (4 669 le 16/12), **4 en zone** : Rodez/Maison du livre 21/01,
    **Rodez/lycée Charles-Carnus 21/01 (nouveau)**, Bozouls 22/01 18 h 30, Clairvaux 23/01. Espalion = 24,2 km.
- **Sources nouvellement bloquées ou dégradées**
  - **`mjcrodez.fr/wordpress/wp-admin/admin-ajax.php?action=loadmore_agenda` est CASSÉ** : il renvoie `["\r\n"]`
    (6 289 octets) pour les pages 1 à 4. Passer par WebFetch sur `/agenda/`.
  - **Deux slugs qui mentent, dans les deux MJC** : `mjcrodez.fr/actualites/stages-et-activites-decouverte-hiver-2026/`
    (`lastmod` 21/12) **sert le contenu de Noël, « Publié le 18 novembre 2026 »** ; et chez Onet,
    `/download/mixartvacshiver/` **sert toujours la fiche d'inscription de décembre**. **Toujours lire le corps,
    jamais le slug.**
  - **`upzone360.fr` : connexion coupée en curl et 503 en WebFetch** (3 tentatives) → les **stages d'escalade de
    février sont invérifiables**. À remettre en tête de liste la semaine prochaine.
  - **`alentoor.fr/rodez/agenda/activites-enfants` : 403** aujourd'hui (la rubrique remarchait le 16/12).
  - **`onet-le-chateau.fr/evenements/` est tombé de 37 à 31 fiches** (et de 9 pages à 3) : la liste se vide à
    mesure que les fiches passent. Ce n'est pas une panne, mais la « source la plus riche pour Onet » du REX du
    30/09 ne l'est plus.
  - Nouveaux 502 / sans DNS : `staderodezathletisme.fr`, `rodezbasket.fr`, `rodezbasket.com`,
    `basketballenfrance.ffbb.com`, `v2.basketballenfrance.ffbb.com`, `resultats.ffbb.com`, `occitanie.basketball`,
    `aveyron.basketball`, `basketaveyron.fr`, `api.ffhandball.fr`, `media.ffhandball.fr`, `poneyvillage.fr`,
    `haras-rodez.fr`, `www.haras-rodez.com`, `monastrail.com`, `laissac-biathlon.fr`,
    `trailhivernaldulevezou.fr`, `escapades-creatives.fr` / `escapadescreatives.fr`, `cpie-rouergue.fr`,
    `animamoy.fr`, `agas-lemonastere.fr`, `mirabai.fr`, `archives.aveyron.fr` (Access Denied, comme aveyron.fr),
    `cinefil.com` (403). **TLS cassé** : `traildesruthenes.fr` / `.com` (alert internal error) → passer par Tickrace.
  - `www.ville-rodez.fr/culture-sport-et-loisirs/sport/les-animations-et-evenements-sportifs/` = 404 ;
    le bon chemin est **`/sports-loisirs/sports/evenements-sportifs/`**.
  - **`salleslasource.fr` : connection reset en curl, OK en WebFetch.**
  - **Fiches Tourinsoft expirées en 410 Gone partout** (y compris sur le relais universel) :
    `programmation-culturelle-autour-de-l-exposition-louise-nevelson_…20261002161134591`,
    `mes-vacances-au-musee-soulages_…20261001135720589`, `galerie-les-capucines-exposition-de-eliane-bouvet_…`.
  - ⚠️ **`onet-le-chateau.fr/evenements/` annonce systématiquement les matchs de l'OCF LA VEILLE** de la date du
    calendrier National 2, à 18 h au lieu de 14 h 30/15 h (16/01 vs 17/01, 20/02 vs 21/02, 13/03 vs 14/03,
    20/03 vs 21/03, 10/04 vs 11/04). **Faire foi au calendrier N2, pas à l'agenda municipal.**
  - **« Le P'tit Club » n'a aucune antenne à Rodez** (Caen, Capbreton, Castanet, Laval, Le Mans, Lyon Sud,
    Montpellier, Muret, Pau, Poitiers, Rennes, Soues, Agen, Toulouse Sud, La Rochelle) : **piste à retirer de la
    procédure**, elle fait perdre une recherche chaque semaine.
- **Absences établies avec chiffres (ne pas re-chercher avant la date indiquée)**
  - **Vacances d'hiver (06→22/02) : 8e constat, mais le robinet s'entrouvre.** **Aubéria a publié tout son
    programme janvier-février** — 11 nouvelles fiches, dont 8 dans ou juste après les vacances : duo couture
    27/01, paper kraft 30/01, caleçon jersey 30/01, **« custom tes poches de jean » les 02, 09, 16 et 23/02
    (dès 12 ans, 45 €)**, broderie 10/02, macramé 13/02, café-couture 13/02, quilling 27/02, vitrail 27/02.
    **C'est la première offre datée de février trouvée en 8 semaines, et elle couvre les ados.**
    Partout ailleurs, toujours zéro : MJC de Rodez **301 URL au sitemap, 25 billetteries Mapado dont 17 JPS2
    toutes datées 23→31/12, 0 JPS3, 82 actualités** ; MJC d'Onet **93 fiches, 0 fiche 2027** ;
    Ville de Rodez **133 fiches d'agenda sur 12 pages** ; Rodez Agglo **183 fiches sur 16 pages** ;
    Onet **31 fiches** ; les 3 musées **36 fiches d'agenda et 8 produits de billetterie, 0 atelier
    « Mes vacances au musée »** ; sport **0 stage / 0 porte ouverte / 0 séance d'essai** sur les 222 fiches
    Ville + agglo ; Combelles **affiche limitée aux 21, 22 et 24/12** ; RAF **aucun dossier 2027** (les dossiers
    des années passées sortent tous en mars). **Reprendre le 15-20/01** (règle des trois semaines).
  - **Programmes de janvier des maisons de quartier, centres sociaux, médiathèques et du Patio : 4e veille
    bredouille.** API média de la Ville : **300 derniers médias + 11 requêtes `search=` + filtre
    `media_type=image&after=2026-11-01` (7 images)** → aucun fichier `2027_*`, dernier programme Gourgan
    `2026_GourganDEC-PROG.pdf`, **aucun programme Saint-Éloi jamais publié**. API média d'Onet : **40 fichiers
    depuis le 1er décembre**, aucun Patio ; dernier programme Patio sept.-déc. 2026.
    **Les deux dépôts précédents du programme janvier-mars du Patio datent du 14/01/2026 et du 07/01/2025 :
    re-tester la semaine du 06/01/2027**, en cherchant aussi des JPG.
  - **Pâques 2027 (28/03) : toujours zéro chasse aux œufs**, en zone comme dans tout l'Aveyron — 0 occurrence sur
    **468 fiches 12actu en fenêtre**, 175 fiches du relais agglo, 133 fiches ville-rodez, 31 fiches Onet.
    `ville-rodez.fr/sortir/animations/` écrit toujours « Rendez-vous pour la chasse aux œufs aux Haras »
    **sans date**. **En 2026 l'affiche n'est sortie que le 20/03 → repasser mi-mars.**
  - **Carnavals 2027 : toujours le seul Luc-la-Primaube (13/03, 15 h).** Rodez annonce une déambulation
    **sans date** ; **aucun arrêté `AG-2027-*` n'existe encore** (le registre s'arrête à AG-2026-0897 du 16/12)
    et **les arrêtés carnaval 2026 avaient été pris entre le 22/01 et le 19/02/2026 → repasser fin janvier.**
    Hors zone : Decazeville 22/02, Bournazel 27/02 (25,0 km), Roquefort 26/02.
  - **Galette des rois : exactement 1 en zone** (Olemps 10/01) sur 468 fiches 12actu ; **Chandeleur : 0** dans
    tout l'Aveyron sur les mêmes 468 fiches, 175 fiches du relais agglo et 133 fiches ville-rodez.
  - **Patinoire place de la Cité, grande roue et petit train : ils N'EXISTENT PAS en 2026-2027.** L'appel à
    manifestation d'intérêt de la Ville (`Appel-a-Manifestation-Noel-2026.pdf`, dépouillé) ne porte que sur le
    marché de Noël place Foch et « une grande animation » place d'Armes (= la projection féerique), du 05/12 au
    03/01. Les trois attractions étaient au programme **2025**. **Ne plus les chercher.**
  - **Cirques de passage : 0 chapiteau en zone de janvier à avril** (le Cirque Récré Magic de Salmiech du 23/12
    était le seul). Aucune date Medrano / Zavatta / Pinder / Gruss en Aveyron. **Foire annuelle de Rodez :
    aucune date 2027 publiée.**
  - **Ados 11-15 hors Rodez : toujours 0 e-sport, 0 escape game, 0 atelier vidéo/podcast, 0 programme d'espace
    jeunes** — examinés cette semaine : **194 posts + 48 pages olemps.fr**, **20 posts + 37 pages lemonastere.fr**
    (dont `enfance-et-jeunesse` qui ne renvoie qu'à l'A.G.A.S., site injoignable), **103 posts + 36 pages
    baraqueville.fr** (ses 3 publications « jeunes » de décembre sont des comptes rendus rétrospectifs),
    `sebazac-concoures.fr` en connection reset, **301 URL du sitemap MJC Rodez**, **93 fiches MJC Onet**.
    Nouveautés ados de la semaine : les **4 séances « custom tes poches de jean »** et les **portes ouvertes du
    collège des Quatre-Saisons**. **Mix'Art février : rien** (la page d'Onet est même restée bloquée sur
    « les vacances de printemps du 20 au 30 avril 2026 »).
  - **Aquavallon : 0 animation, 0 nocturne, 0 stage**, y compris pour les vacances d'hiver ; seule la session
    Aquanat 30/11→20/03, inchangée depuis le 09/12.
  - **Heures des N3F du ROC : 14e échec, et c'est documenté** — l'image `2-1536x864.jpg` ne donne que des
    week-ends, la fiche de la Ville écrit « du 9 janvier 2027 au 10 janvier 2027 » sans heure, `ffhandball.fr/api/*`
    rend du HTML 404, scorenco répond « Repos, pas de match à venir ». **La phase 2 (mars-avril) n'est pas
    publiée** : l'affiche s'arrête au 27-28/02. Fiches émises avec `time: null` + `a-confirmer`.
  - **Horaires des visites Famille et Express du musée Soulages : 12e échec, et la preuve est faite.**
    `rodez.tickeasy.com` est un **Vivaticket ASP.NET** (pas un Next.js, donc pas de `/_next/data/`) ; les seuls
    XHR présents dans le HTML et dans les 5 bundles JS (`Products00`, `Tunnel0000`, `Cart000000`, `Familly000`,
    `master_new.js`) sont `/SAPI/CMS0000000/{GetRefreshableModules,AjaxPush}` et
    `/API/<moduleId>/{ClearCart,ReplaceProducts,GetProductUnitPrice,GetAmountWithTheCurrency,GetNotifications,
    FetchUpsellingCrosssellingProducts,CheckCardCode}` — **tous liés au panier**. L'étape « sélection de la
    date » n'est atteignable qu'après un POST panier authentifié. **Ne plus chercher : appeler le 05 65 73 82 60.**
    Gain de passage : visite Famille **16 € visite+entrée, 12 € réduit, 4 € pour les -18 ans**.
  - **24h du Monastrail (10/04, Domaine de Combelles) : backyard ultra, 18 ans minimum, aucune course enfants
    ni animation famille** → **hors périmètre, absence établie, ne plus la suivre.**
  - **Trail des Ruthènes 20-21/02 à Souyri (en zone) : aucune course enfants** (Joker trail sam. 14 h,
    Découverte 8 km sam. 15 h **dès cadets 16-17 ans**, 55/32/22/13 km dim.). ⚠️ **u-trail, trainerday,
    milesrepublic et ultraracecalendar annoncent les 7, 8 ou 9 février : tous faux** — FFA et Tickrace disent
    20-21/02. **Rose de Rodez** : courue le 11/10/2026, rien dans la fenêtre.
- **Croisement Kefesh (23/12)** : **87 fiches à venir, 44 appariées, 43 « manquantes »** ; restreint à la fenêtre
  (`--until 2027-04-14`) : **69 fiches, 44 appariées, 25 manquantes**. Sur ces 25 : **8 étaient déjà en base sous
  un autre titre** (gravure de la Galerie Réplique du 23/12, les 4 stages UpZone du 28/12, carte de vœux du
  Denys-Puech du 03/01, Aurélia, Viva!, et les 3 matchs du RAF), **14 écartées comme adultes** (les
  **8 ateliers dégustation Trinquons** des 13/01, 20/01, 03/02, 17/02, 03/03, 17/03, 07/04 et 14/04, les
  2 visites de torréfaction Litha, la Backyard gourmande, le DJ set de Bichette, la conférence Soulages du
  13/01, le one man show de Laurent Boyer, le Café des Langues du 18/03), et **3 retenues** :
  la **visite insolite « Dropy » de la Saint-Valentin** (14/02, 16 h-17 h, Denys-Puech, gratuit, sans
  réservation), l'**atelier LM Calligraphie du 08/04** (18 h 30-20 h 30, 20 € enfant / 25 € adulte) et les
  **deux rencontres Rodez - Verne Vergt du 11/04** que l'élargissement de la fenêtre faisait entrer.
  - **🔴 Le défaut de `kefesh.py` signalé les 09/12 et 16/12 a cette fois CAUSÉ une perte réelle.** Les visites
    Dropy du **Denys-Puech** s'apparient à la visite Nevelson du **musée Soulages** (fiche longue 17/10→07/03
    avec `dow`, titres à ≥ 0,6) : 4 faux appariements ce jour, et **celui du 14/02 masquait une fiche
    réellement absente de la base**. Le 16/12 c'était sans dégât, plus maintenant.
    **Exiger la concordance du `venue`, ou au moins l'exclure quand les `venue` divergent et que la fiche de
    base est une fiche longue.** Le contrôle « fiche Kefesh appariée dont le lieu diverge » (21 cas, 4 à
    examiner) reste le seul moyen de les voir.
  - **Kefesh normalise tous les coups d'envoi de rugby à 15 h 00 : 6 faux écarts d'un coup.** 12actu confirme
    Fédérale 2 **15 h 15**, Fédérale B **13 h 30**, et **14 h 15 le 21/03** — la base avait raison partout.
    **La règle « ignorer par principe les horaires de match donnés par Kefesh » est confirmée une 5e fois.**
    Kefesh ne donne d'ailleurs **aucune heure** pour les 4 matchs de Ligue 2 (`journée`).
  - **Aubéria, « Journée des enfants » du 23/12 : Kefesh dit 14 h, la base 10 h-18 h — la base a raison.**
    `auberia.fr/product/24989680/` propose des créneaux **de 10 h à 18 h** (pause 13 h-14 h), 10 €, **dès 3 ans**,
    maquillage +5 € et tatouage éphémère +2 € **facturés en caisse**.
  - Rappel toujours valable : **`age_min: 1 / age_max: 15` est la valeur PAR DÉFAUT de Kefesh**, et **Kefesh
    reste fiable sur la commune**, contrairement à alentoor.
- **Anomalie à corriger dans l'application** : **152 fiches sur 400 (38 %) portent `a-confirmer`**, affiché comme
  un badge `#a-confirmer` indistinct des autres tags dans `app.js` (ligne 335). La proportion monte de semaine en
  semaine (33 % le 09/12, 35 % le 16/12, 38 % aujourd'hui) **parce que le dénominateur fond** quand les fiches de
  Noël sortent de la fenêtre, pas parce que la qualité baisse. **Il faudrait les distinguer visuellement**
  (pastille, mention « à confirmer » sur la carte). Seule anomalie applicative connue, inchangée depuis le 02/12.
- **À rechercher explicitement à la prochaine veille** : les **programmes de janvier** du Patio et des maisons de
  quartier (**à partir du 06/01**, API média des deux villes, en cherchant aussi des **JPG**) ; les **stages des
  vacances d'hiver** de la MJC de Rodez (**à partir du 15/01**, règle des trois semaines) et de la MJC d'Onet ;
  les **stages d'escalade de février d'UpZone 360** (site en panne cette semaine) ; la **suite de la
  programmation du Fauteuil Rouge après le 31/01** et le **tarif des séances ordinaires** (05 65 71 11 68 —
  le ciné-goûter du 13/01 à 5 €, lui, est confirmé) ; le **calendrier de Rodez Basket Aveyron** via l'API de
  scorenco (06 65 12 73 30) ; les **heures des N3F** et la **phase 2** du ROC ; les **horaires des visites
  Famille/Express** du musée Soulages (05 65 73 82 60) ; les **arrêtés `AG-2027-*`** (carnaval de Rodez,
  **fin janvier**) ; la **chasse aux œufs aux Haras** (**mi-mars**, lieu déjà connu) ; les **stages de février
  de Combelles** (05 65 77 30 00) et les **animations de Terra Memoria** (05 65 44 69 27, aucune source web
  exploitable) ; l'**ouverture au public et le tarif du « Journal de Maïa » du 23/03** (05 65 67 01 13) ;
  l'**horaire du Trail des Prés Verts** (06/03).
- **Déjà repérés pour la fenêtre suivante (après le 14/04/2027)** : RAF - Clermont 16/04, RAF - Metz 30/04,
  RAF - Saint-Étienne 14/05 ; ROC - US Crauroise 01/05, ROC - Cavigal Nice 29/05 ; N2 Rodez AF 2 - Castanet
  17/04 ; rugby à Arpajon 18/04 (extérieur) ; cabaret impro de la MJC 23/04 et 14/05 ; « Les dimanches du
  Conservatoire » au musée Soulages 25/04, 23/05 et 13/06 ; visite Dropy du 02/05 et **Dropy au Denys-Puech
  jusqu'au 30/05** ; LM Calligraphie 13/05 et 10/06 ; expo « Los Almanos » aux Capucines 11/03→22/04 puis
  « Bleues » 29/04→26/05 ; La Baleine « Made in France » 27/04 (COMPLET), « Nature morte » 20/04, « Maldonne »
  13/05 et « EGO le cachalot » 09/06 ; « L'homme canon » au Théâtre des 2 Points 27/04 ; Trans Aubrac 17-18/04
  (hors zone) ; marché aux puces de Baraqueville 11/04 ; Estivada de Sébazac 23-25/07.
  ⚠️ **le musée Fenaille est fermé du 30/03 au 10/07/2027.**
