"""
Circuit-level simulation of the rotated qudit surface code (prime dimension q),
memory-Z experiment, with a charge-aware iterated matching decoder.

Dossier HD-001, chapter 2 (working).  Everything here is checkable: the q = 2
case must reproduce the known ~0.7% circuit-level threshold of the qubit
surface code under uniform depolarizing noise with MWPM.

Code
  * Data qudits on an L x L grid; plaquette stabilisers on a checkerboard,
    weight-2 boundary plaquettes (X-type on top/bottom, Z-type on left/right).
  * Z-plaquette coefficients: +1 on its left column, -1 on its right column.
    X-plaquette coefficients: +1 on its top row, -1 on its bottom row.
    Any X and Z plaquette sharing two qudits then commute for every q.

Circuit (one round), non-interleaved so it is valid for any gate order:
  1. data idle depolarizing (p)
  2. reset ancillas (+ reset error p); Fourier on X ancillas (+ p)
  3. 4 layers of SUM^c data -> Z-ancilla        (+ two-qudit depolarizing p)
  4. 4 layers of SUM^c X-ancilla -> data        (+ two-qudit depolarizing p)
  5. inverse Fourier on X ancillas (+ p); measure all ancillas in Z (+ flip p)
  Final: measure all data in Z (+ flip p).
Noise is uniform circuit-level depolarizing generalised to qudits: a faulty
location suffers a uniformly random non-identity generalised Pauli X^a Z^b
(on one or two qudits); a faulty measurement shifts the outcome by a uniform
non-zero amount.

Simulation is a Pauli-frame simulation (exact for Pauli noise in Clifford
circuits).  Propagation rules (mod q):
  SUM^c (control i, target j):  x_j += c x_i ;  z_i -= c z_j
  F   : (x, z) -> (-z, x)        F^-1 : (x, z) -> (z, -x)
"""
import numpy as np
import pymatching
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra


# ---------------------------------------------------------------- layout
class Layout:
    def __init__(self, L, x_order=("TL", "TR", "BL", "BR")):
        self.L = L
        self.data = {(i, j): k for k, (i, j) in enumerate((i, j) for j in range(L) for i in range(L))}
        n = len(self.data)
        self.xstab, self.zstab = [], []   # list of (anc_index, [(data, coef, corner)])
        idx = n
        for j in range(-1, L):
            for i in range(-1, L):
                corners = {"TL": (i, j), "TR": (i + 1, j), "BL": (i, j + 1), "BR": (i + 1, j + 1)}
                inside = {k: v for k, v in corners.items() if v in self.data}
                isx = (i + j) % 2 == 0
                if len(inside) == 4:
                    pass
                elif len(inside) == 2:
                    # boundary plaquettes: X on top/bottom, Z on left/right
                    if isx and not (j == -1 or j == L - 1):
                        continue
                    if (not isx) and not (i == -1 or i == L - 1):
                        continue
                    if (j in (-1, L - 1)) and (i in (-1, L - 1)):
                        continue
                else:
                    continue
                terms = []
                for name, pos in inside.items():
                    if isx:
                        coef = 1 if name in ("TL", "TR") else -1
                    else:
                        coef = 1 if name in ("TL", "BL") else -1
                    terms.append((self.data[pos], coef, name))
                (self.xstab if isx else self.zstab).append((idx, terms))
                idx += 1
        self.n = idx
        self.ndata = n
        self.x_order = x_order
        self.z_order = ("TL", "BL", "TR", "BR")


# ---------------------------------------------------------------- linear algebra mod q
def rank_mod(M, q):
    M = M.copy() % q
    r = 0
    rows, cols = M.shape
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if M[i, c] % q:
                piv = i; break
        if piv is None:
            continue
        M[[r, piv]] = M[[piv, r]]
        inv = pow(int(M[r, c]), -1, q)
        M[r] = (M[r] * inv) % q
        for i in range(rows):
            if i != r and M[i, c]:
                M[i] = (M[i] - M[i, c] * M[r]) % q
        r += 1
    return r


def nullspace_mod(M, q):
    """Basis of {v : M v = 0 mod q}."""
    M = M.copy() % q
    rows, cols = M.shape
    piv_cols, r = [], 0
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if M[i, c] % q:
                piv = i; break
        if piv is None:
            continue
        M[[r, piv]] = M[[piv, r]]
        inv = pow(int(M[r, c]), -1, q)
        M[r] = (M[r] * inv) % q
        for i in range(rows):
            if i != r and M[i, c]:
                M[i] = (M[i] - M[i, c] * M[r]) % q
        piv_cols.append(c); r += 1
    free = [c for c in range(cols) if c not in piv_cols]
    basis = []
    for f in free:
        v = np.zeros(cols, dtype=np.int64); v[f] = 1
        for k, pc in enumerate(piv_cols):
            v[pc] = (-M[k, f]) % q
        basis.append(v)
    return basis


def checks(lay, q):
    n = lay.ndata
    Hx = np.zeros((len(lay.xstab), n), dtype=np.int64)
    Hz = np.zeros((len(lay.zstab), n), dtype=np.int64)
    for r, (_, t) in enumerate(lay.xstab):
        for d, c, _ in t: Hx[r, d] = c % q
    for r, (_, t) in enumerate(lay.zstab):
        for d, c, _ in t: Hz[r, d] = c % q
    assert not ((Hx @ Hz.T) % q).any(), "X and Z checks do not commute"
    k = n - rank_mod(Hx, q) - rank_mod(Hz, q)
    assert k == 1, f"expected 1 logical qudit, got {k}"
    # Z logical: in kernel of Hx, not in rowspace of Hz; choose minimum weight among a few
    base_rank = rank_mod(Hz, q)
    best = None
    for v in nullspace_mod(Hx, q):
        if rank_mod(np.vstack([Hz, v]), q) > base_rank:
            if best is None or np.count_nonzero(v) < np.count_nonzero(best):
                best = v
    # prefer a straight line if available: try each row and column with +-1 patterns
    return Hx, Hz, best % q


