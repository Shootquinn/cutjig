# Step 22.6a Engineer: shared reader for integrate_build.FCMacro and integrate_check.FCMacro.
# Walks a FreeCAD document made by the STEP importer and lists every body with its tree path and global shape.
import FreeCAD as App

def _col(o):
    try:
        vo = o.ViewObject
        dc = [tuple(round(c, 4) for c in x[:3]) for x in vo.DiffuseColor]
        u = sorted(set(dc))
        return {'n_face_colours': len(dc), 'unique': u[:6], 'n_unique': len(u), 'transparency': int(getattr(vo, 'Transparency', 0)),
                'visible': bool(vo.Visibility)}
    except Exception as e:
        return {'error': str(e)}

def walk(doc, with_colour=True):
    """Return (bodies, nodes). bodies: list of dict(path, label, name, type, shape[global]). nodes: list of (path, type, n_children)."""
    bodies = []; nodes = []
    def rec(o, P, path):
        t = o.TypeId
        if t == 'App::Link':
            tgt = o.LinkedObject
            nodes.append(('/'.join(path + [o.Label]), 'App::Link->' + tgt.TypeId, 0))
            P2 = P.multiply(o.LinkPlacement)
            if tgt.TypeId in ('App::Part', 'App::LinkGroup'):
                kids = tgt.Group if tgt.TypeId == 'App::Part' else tgt.ElementList
                for k in kids: rec(k, P2.multiply(tgt.Placement) if tgt.TypeId == 'App::Part' else P2, path + [o.Label])
            else:
                s = tgt.Shape.copy(); s.Placement = P2.multiply(tgt.Placement.inverse()).multiply(s.Placement) if False else P2.multiply(App.Placement())
                # linked leaf: shape of the target without its own placement, placed by the link chain
                s = tgt.Shape.copy(); s.Placement = P2
                bodies.append({'path': '/'.join(path), 'label': o.Label, 'name': o.Name, 'type': 'App::Link', 'shape': s, 'obj': tgt})
            return
        if t in ('App::Part', 'App::LinkGroup'):
            kids = o.Group if t == 'App::Part' else o.ElementList
            nodes.append(('/'.join(path + [o.Label]), t, len(kids)))
            P2 = P.multiply(o.Placement)
            for k in kids: rec(k, P2, path + [o.Label])
            return
        if hasattr(o, 'Shape') and not o.Shape.isNull():
            s = o.Shape.copy(); s.Placement = P.multiply(o.Placement)
            bodies.append({'path': '/'.join(path), 'label': o.Label, 'name': o.Name, 'type': t, 'shape': s, 'obj': o})
    roots = [o for o in doc.RootObjects if o.TypeId in ('App::Part', 'App::Link', 'App::LinkGroup') or (hasattr(o, 'Shape') and not o.Shape.isNull())]
    roots = [o for o in roots if not any(p.TypeId in ('App::Part', 'App::LinkGroup', 'App::Link') for p in o.InList)]
    for r in roots: rec(r, App.Placement(), [])
    return bodies, nodes

def measure(b, with_colour=True):
    s = b['shape']; bb = s.BoundBox
    try: ob = s.optimalBoundingBox(True, False)
    except Exception: ob = bb
    d = {'path': b['path'], 'label': b['label'], 'name': b['name'], 'type': b['type'], 'shapetype': s.ShapeType, 'solids': len(s.Solids),
         'faces': len(s.Faces), 'valid': bool(s.isValid())}
    if s.Solids:
        c = s.CenterOfMass if hasattr(s, 'CenterOfMass') else None
        if c is None:
            v = sum(x.Volume for x in s.Solids); c = App.Vector()
            for x in s.Solids: c = c + x.CenterOfMass * (x.Volume / v)
        d.update({'vol': s.Volume, 'com': [c.x, c.y, c.z]})
    else:
        d.update({'vol': 0.0, 'com': [0, 0, 0], 'area': s.Area})
    vs = [v.Point for v in s.Vertexes]
    d.update({'nv': len(vs), 'ne': len(s.Edges), 'elen': sum(e.Length for e in s.Edges),
              'vsum': [sum(p.x for p in vs), sum(p.y for p in vs), sum(p.z for p in vs)], 'vsq': sum(p.x * p.x + p.y * p.y + p.z * p.z for p in vs)})
    d['bbox'] = [ob.XMin, ob.YMin, ob.ZMin, ob.XMax, ob.YMax, ob.ZMax]
    if with_colour: d['colour'] = _col(b['obj'])
    return d
