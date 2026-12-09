#!/usr/bin/env python3
"""Contrôle de pertes d'après-fusion, à lancer après chaque `merge.py`.

Usage :
    python3 scripts/pertes.py --before <avant.json> [--inputs f1.json f2.json ...] [data/events.json]

Il répond aux trois façons dont `merge.py` abîme les données, toutes constatées chaque semaine :

1. == IDS DISPARUS ==        une fiche de la base qu'aucun agent n'a ré-émise, avalée par une voisine.
                             Chaque ligne doit être une suppression VOULUE.
2. == IDS ECRASES ==         un `id` conservé dont le CONTENU a été remplacé par celui d'une autre fiche
                             (titres avant/après à moins de 0.90 de similarité). Réparation : ev[i] = avant[id].
3. == COMMUNE DE L'ID != city == / == SLUG DE L'ID != title ==
                             signature d'une fusion ratée (préfixe de lieu sur 12 caractères, salles homonymes).
4. == CRENEAUX AVALES ==     deux séances distinctes (horaires ou âges différents) au même endroit le même
                             jour, regroupées par commune + titre à >= 0.75 : on compare le nombre de groupes
                             d'entrée au nombre de survivants.
5. == DOUBLONS DE PLAGE ==   une fiche longue ré-émise avec sa date de début tronquée devient un 2e événement :
                             paires de même commune dont les plages se chevauchent et les titres sont proches.
6. == FINIT AVANT LA FENETRE == `merge.py` garde ce qui finit « après hier » : 2 ou 3 fiches de la veille passent.
"""
import argparse, collections, datetime, difflib, json, pathlib, re, sys, unicodedata


def norm(s):
    s = unicodedata.normalize('NFKD', str(s or '')).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


def ratio(a, b):
    return difflib.SequenceMatcher(None, norm(a), norm(b)).ratio()


def load(path):
    d = json.loads(pathlib.Path(path).read_text(encoding='utf-8'))
    return d['events'] if isinstance(d, dict) else d