# ---------------------------------------------------------------- circuit
def build_ops(lay, rounds):
    """List of ops. Noise ops carry a tag; probabilities are applied at run time."""
    ops = []
    zanc = [a for a, _ in lay.zstab]
    xanc = [a for a, _ in lay.xstab]
    anc = zanc + xanc
    data = list(range(lay.ndata))
    for r in range(rounds):
        ops.append(("DEP1", data))
        ops.append(("R", anc))
        ops.append(("DEP1", anc))
        ops.append(("F", xanc))
        ops.append(("DEP1", xanc))
        for corner in lay.z_order:
            layer = [(d, a, c) for a, t in lay.zstab for d, c, nm in t if nm == corner]
            ops.append(("SUM", layer))
            ops.append(("DEP2", [(c, t) for c, t, _ in layer]))
        for corner in lay.x_order:
            layer = [(a, d, c) for a, t in lay.xstab for d, c, nm in t if nm == corner]
            ops.append(("SUM", layer))
            ops.append(("DEP2", [(c, t) for c, t, _ in layer]))
        ops.append(("Fi", xanc))
        ops.append(("DEP1", xanc))
        ops.append(("M", anc, r))
    ops.append(("M", data, rounds))
    return ops


class Experiment:
    def __init__(self, L, q, rounds=None, x_order=("TL", "TR", "BL", "BR")):
        self.L, self.q = L, q
        self.rounds = rounds if rounds is not None else L
        self.lay = Layout(L, x_order)
        self.Hx, self.Hz, self.zlog = checks(self.lay, q)
        self.ops = build_ops(self.lay, self.rounds)
        lay = self.lay
        self.zanc = [a for a, _ in lay.zstab]
        self.nz = len(self.zanc)
        self.ndet = self.nz * (self.rounds + 1)
        self._build_graph()

    # -------------------------------------------------- frame simulation
    def run(self, S, p, rng, inject=None):
        """Returns detector values (S, ndet) and logical values (S,), mod q.
        If inject is given (list per noise-op index of (shot, qudit, comp)), noise p is ignored."""
        q, n = self.q, self.lay.n
        x = np.zeros((S, n), dtype=np.int64)
        z = np.zeros((S, n), dtype=np.int64)
        meas = {}
        k = -1
        for op in self.ops:
            kind = op[0]
            if kind == "R":
                x[:, op[1]] = 0; z[:, op[1]] = 0
            elif kind == "F":
                idx = op[1]; xo = x[:, idx].copy(); x[:, idx] = (-z[:, idx]) % q; z[:, idx] = xo
            elif kind == "Fi":
                idx = op[1]; xo = x[:, idx].copy(); x[:, idx] = z[:, idx]; z[:, idx] = (-xo) % q
            elif kind == "SUM":
                for c, t, coef in op[1]:
                    x[:, t] = (x[:, t] + coef * x[:, c]) % q
                    z[:, c] = (z[:, c] - coef * z[:, t]) % q
            elif kind in ("DEP1", "DEP2", "M"):
                k += 1
                if inject is not None:
                    for shot, qd, comp in inject.get(k, ()):
                        if comp == "x": x[shot, qd] = (x[shot, qd] + 1) % q
                        elif comp == "z": z[shot, qd] = (z[shot, qd] + 1) % q
                        elif comp == "m": x[shot, qd] = (x[shot, qd] + 1) % q   # pre-measure shift
                else:
                    self._noise(kind, op, x, z, p, rng)
                if kind == "M":
                    idx = op[1]
                    meas[op[2]] = x[:, idx].copy()
                    pu = getattr(self, "_pending_undo", None)
                    if inject is None and pu is not None:
                        uidx, sh = pu
                        x[:, uidx] = (x[:, uidx] - sh) % q
                        self._pending_undo = None
                    if inject is not None:   # undo pure measurement shifts so they don't persist
                        for shot, qd, comp in inject.get(k, ()):
                            if comp == "m": x[shot, qd] = (x[shot, qd] - 1) % q
        return self._detectors(meas)

    def _noise(self, kind, op, x, z, p, rng):
        q, S = self.q, x.shape[0]
        if p <= 0:
            return
        if kind == "DEP1":
            idx = np.array(op[1])
            hit = rng.random((S, len(idx))) < p
            if hit.any():
                s, j = np.nonzero(hit)
                v = rng.integers(1, q * q, size=len(s))   # non-identity (a, b)
                a, b = v // q, v % q
                x[s, idx[j]] = (x[s, idx[j]] + a) % q
                z[s, idx[j]] = (z[s, idx[j]] + b) % q
        elif kind == "DEP2":
            pr = np.array(op[1])
            if len(pr) == 0: return
            hit = rng.random((S, len(pr))) < p
            if hit.any():
                s, j = np.nonzero(hit)
                v = rng.integers(1, q ** 4, size=len(s))
                a1, b1, a2, b2 = v // q ** 3, (v // q ** 2) % q, (v // q) % q, v % q
                c, t = pr[j, 0], pr[j, 1]
                x[s, c] = (x[s, c] + a1) % q; z[s, c] = (z[s, c] + b1) % q
                x[s, t] = (x[s, t] + a2) % q; z[s, t] = (z[s, t] + b2) % q
        elif kind == "M":
            idx = np.array(op[1])
            hit = rng.random((S, len(idx))) < p
            self._mshift = np.zeros((S, len(idx)), dtype=np.int64)
            if hit.any():
                s, j = np.nonzero(hit)
                self._mshift[s, j] = rng.integers(1, q, size=len(s))
            x[:, idx] = (x[:, idx] + self._mshift) % q
            # measurement error must not persist on the qudit: stash to undo after recording
            self._pending_undo = (idx, self._mshift)

    def _detectors(self, meas):
        q, R = self.q, self.rounds
        lay = self.lay
        zpos = {a: i for i, a in enumerate(self.zanc)}
        S = meas[0].shape[0]
        nanc = len(self.zanc) + len(lay.xstab)
        det = np.zeros((S, self.ndet), dtype=np.int64)
        prev = np.zeros((S, self.nz), dtype=np.int64)
        for r in range(R):
            cur = meas[r][:, :self.nz]     # Z ancillas are first in anc list
            det[:, r * self.nz:(r + 1) * self.nz] = (cur - prev) % q
            prev = cur
        dm = meas[R]                      # data measurement
        final = np.zeros((S, self.nz), dtype=np.int64)
        for i, (a, t) in enumerate(lay.zstab):
            for d, c, _ in t:
                final[:, i] = (final[:, i] + c * dm[:, d]) % q
        det[:, R * self.nz:] = (final - prev) % q
        logical = (dm @ self.zlog) % q
        return det, logical

    # -------------------------------------------------- matching graph from unit faults
    def _build_graph(self):
        q = self.q
        faults = []      # (op_index_k, qudit, comp)
        k = -1
        for op in self.ops:
            if op[0] == "DEP1":
                k += 1
                for qd in op[1]:
                    faults += [(k, qd, "x"), (k, qd, "z")]
            elif op[0] == "DEP2":
                k += 1
                for c, t in op[1]:
                    faults += [(k, c, "x"), (k, c, "z"), (k, t, "x"), (k, t, "z")]
            elif op[0] == "M":
                k += 1
                for qd in op[1]:
                    faults.append((k, qd, "m"))
        inject = {}
        for s, (kk, qd, comp) in enumerate(faults):
            inject.setdefault(kk, []).append((s, qd, comp))
        det, logi = self.run(len(faults), 0.0, None, inject=inject)
        self.unit_det, self.unit_log, self.faults = det, logi, faults
        # edges: support size 1 or 2, charge-conserving
        B = self.ndet           # boundary node
        edges = {}
        self.hyper = 0
        for s in range(len(faults)):
            sup = np.nonzero(det[s])[0]
            if len(sup) == 0:
                continue
            if len(sup) > 2:
                self.hyper += 1
                continue
            if len(sup) == 2:
                u, v = sup
                ru, rv = det[s, u], det[s, v]
                if (ru + rv) % q:
                    self.hyper += 1      # not charge-conserving; skip as edge
                    continue
            else:
                u, v = sup[0], B
                ru = det[s, u]
            # orient so a unit of flow u->v puts +1 at u, -1 at v; logical per unit flow
            inv = pow(int(ru), -1, q)
            lpu = (int(logi[s]) * inv) % q
            key = (u, v)
            e = edges.setdefault(key, {"n": 0, "l": {}})
            e["n"] += 1
            e["l"][lpu] = e["l"].get(lpu, 0) + 1
        self.edges = edges

    def set_p(self, p):
        """Weights from per-component marginal probabilities."""
        q = self.q
        pc = p * (1 - 1 / q)            # prob. a given component is non-zero
        B = self.ndet
        m = pymatching.Matching()
        rows, cols, wts = [], [], []
        self.edge_l = {}
        self.matching_weight = {}
        for (u, v), e in self.edges.items():
            n = e["n"]
            pe = 1 - (1 - pc) ** n
            pe = min(max(pe, 1e-12), 0.499)
            w = np.log((1 - pe) / pe)
            lpu = max(e["l"], key=e["l"].get)      # dominant logical value per unit flow
            self.edge_l[(u, v)] = lpu
            self.matching_weight[(u, v)] = w
            if v == B:
                m.add_boundary_edge(u, weight=w, merge_strategy="smallest-weight")
            else:
                m.add_edge(u, v, weight=w, merge_strategy="smallest-weight")
            rows += [u, v]; cols += [v, u]; wts += [w, w]
        self.matching = m
        N = B + 1
        G = csr_matrix((wts, (rows, cols)), shape=(N, N))
        dist, pred = dijkstra(G, directed=True, return_predecessors=True)
        self.dist, self.pred = dist, pred
        # signed logical along shortest path s->t (per unit flow s->t)
        lp = np.zeros((N, N), dtype=np.int64)
        order = np.argsort(dist, axis=1)
        for s in range(N):
            for t in order[s]:
                if t == s or pred[s, t] < 0:
                    continue
                a = pred[s, t]
                if (a, t) in self.edge_l:
                    step = self.edge_l[(a, t)]
                else:
                    step = (-self.edge_l[(t, a)]) % q
                lp[s, t] = (lp[s, a] + step) % q
        self.lpath = lp

    # -------------------------------------------------- decoder
    def decode(self, det):
        q, B = self.q, self.ndet
        out = np.zeros(det.shape[0], dtype=np.int64)
        for s in range(det.shape[0]):
            D = det[s].copy()
            corr = 0
            for _ in range(64):
                nz = np.nonzero(D)[0]
                if len(nz) == 0:
                    break
                syn = np.zeros(B, dtype=np.uint8); syn[nz] = 1
                pairs = self.matching.decode_to_matched_dets_array(syn)
                bpairs = []
                for i, j in pairs:
                    if j < 0:
                        bpairs.append(i); continue
                    if D[i] == 0:
                        continue
                    F = (-D[i]) % q                 # flow i->j of F cancels i
                    corr = (corr + F * self.lpath[i, j]) % q
                    D[j] = (D[j] - F) % q
                    D[i] = 0
                for i in bpairs:
                    if D[i] == 0:
                        continue
                    # charge fusion: a nearer active defect beats the boundary
                    act = np.nonzero(D)[0]
                    act = act[act != i]
                    tgt = B
                    if len(act):
                        k = act[np.argmin(self.dist[i, act])]
                        if self.dist[i, k] < self.dist[i, B]:
                            tgt = k
                    F = (-D[i]) % q
                    corr = (corr + F * self.lpath[i, tgt]) % q
                    if tgt != B:
                        D[tgt] = (D[tgt] - F) % q
                    D[i] = 0
            out[s] = corr
        return out

    def logical_error_rate(self, p, shots, seed=0, batch=2000):
        rng = np.random.default_rng(seed)
        self.set_p(p)
        fails = 0
        done = 0
        while done < shots:
            S = min(batch, shots - done)
            det, logi = self.run(S, p, rng)
            corr = self.decode(det)
            fails += int(np.count_nonzero((logi + corr) % self.q))
            done += S
        return fails / shots


