# Aree canon prese esattamente da HOLOMAP (eras.json): niente fusioni, niente smussature; i buchi restano (anelli interni).
import json
from shapely.geometry import Polygon
from shapely.ops import unary_union

def rings_of(mp):
    "mp: {'polys': [[ext, hole, ...], ...]} -> lista di poligoni come liste di anelli"
    return mp['polys'] if isinstance(mp, dict) and mp.get('polys') else []

def enc_rings(polys, tol=0.25):
    out = []
    for pg in polys:
        if not pg or len(pg[0]) < 3: continue
        P = Polygon(pg[0], [h for h in pg[1:] if len(h) >= 3])
        if not P.is_valid: P = P.buffer(0)
        geoms = P.geoms if hasattr(P, 'geoms') else [P]
        for g in geoms:
            if g.area < 20: continue
            g = g.simplify(tol, preserve_topology=True)
            out.append([[round(x, 2), round(y, 2)] for x, y in g.exterior.coords])
            out += [[[round(x, 2), round(y, 2)] for x, y in r.coords] for r in g.interiors if Polygon(r).area > 10]
    if not out: return None
    return out[0] if len(out) == 1 else out

def union_rings(polys):
    gs = []
    for pg in polys:
        if not pg or len(pg[0]) < 3: continue
        P = Polygon(pg[0], [h for h in pg[1:] if len(h) >= 3]).buffer(0)
        gs.append(P)
    if not gs: return []
    U = unary_union([g.buffer(4, join_style=1) for g in gs]).buffer(-4, join_style=1)
    res = []
    for g in (U.geoms if hasattr(U, 'geoms') else [U]):
        res.append([list(g.exterior.coords)] + [list(r.coords) for r in g.interiors if Polygon(r).area > 300])
    return res

def build(E):
    "Restituisce (AREAS, gruppi) per Alta Repubblica e Guerre dei Cloni"
    A = {}
    hr = E['hr']
    NAMES = {'y': 'Repubblica Galattica', 'h': 'Spazio Hutt', 'a': 'Annessi alla Repubblica',
             'p': 'Presenza della Repubblica', 'c': 'Territori colonizzati', 'f': 'Frontiera Galattica'}
    cols = dict(hr['cols']); cols.setdefault('y', hr['hrCol']); cols.setdefault('f', hr['frCol'])
    for k, ph in enumerate(hr['rep']['ph']):
        for q in 'yhapcf':
            if q in ph:
                e = enc_rings(union_rings(rings_of(ph[q])))
                if e: A[f'hr{k}{q}'] = {'name': NAMES[q], 'note': 'confini di HOLOMAP', 'col': cols[q], 'poly': e}
    for bk in hr['oz']['blocks']:
        e = enc_rings(union_rings(bk['polys']))
        if e: A[f'oz{bk["k"]}'] = {'name': 'Zona di Occlusione, ' + bk['year'], 'note': 'confini di HOLOMAP', 'col': bk['color'], 'poly': e}
    cw = E['cw']
    for i, ph in enumerate(cw['ph']):
        for q in 'rcxhn':
            if q in ph:
                e = enc_rings(union_rings(rings_of(ph[q])))
                if e: A[f'cw{i+1}{q}'] = {'name': cw['names'][q], 'note': 'confini di HOLOMAP', 'col': cw['cols'][q], 'poly': e}
    gw = E['gcw']
    for i, ph in enumerate(gw['ph']):
        for q in 'eh':
            if q in ph:
                e = enc_rings(union_rings(rings_of(ph[q])))
                if e: A[f'gcw{i+1}{q}'] = {'name': gw['names'][q], 'note': 'confini di HOLOMAP', 'col': gw['cols'][q], 'poly': e}
    # Repubblica prima della secessione: unione di Repubblica, Confederazione, contesi e neutrali (fase 1)
    ph = cw['ph'][0]
    e = enc_rings(union_rings([p for q in 'rcxn' for p in rings_of(ph[q])]))
    A['prerep'] = {'name': 'Repubblica Galattica', 'note': 'stima: unione dei territori della carta delle Guerre dei Cloni', 'col': cw['cols']['r'], 'poly': e}
    return A