def end_of(e):
    return e.get('end_date') or e['date']


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('events', nargs='?', default='data/events.json')
    ap.add_argument('--before', required=True, help='copie de data/events.json prise avant la fusion')
    ap.add_argument('--inputs', nargs='*', default=[], help='fichiers de collecte passés à merge.py')
    ap.add_argument('--from', dest='dfrom', help='début de la fenêtre (défaut : aujourd\'hui)')
    args = ap.parse_args()

    dfrom = args.dfrom or str(datetime.date.today())
    after = load(args.events)
    before = load(args.before)
    inputs = []
    for f in args.inputs:
        try:
            inputs += load(f)
        except Exception as exc:                                    # noqa: BLE001
            print(f'!! {f} illisible : {exc}', file=sys.stderr)

    by_id_after = {e['id']: e for e in after}
    by_id_before = {e['id']: e for e in before}
    by_id_input = {}
    for e in inputs:
        by_id_input.setdefault(e.get('id'), e)
    problemes = 0

    # 1. ids disparus (seulement ceux encore à venir : le reste est une sortie de fenêtre normale)
    perdus = [e for i, e in by_id_before.items() if i not in by_id_after and end_of(e) >= dfrom]
    perdus += [e for i, e in by_id_input.items() if i and i not in by_id_after and end_of(e) >= dfrom
               and i not in by_id_before]
    print(f'== IDS DISPARUS == ({len(perdus)}) — chaque ligne doit être une suppression voulue')
    for e in sorted(perdus, key=lambda x: x['date']):
        d = 'base' if e['id'] in by_id_before else 'collecte'
        print(f"  [{d}] {e['date']} {e.get('time') or '--'} | {e['id']} | {e['title']} | {e['venue']}, {e['city']}")
    problemes += len(perdus)

    # 2. ids écrasés sur place
    print(f'\n== IDS ECRASES == (titre avant/après < 0.90)')
    n = 0
    for i, e in by_id_after.items():
        src = by_id_before.get(i)
        if src and ratio(src['title'], e['title']) < 0.90:
            n += 1
            print(f"  {i}\n      avant : {src['title']} | {src['venue']}, {src['city']} | {src.get('time')}"
                  f"\n      apres : {e['title']} | {e['venue']}, {e['city']} | {e.get('time')}")
    print(f'  → {n} cas')
    problemes += n

    # 3. cohérence de l'id
    print('\n== COMMUNE DE L\'ID != city ==')
    n = 0
    for e in after:
        parts = e['id'].split('_')
        if len(parts) == 3 and parts[2] and parts[2] != norm(e['city']):
            n += 1
            print(f"  {e['id']} → city={e['city']}")
    print(f'  → {n} cas')
    problemes += n

    print('\n== SLUG DE L\'ID != title == (ratio < 0.55)')
    n = 0
    for e in after:
        slug = e['id'].split('_')[0]
        if ratio(slug, norm(e['title'])[:60]) < 0.55:
            n += 1
            print(f"  r={ratio(slug, norm(e['title'])[:60]):.2f} {e['id']}  ←→  {e['title']}")
    print(f'  → {n} cas')
    problemes += n

    # 4. créneaux avalés : groupes (commune, date, titre ~) d'entrée vs survivants
    if inputs:
        print('\n== CRENEAUX AVALES == (groupes commune+date+titre~0.75 : entrée vs sortie)')
        groups = collections.defaultdict(list)
        for e in inputs:
            if not (dfrom <= e['date']):
                continue
            key = (norm(e['city']), e['date'])
            placed = False
            for g in groups[key]:
                if ratio(g[0]['title'], e['title']) >= 0.75:
                    g.append(e)
                    placed = True
                    break
            if not placed:
                groups[key].append([e])
        n = 0
        for (city, date), gs in sorted(groups.items()):
            for g in gs:
                # un groupe d'entrée = autant de séances distinctes qu'il y a de (time, age_min) distincts
                slots = {(x.get('time'), x.get('age_min')) for x in g}
                if len(slots) < 2:
                    continue
                surv = [e for e in after if e['date'] == date and norm(e['city']) == city
                        and ratio(e['title'], g[0]['title']) >= 0.6]
                if len(surv) < len(slots):
                    n += 1
                    print(f"  {date} {city} | {g[0]['title'][:55]} : {len(slots)} séances attendues, "
                          f"{len(surv)} survivantes")
                    for x in sorted(g, key=lambda y: (y.get('time') or '')):
                        print(f"      attendu {x.get('time') or '--'} ({x.get('age_min')}-{x.get('age_max')}) {x['title'][:70]}")
                    for x in sorted(surv, key=lambda y: (y.get('time') or '')):
                        print(f"      present {x.get('time') or '--'} ({x.get('age_min')}-{x.get('age_max')}) {x['title'][:70]}")
        print(f'  → {n} cas')
        problemes += n

    # 5. doublons de plage
    print('\n== DOUBLONS DE PLAGE == (même commune, plages qui se chevauchent, titres ~0.72)')
    n = 0
    for a_i in range(len(after)):
        for b_i in range(a_i + 1, len(after)):
            a, b = after[a_i], after[b_i]
            if norm(a['city']) != norm(b['city']):
                continue
            if not (a['date'] <= end_of(b) and b['date'] <= end_of(a)):
                continue
            if a['date'] == b['date'] and (a.get('time') or '') != (b.get('time') or ''):
                continue   # deux séances du même jour : légitime
            if ratio(a['title'], b['title']) >= 0.72:
                n += 1
                print(f"  r={ratio(a['title'], b['title']):.2f}\n      {a['id']} {a['date']}..{a.get('end_date') or ''} {a.get('time') or '--'} | {a['title']}"
                      f"\n      {b['id']} {b['date']}..{b.get('end_date') or ''} {b.get('time') or '--'} | {b['title']}")
    print(f'  → {n} cas')
    problemes += n

    # 6. fiches terminées avant la fenêtre
    tardifs = [e for e in after if end_of(e) < dfrom]
    print(f'\n== FINIT AVANT LA FENETRE ({dfrom}) == ({len(tardifs)})')
    for e in sorted(tardifs, key=lambda x: end_of(x)):
        print(f"  {e['date']}..{e.get('end_date') or ''} | {e['id']}")
    problemes += len(tardifs)

    print(f'\n{len(after)} événements en sortie, {problemes} points à examiner.')


if __name__ == '__main__':
    main()