# ---------------------------------------------------------------- exact minimum-weight decoder (MILP)
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix


class MILPDecoder:
    """Minimum-weight Z_q chain with the observed boundary (defect charges):
         min sum_e w_e y_e   s.t.  A f - q k = D (each detector),  0 <= f_e <= (q-1) y_e,
       f integer, y binary, k integer.  Boundary node unconstrained.
       For q = 2 this is exact minimum-weight decoding of the graph."""

    def __init__(self, exp):
        self.e = exp
        q, B = exp.q, exp.ndet
        keys = list(exp.edge_l.keys())
        self.keys = keys
        self.lpu = np.array([exp.edge_l[k] for k in keys], dtype=np.int64)
        m = len(keys)
        A = lil_matrix((B, m))
        for c, (u, v) in enumerate(keys):
            A[u, c] += 1
            if v != B:
                A[v, c] -= 1
        self.A = A.tocsr()
        self.m = m
        # weights from the same per-edge probabilities as matching
        self.w = np.array([exp.matching_weight[k] for k in keys])

    def decode_one(self, D, radius=None):
        q, B, m = self.e.q, self.e.ndet, self.m
        nz = np.nonzero(D)[0]
        if len(nz) == 0:
            return 0
        # restrict to edges whose both ends lie near some defect (graph distance in weight units)
        dist = self.e.dist
        near = np.min(dist[nz][:, :B + 1], axis=0)
        lim = np.max(dist[nz, B]) + 1e-9 if radius is None else radius
        keep_node = near <= lim
        cols = [c for c, (u, v) in enumerate(self.keys) if keep_node[u] and keep_node[v]]
        cols = np.array(cols)
        rows = np.nonzero(keep_node[:B])[0]
        A = self.A[rows][:, cols]
        mc, r = len(cols), len(rows)
        # variables: f (mc), y (mc), k (r)
        nvar = 2 * mc + r
        c = np.concatenate([np.zeros(mc), self.w[cols], np.zeros(r)])
        from scipy.sparse import hstack, identity, csr_matrix as csr
        Aeq = hstack([A, csr((r, mc)), -q * identity(r)])
        beq = D[rows].astype(float)
        Afy = hstack([identity(mc), -(q - 1) * identity(mc), csr((mc, r))])
        cons = [LinearConstraint(Aeq, beq, beq), LinearConstraint(Afy, -np.inf, 0)]
        deg = np.asarray(np.abs(A).sum(axis=1)).ravel()
        lb = np.concatenate([np.zeros(mc), np.zeros(mc), -np.ceil(deg)])
        ub = np.concatenate([np.full(mc, q - 1), np.ones(mc), np.ceil(deg)])
        res = milp(c, constraints=cons, integrality=np.ones(nvar), bounds=Bounds(lb, ub),
                   options={"time_limit": 20})
        if res.x is None:
            return None
        f = np.rint(res.x[:mc]).astype(np.int64)
        return int((-(f @ self.lpu[cols])) % q)   # same convention as matching: success iff logical + returned == 0


class SATDecoder(MILPDecoder):
    """Same minimum-weight problem as MILPDecoder, solved with OR-Tools CP-SAT
    (integer weights = round(100 w))."""
    def decode_one(self, D, radius=None):
        from ortools.sat.python import cp_model
        q, B = self.e.q, self.e.ndet
        nz = np.nonzero(D)[0]
        if len(nz) == 0:
            return 0
        dist = self.e.dist
        near = np.min(dist[nz][:, :B + 1], axis=0)
        lim = np.max(dist[nz, B]) + 1e-9 if radius is None else radius
        keep = near <= lim
        cols = [c for c, (u, v) in enumerate(self.keys) if keep[u] and keep[v]]
        rows = np.nonzero(keep[:B])[0]
        rpos = {r: i for i, r in enumerate(rows)}
        m = cp_model.CpModel()
        f = [m.NewIntVar(0, q - 1, "") for _ in cols]
        y = [m.NewBoolVar("") for _ in cols]
        for fi, yi in zip(f, y):
            m.Add(fi <= (q - 1) * yi)
        terms = [[] for _ in rows]
        for ci, c in enumerate(cols):
            u, v = self.keys[c]
            terms[rpos[u]].append(f[ci])
            if v != B:
                terms[rpos[v]].append(-f[ci])
        for i, r in enumerate(rows):
            deg = len(terms[i])
            k = m.NewIntVar(-deg, deg, "")
            m.Add(sum(terms[i]) - q * k == int(D[r]))
        wint = [int(round(100 * self.w[c])) for c in cols]
        m.Minimize(sum(wi * yi for wi, yi in zip(wint, y)))
        s = cp_model.CpSolver()
        s.parameters.num_workers = 1
        s.parameters.max_time_in_seconds = 20
        st = s.Solve(m)
        if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            return None
        L = sum(s.Value(fi) * int(self.lpu[c]) for fi, c in zip(f, cols))
        return int((-L) % q)


class ClusterMILPDecoder(MILPDecoder):
    """Grow clusters of defects (union-find style) until each cluster is charge-neutral
    or reaches the boundary; then solve the exact minimum-weight problem inside each
    cluster's neighbourhood.  Near-exact and much faster than one global solve."""
    def decode_one(self, D):
        from scipy.sparse.csgraph import connected_components
        q, B = self.e.q, self.e.ndet
        nz = np.nonzero(D)[0]
        if len(nz) == 0:
            return 0
        dist = self.e.dist
        dd = dist[np.ix_(nz, nz)]
        db = dist[nz, B]
        wmin = min(self.w)
        R = wmin
        while True:
            adj = dd <= R
            nc, lab = connected_components(adj, directed=False)
            ok = True
            for c in range(nc):
                mem = lab == c
                if (D[nz[mem]].sum() % q) != 0 and not (R >= db[mem].max()):
                    ok = False; break
            if ok:
                break
            R *= 1.25
        total = 0
        for c in range(nc):
            mem = nz[lab == c]
            touches = bool((dist[mem, B] <= R).any())
            near = np.min(dist[mem][:, :B + 1], axis=0)
            keep = near <= R * 1.0 + 1e-9
            keep[B] = touches
            Dc = np.zeros_like(D); Dc[mem] = D[mem]
            r = self._solve(Dc, keep)
            if r is None:
                return None
            total = (total + r) % q
        return int(total)

    def _solve(self, D, keep):
        q, B = self.e.q, self.e.ndet
        cols = np.array([c for c, (u, v) in enumerate(self.keys) if keep[u] and keep[v]])
        rows = np.nonzero(keep[:B])[0]
        A = self.A[rows][:, cols]
        mc, r = len(cols), len(rows)
        from scipy.sparse import hstack, identity, csr_matrix as csr
        c = np.concatenate([np.zeros(mc), self.w[cols], np.zeros(r)])
        Aeq = hstack([A, csr((r, mc)), -q * identity(r)])
        beq = D[rows].astype(float)
        Afy = hstack([identity(mc), -(q - 1) * identity(mc), csr((mc, r))])
        deg = np.asarray(np.abs(A).sum(axis=1)).ravel()
        lb = np.concatenate([np.zeros(mc), np.zeros(mc), -np.ceil(deg)])
        ub = np.concatenate([np.full(mc, q - 1), np.ones(mc), np.ceil(deg)])
        res = milp(c, constraints=[LinearConstraint(Aeq, beq, beq), LinearConstraint(Afy, -np.inf, 0)],
                   integrality=np.ones(2 * mc + r), bounds=Bounds(lb, ub), options={"time_limit": 20})
        if res.x is None:
            return None
        f = np.rint(res.x[:mc]).astype(np.int64)
        return int((-(f @ self.lpu[cols])) % q)


class HybridDecoder:
    """Matching when every matched pair is charge-neutral (the qubit-like case);
    clustered exact minimum-weight decoding otherwise."""
    def __init__(self, exp):
        self.e = exp
        self.exact = ClusterMILPDecoder(exp)
        self.n_exact = 0

    def decode_one(self, D):
        e, q, B = self.e, self.e.q, self.e.ndet
        nz = np.nonzero(D)[0]
        if len(nz) == 0:
            return 0
        syn = np.zeros(B, dtype=np.uint8); syn[nz] = 1
        pairs = e.matching.decode_to_matched_dets_array(syn)
        corr = 0
        for i, j in pairs:
            if j >= 0 and (D[i] + D[j]) % q != 0:
                self.n_exact += 1
                return self.exact.decode_one(D)
        for i, j in pairs:
            F = (-D[i]) % q
            corr = (corr + F * e.lpath[i, B if j < 0 else j]) % q
        return int(corr)


class SteinerDecoder:
    """Near-exact minimum-weight Z_q decoder by group selection.
    Candidate groups of defects, each with the cheapest tree connecting them:
      * single defect -> boundary                       cost d(i,B)
      * charge-neutral pair                             cost d(i,j)
      * pair -> boundary via a junction node w          cost min_w d(i,w)+d(j,w)+d(w,B)
      * charge-neutral triple via a junction node w     cost min_w sum d(.,w)
    Exact cover of the defects by groups (set partition) solved as a small ILP.
    For q = 2 this reduces to minimum-weight perfect matching with boundary."""

    def __init__(self, exp, pair_cap=None):
        self.e = exp
        self.N = exp.ndet + 1
        self.pair_cap = pair_cap
        self.stats = {"triples_used": 0, "bpairs_used": 0}

    def decode_one(self, D):
        e, q, B = self.e, self.e.q, self.e.ndet
        dist, lp = e.dist, e.lpath
        nz = np.nonzero(D)[0]
        k = len(nz)
        if k == 0:
            return 0
        ch = D[nz] % q
        dB = dist[nz, B]
        cap = 2.0 * dB.max() if self.pair_cap is None else self.pair_cap
        cand_cost, cand_mem, cand_log, cand_kind = [], [], [], []
        # singles
        for a in range(k):
            i = nz[a]
            cand_cost.append(dB[a]); cand_mem.append((a,))
            cand_log.append((-ch[a] * lp[i, B]) % q); cand_kind.append(0)
        dk = dist[np.ix_(nz, nz)]
        for a in range(k):
            for b in range(a + 1, k):
                if dk[a, b] > cap:
                    continue
                i, j = nz[a], nz[b]
                if (ch[a] + ch[b]) % q == 0:
                    cand_cost.append(dk[a, b]); cand_mem.append((a, b))
                    cand_log.append((-ch[a] * lp[i, j]) % q); cand_kind.append(1)
                else:
                    tot = dist[i, :B + 1] + dist[j, :B + 1] + dist[:B + 1, B]
                    w = int(np.argmin(tot))
                    if tot[w] < dB[a] + dB[b] - 1e-9:
                        L = (-ch[a] * lp[i, w] - ch[b] * lp[j, w] + (ch[a] + ch[b]) * lp[w, B]) % q
                        # flow (-ch) from each terminal to w, then net -(-ch_a-ch_b) ... w->B carries -(ch_a+ch_b)
                        L = (-ch[a] * lp[i, w] - ch[b] * lp[j, w] - (ch[a] + ch[b]) * lp[w, B]) % q
                        cand_cost.append(tot[w]); cand_mem.append((a, b))
                        cand_log.append(L); cand_kind.append(2)
        for a in range(k):
            for b in range(a + 1, k):
                if dk[a, b] > cap: continue
                for c in range(b + 1, k):
                    if dk[a, c] > cap or dk[b, c] > cap: continue
                    if (ch[a] + ch[b] + ch[c]) % q: continue
                    i, j, l = nz[a], nz[b], nz[c]
                    tot = dist[i, :B + 1] + dist[j, :B + 1] + dist[l, :B + 1]
                    w = int(np.argmin(tot))
                    L = (-ch[a] * lp[i, w] - ch[b] * lp[j, w] - ch[c] * lp[l, w]) % q
                    cand_cost.append(tot[w]); cand_mem.append((a, b, c))
                    cand_log.append(L); cand_kind.append(3)
        n = len(cand_cost)
        if k == 1:
            return int(cand_log[0])
        A = lil_matrix((k, n))
        for c, mem in enumerate(cand_mem):
            for a in mem: A[a, c] = 1
        res = milp(np.array(cand_cost), constraints=[LinearConstraint(A.tocsr(), 1, 1)],
                   integrality=np.ones(n), bounds=Bounds(0, 1))
        if res.x is None:
            return None
        sel = np.nonzero(res.x > 0.5)[0]
        for c in sel:
            if cand_kind[c] == 3: self.stats["triples_used"] += 1
            if cand_kind[c] == 2: self.stats["bpairs_used"] += 1
        return int(sum(cand_log[c] for c in sel) % q)


_CHUNK = 4096


def _junction_min(groups, dist, N, extra=None):
    """For each row r: min over junction w < N of sum_g dist[groups[g][r], w] (+ extra[w]).
    Computed in row chunks so memory stays bounded; results identical to the dense form."""
    m = len(groups[0]); w = np.empty(m, dtype=np.int64); c = np.empty(m)
    for i0 in range(0, m, _CHUNK):
        sl = slice(i0, i0 + _CHUNK)
        tot = dist[groups[0][sl], :N].copy()
        for g in groups[1:]: tot += dist[g[sl], :N]
        if extra is not None: tot += extra[None, :]
        a = tot.argmin(1); w[sl] = a; c[sl] = tot[np.arange(len(a)), a]
    return w, c


class FastSteinerDecoder(SteinerDecoder):
    """Vectorised SteinerDecoder with pruning:
       pairs/triples only if every pairwise distance <= local_cap (default 4 x the largest
       edge weight) and the group is cheaper than sending its members to the boundary."""
    def __init__(self, exp, local_edges=4):
        super().__init__(exp)
        wmax = max(exp.matching_weight.values())
        self.cap = local_edges * wmax

    def decode_one(self, D):
        e, q, B = self.e, self.e.q, self.e.ndet
        dist, lp = e.dist, e.lpath
        nz = np.nonzero(D)[0]; k = len(nz)
        if k == 0: return 0
        ch = (D[nz] % q).astype(np.int64)
        dB = dist[nz, B]
        if k == 1: return int((-ch[0] * lp[nz[0], B]) % q)
        dk = dist[np.ix_(nz, nz)]
        costs = [dB]; mems = [np.arange(k)[:, None]]; logs = [(-ch * lp[nz, B]) % q]
        mem_lists = [[(a,) for a in range(k)]]
        # pairs
        a_i, b_i = np.triu_indices(k, 1)
        keep = (dk[a_i, b_i] <= self.cap)
        a_i, b_i = a_i[keep], b_i[keep]
        neutral = (ch[a_i] + ch[b_i]) % q == 0
        an, bn = a_i[neutral], b_i[neutral]
        good = dk[an, bn] < dB[an] + dB[bn]
        an, bn = an[good], bn[good]
        pc = dk[an, bn]; pl = (-ch[an] * lp[nz[an], nz[bn]]) % q
        cand = [(dB, [(a,) for a in range(k)], logs[0])]
        cand.append((pc, list(zip(an.tolist(), bn.tolist())), pl))
        # non-neutral pairs to boundary through a junction
        ax, bx = a_i[~neutral], b_i[~neutral]
        if len(ax):
            tot = dist[nz[ax], :B + 1] + dist[nz[bx], :B + 1] + dist[:B + 1, B][None, :]
            w = np.argmin(tot, axis=1); tc = tot[np.arange(len(ax)), w]
            g = tc < dB[ax] + dB[bx] - 1e-9
            ax, bx, w, tc = ax[g], bx[g], w[g], tc[g]
            L = (-ch[ax] * lp[nz[ax], w] - ch[bx] * lp[nz[bx], w] - (ch[ax] + ch[bx]) * lp[w, B]) % q
            cand.append((tc, list(zip(ax.tolist(), bx.tolist())), L))
        # neutral triples
        close = dk <= self.cap
        tri = []
        for a in range(k):
            nb = np.nonzero(close[a, a + 1:])[0] + a + 1
            for bi, b in enumerate(nb):
                cs = nb[bi + 1:]
                cs = cs[close[b, cs]]
                cs = cs[(ch[a] + ch[b] + ch[cs]) % q == 0]
                for c in cs: tri.append((a, b, c))
        if tri:
            T = np.array(tri)
            w, tc = _junction_min([nz[T[:, 0]], nz[T[:, 1]], nz[T[:, 2]]], dist, B + 1)
            g = tc < dB[T[:, 0]] + dB[T[:, 1]] + dB[T[:, 2]]
            T, w, tc = T[g], w[g], tc[g]
            L = (-ch[T[:, 0]] * lp[nz[T[:, 0]], w] - ch[T[:, 1]] * lp[nz[T[:, 1]], w] - ch[T[:, 2]] * lp[nz[T[:, 2]], w]) % q
            cand.append((tc, [tuple(x) for x in T.tolist()], L))
        hx = getattr(self, "_hook_extra", None)
        if hx:
            cand.append((np.array([x[0] for x in hx]), [x[1] for x in hx], np.array([x[2] for x in hx], dtype=np.int64)))
        cost = np.concatenate([c[0] for c in cand]); mem = sum((c[1] for c in cand), [])
        logv = np.concatenate([np.asarray(c[2], dtype=np.int64) for c in cand])
        n = len(cost)
        rows = np.concatenate([np.array(m) for m in mem]); cols = np.repeat(np.arange(n), [len(m) for m in mem])
        A = csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(k, n))
        res = milp(cost, constraints=[LinearConstraint(A, 1, 1)], integrality=np.ones(n), bounds=Bounds(0, 1))
        if res.x is None: return None
        sel = res.x > 0.5
        return int(logv[sel].sum() % q)


class Fast4Decoder(FastSteinerDecoder):
    """FastSteinerDecoder plus (i) charge-neutral 4-groups connected by the cheapest
    two-junction tree over the three ways of splitting them into pairs (a star is
    the special case w1 = w2), and (ii) non-neutral triples sent to the boundary
    through one junction."""
    def decode_one(self, D):
        e, q, B = self.e, self.e.q, self.e.ndet
        if q == 2:
            return super().decode_one(D)
        self._extra = []
        dist, lp = e.dist, e.lpath
        nz = np.nonzero(D)[0]; k = len(nz)
        if k < 3:
            return super().decode_one(D)
        ch = (D[nz] % q).astype(np.int64); dB = dist[nz, B]
        dk = dist[np.ix_(nz, nz)]; close = dk <= self.cap
        N = B + 1
        extra = []
        # non-neutral triples -> boundary
        for a in range(k):
            nb = np.nonzero(close[a, a + 1:])[0] + a + 1
            for bi, b in enumerate(nb):
                for c in nb[bi + 1:]:
                    if not close[b, c] or (ch[a] + ch[b] + ch[c]) % q == 0: continue
                    tot = dist[nz[a], :N] + dist[nz[b], :N] + dist[nz[c], :N] + dist[:N, B]
                    w = int(np.argmin(tot))
                    if tot[w] >= dB[a] + dB[b] + dB[c]: continue
                    s = ch[a] + ch[b] + ch[c]
                    L = (-ch[a] * lp[nz[a], w] - ch[b] * lp[nz[b], w] - ch[c] * lp[nz[c], w] - s * lp[w, B]) % q
                    extra.append((tot[w], (a, b, c), L))
        # neutral 4-groups
        for a in range(k):
            nb = np.nonzero(close[a, a + 1:])[0] + a + 1
            for i1, b in enumerate(nb):
                for i2, c in enumerate(nb[i1 + 1:], start=i1 + 1):
                    if not close[b, c]: continue
                    for d in nb[i2 + 1:]:
                        if not (close[b, d] and close[c, d]): continue
                        if (ch[a] + ch[b] + ch[c] + ch[d]) % q: continue
                        # only irreducible groups: no split into two neutral pairs
                        if (ch[a] + ch[b]) % q == 0 or (ch[a] + ch[c]) % q == 0 or (ch[a] + ch[d]) % q == 0: continue
                        g = (a, b, c, d)
                        if sum(dB[x] for x in g) <= 0: continue
                        best = None
                        W = np.nonzero(np.max(dist[nz[list(g)], :N], axis=0) <= self.cap)[0]
                        if len(W) == 0:
                            continue
                        dWW = dist[np.ix_(W, W)]
                        for (x, y), (u, v) in [((a, b), (c, d)), ((a, c), (b, d)), ((a, d), (b, c))]:
                            f1 = dist[nz[x], W] + dist[nz[y], W]
                            f2 = dist[nz[u], W] + dist[nz[v], W]
                            M = dWW + f2[None, :]
                            w2s = np.argmin(M, axis=1); gv = f1 + M[np.arange(len(W)), w2s]
                            i1 = int(np.argmin(gv)); w1 = int(W[i1]); w2 = int(W[w2s[i1]]); cst = gv[i1]
                            if best is None or cst < best[0]:
                                s = ch[x] + ch[y]
                                L = (-ch[x] * lp[nz[x], w1] - ch[y] * lp[nz[y], w1] - s * lp[w1, w2]
                                     - ch[u] * lp[nz[u], w2] - ch[v] * lp[nz[v], w2]) % q
                                best = (cst, g, L)
                        if best[0] < sum(dB[x] for x in g):
                            extra.append(best)
        self._extra = extra
        return self._solve_with_extra(D, nz, ch, dB, dk, extra)

    def _solve_with_extra(self, D, nz, ch, dB, dk, extra):
        # rebuild the base candidate set by calling the parent with a hook
        self._hook_extra = extra
        try:
            return FastSteinerDecoder.decode_one(self, D)
        finally:
            self._hook_extra = None


class Fast4VDecoder(FastSteinerDecoder):
    """Vectorised version of Fast4Decoder.  Non-neutral triples -> boundary through one
    junction; irreducible neutral 4-groups through the cheaper of a one-junction star and,
    for each pair split, two junctions placed at each pair's own best meeting point
    (an upper bound on the exact two-junction tree)."""
    irreducible_only = True
    _alt = None

    def _two_junction(self, f1, f2, dNN):
        """Heuristic: each pair meets at its own cheapest point; upper bound."""
        m = len(f1); w1 = f1.argmin(1); w2 = f2.argmin(1)
        return f1[np.arange(m), w1] + f2[np.arange(m), w2] + dNN[w1, w2], w1, w2

    def decode_one(self, D):
        e, q, B = self.e, self.e.q, self.e.ndet
        if q == 2:
            return super().decode_one(D)
        dist, lp = e.dist, e.lpath
        nz = np.nonzero(D)[0]; k = len(nz)
        if k < 3:
            return super().decode_one(D)
        ch = (D[nz] % q).astype(np.int64); dB = dist[nz, B]
        close = dist[np.ix_(nz, nz)] <= self.cap
        N = B + 1; dN = dist[nz][:, :N]
        extra = []
        # triples (all, then split neutral / non-neutral)
        tri = []
        for a in range(k):
            nb = np.nonzero(close[a, a + 1:])[0] + a + 1
            for bi, b in enumerate(nb):
                cs = nb[bi + 1:]; cs = cs[close[b, cs]]
                for c in cs: tri.append((a, b, c))
        if tri:
            T = np.array(tri); s = ch[T].sum(1)
            T = T[s % q != 0]; s = s[s % q != 0]
            if len(T):
                w, tc = _junction_min([nz[T[:, 0]], nz[T[:, 1]], nz[T[:, 2]]], dist, N, extra=dist[:N, B])
                g = tc < dB[T].sum(1)
                for (a, b, c), ww, cc, ss in zip(T[g], w[g], tc[g], s[g]):
                    L = (-ch[a] * lp[nz[a], ww] - ch[b] * lp[nz[b], ww] - ch[c] * lp[nz[c], ww] - ss * lp[ww, B]) % q
                    extra.append((cc, (int(a), int(b), int(c)), int(L)))
        # irreducible neutral quadruples
        quad = []
        for a in range(k):
            nb = np.nonzero(close[a, a + 1:])[0] + a + 1
            for i1, b in enumerate(nb):
                for i2 in range(i1 + 1, len(nb)):
                    c = nb[i2]
                    if not close[b, c]: continue
                    ds = nb[i2 + 1:]; ds = ds[close[b, ds] & close[c, ds]]
                    if len(ds) == 0: continue
                    ok = (ch[a] + ch[b] + ch[c] + ch[ds]) % q == 0
                    if self.irreducible_only:
                        ok = ok & ((ch[a] + ch[b]) % q != 0) & ((ch[a] + ch[c]) % q != 0) & ((ch[a] + ch[ds]) % q != 0)
                    for d in ds[ok]: quad.append((a, b, c, d))
        if quad:
            Q = np.array(quad); m = len(Q)
            nQ = nz[Q]
            ws, best = _junction_min([nQ[:, 0], nQ[:, 1], nQ[:, 2], nQ[:, 3]], dist, N)
            bw1 = ws.copy(); bw2 = ws.copy(); bsp = np.zeros(m, dtype=np.int64)
            splits = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
            dk4 = dist[np.ix_(nz, nz)]
            alt = dB[Q].sum(1)
            for (x, y), (u, v) in splits:
                for (s1, s2), (o1, o2) in (((x, y), (u, v)), ((u, v), (x, y))):
                    nn = (ch[Q[:, s1]] + ch[Q[:, s2]]) % q == 0
                    pc = dk4[Q[:, s1], Q[:, s2]]
                    oo = (ch[Q[:, o1]] + ch[Q[:, o2]]) % q == 0
                    alt = np.where(nn, np.minimum(alt, pc + dB[Q[:, o1]] + dB[Q[:, o2]]), alt)
                    alt = np.where(nn & oo, np.minimum(alt, pc + dk4[Q[:, o1], Q[:, o2]]), alt)
            for si, ((x, y), (u, v)) in enumerate(splits):
                for i0 in range(0, m, _CHUNK):
                    sl = slice(i0, i0 + _CHUNK)
                    f1 = dist[nQ[sl, x], :N] + dist[nQ[sl, y], :N]; f2 = dist[nQ[sl, u], :N] + dist[nQ[sl, v], :N]
                    self._alt = alt[sl]
                    c, w1, w2 = self._two_junction(f1, f2, dist[:N, :N])
                    better = c < best[sl]
                    best[sl] = np.where(better, c, best[sl]); bw1[sl] = np.where(better, w1, bw1[sl])
                    bw2[sl] = np.where(better, w2, bw2[sl]); bsp[sl] = np.where(better, si, bsp[sl])
            self._alt = None
            g = best < alt - 1e-9     # alt == sum of boundary costs for irreducible groups
            for qi in np.nonzero(g)[0]:
                (x, y), (u, v) = splits[bsp[qi]]
                M = Q[qi]; w1, w2 = int(bw1[qi]), int(bw2[qi])
                sxy = ch[M[x]] + ch[M[y]]
                L = (-ch[M[x]] * lp[nz[M[x]], w1] - ch[M[y]] * lp[nz[M[y]], w1] - sxy * lp[w1, w2]
                     - ch[M[u]] * lp[nz[M[u]], w2] - ch[M[v]] * lp[nz[M[v]], w2]) % q
                extra.append((best[qi], tuple(int(t) for t in M), int(L)))
        self._hook_extra = extra
        try:
            return FastSteinerDecoder.decode_one(self, D)
        finally:
            self._hook_extra = None


import ctypes as _ct, os as _os
_TJ = None
def _load_tj():
    """C helper for Fast4GDecoder (build once: gcc -O3 -shared -fPIC -o libtj.so tj.c)."""
    global _TJ
    if _TJ is None:
        _TJ = _ct.CDLL(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "libtj.so"))
        _TJ.tj.restype = None
    return _TJ


class Fast4GDecoder(Fast4VDecoder):
    """Fast4VDecoder with every charge-neutral 4-group, not only irreducible ones, and
    the exact two-junction tree for each pair split.  A neutral 4-group that splits into
    two neutral pairs can still be cheaper as one tree whose central segment carries the
    non-zero charge of another split, e.g. qutrit charges {1,1 | 2,2}; for q = 3 no
    irreducible 4-groups exist, so these are the only 4-groups.
    Exactness-preserving pruning: a split is refined only if its lower bound
    min f1 + min f2 beats both the heuristic tree and the cheapest cover of the same four
    defects by singles to the boundary and neutral pairs (a group no cheaper than that
    cover is never needed); junctions are restricted to nodes that can still beat it."""
    irreducible_only = False

    def _two_junction(self, f1, f2, dNN):
        m, N = f1.shape
        r = np.arange(m)
        h1 = f1.argmin(1); h2 = f2.argmin(1)
        c = f1[r, h1] + f2[r, h2] + dNN[h1, h2]; w1 = h1.copy(); w2 = h2.copy()
        lb = f1[r, h1] + f2[r, h2]
        bound = np.minimum(c, self._alt) if self._alt is not None else c
        idx = np.ascontiguousarray(np.nonzero(lb < bound - 1e-9)[0], dtype=np.int64)
        if len(idx):
            f1c = np.ascontiguousarray(f1, dtype=np.float64); f2c = np.ascontiguousarray(f2, dtype=np.float64)
            dc = np.ascontiguousarray(dNN, dtype=np.float64)
            c = np.ascontiguousarray(c, dtype=np.float64)
            w1 = np.ascontiguousarray(w1, dtype=np.int64); w2 = np.ascontiguousarray(w2, dtype=np.int64)
            P = lambda x: x.ctypes.data_as(_ct.c_void_p)
            _load_tj().tj(len(idx), P(idx), N, P(f1c), P(f2c), P(dc), P(c), P(w1), P(w2))
        return c, w1, w2

    def decode_one(self, D):
        self._D = D
        return super().decode_one(D)
