# Weighing Bucket - Phase C linkage study (specification Revision 7, section 6).
# Plain Python (numpy, scipy). Run: python3 linkage_study.py [seeds]
#
# Planar model in the YZ plane, door A axis at (77.45, 82.55), door B mirrored.
# One servo crank (axis on Y = 0, Z = zs) with two pins: pin A (radius rA) drives door A through link A,
# pin B (radius rB, phase dB) drives door B through link B. Identical doors: the arm is the same on both.
# Variables: arm length ra, arm angle beta, zs, rA, rB, dB, closed crank angle ph0.
# Link lengths follow from the closed position. The cost is the door angle difference over 0-45 deg,
# with penalties for transmission angles, printability of the arm, clearance to the bracket box,
# screw heads and the other pins, and a crank sweep below 75 deg.
#
# Adopted result (seed 0, rounded; see phase-c/C-result-sheet.md):
#   ra 16.0, beta 228.6 deg, zs 65.5, rA 8.0, rB 8.5, dB -178.3 deg, ph0 -133.1 deg
#   link A 73.15, link B 72.50; door B - door A within 0.16 deg over 0-50 deg; crank sweep 87.7 deg for 0-45.
# The Fusion check is motion_study.py (real CAD geometry, loop closure measured).
import math, numpy as np, sys, json
from scipy.optimize import differential_evolution
A = np.array([77.45, 82.55]); M = np.array([-1.0, 1.0])
def e(a): return np.array([math.cos(a), math.sin(a)])
def tip(ra, beta, th): return A + ra*e(math.radians(beta+th))
def solve(ra, beta, L, P, branch):
    D = P - A; d = math.hypot(*D)
    c = (ra*ra + d*d - L*L)/(2*ra*d)
    if abs(c) > 1: return None
    a = math.atan2(D[1], D[0]) + branch*math.acos(c)
    return (math.degrees(a) - beta + 180) % 360 - 180
def branch_of(ra, beta, L, P):
    for b in (1, -1):
        t = solve(ra, beta, L, P, b)
        if t is not None and abs(t) < 1e-6: return b
def ang(u, w): return math.degrees(math.acos(max(-1, min(1, np.dot(u, w)/math.hypot(*u)/math.hypot(*w)))))
def segdist(p, q, c):
    d = q - p; t = max(0, min(1, np.dot(c-p, d)/np.dot(d, d))); return math.hypot(*(p + t*d - c))
def seg_box(p, q, box):
    best = 1e9
    for s in np.linspace(0, 1, 11):
        x = p + s*(q-p)
        dx = max(box[0]-x[0], 0, x[0]-box[1]); dz = max(box[2]-x[1], 0, x[1]-box[3]); best = min(best, math.hypot(dx, dz))
    return best
class Mech:
    def __init__(s, v):
        s.ra, s.beta, s.zs, s.rA, s.rB, s.dB, s.ph0 = v
        s.S = np.array([0.0, s.zs])
        s.PA0, s.PB0 = s.pA(s.ph0), s.pB(s.ph0)
        s.LA = math.hypot(*(tip(s.ra, s.beta, 0) - s.PA0)); s.LB = math.hypot(*(tip(s.ra, s.beta, 0)*M - s.PB0))
        s.bA = branch_of(s.ra, s.beta, s.LA, s.PA0); s.bB = branch_of(s.ra, s.beta, s.LB, s.PB0*M)
    def pA(s, ph): return s.S + s.rA*e(math.radians(ph))
    def pB(s, ph): return s.S + s.rB*e(math.radians(ph + s.dB))
    def doors(s, ph):
        ta = solve(s.ra, s.beta, s.LA, s.pA(ph), s.bA); tb = solve(s.ra, s.beta, s.LB, s.pB(ph)*M, s.bB)
        return ta, tb
def evaluate(v, report=False, dirn=None):
    m = Mech(v)
    if m.bA is None or m.bB is None: return 1e6, None
    # direction of crank rotation that opens door A
    best = None
    for sgn in ((dirn,) if dirn else (1, -1)):
        rows = []; ok = True; ph = m.ph0; ph50 = None; ph45 = None
        for k in range(0, 181):
            ph = m.ph0 + sgn*k*1.0
            ta, tb = m.doors(ph)
            if ta is None or tb is None: ok = False; break
            rows.append((ph, ta, tb))
            if ta >= 45 and ph45 is None: ph45 = ph
            if ta >= 50: ph50 = ph; break
        if ph50 is None: continue
        cand = (sgn, rows, ph45, ph50)
        if best is None: best = cand
    if best is None: return 1e6, None
    sgn, rows, ph45, ph50 = best
    pen = 0; mis = 0; mono = 0; mu_bad = 0; cr_bad = 0; geo = 0
    prev = (-1e9, -1e9)
    for ph, ta, tb in rows:
        if ta <= 45.5: mis = max(mis, abs(ta - tb))
        if ta < prev[0] - 1e-6 or tb < prev[1] - 1e-6: mono += 1
        prev = (ta, tb)
        PA, PB = m.pA(ph), m.pB(ph); TA = tip(m.ra, m.beta, ta); TB = tip(m.ra, m.beta, tb)*M
        muA = ang(TA - A, TA - PA); muB = ang(TB - A*M, TB - PB)
        crA = ang(PA - m.S, TA - PA); crB = ang(PB - m.S, TB - PB)
        mu_bad = max(mu_bad, abs(muA-90) - 50, abs(muB-90) - 50)
        cr_bad = max(cr_bad, 30 - min(crA, 180-crA), 30 - min(crB, 180-crB))
        for T, P in ((TA, PA), (TB, PB)):
            geo += max(0, 4 - seg_box(T, P, (-15, 15, 78, 120)))
            geo += max(0, 5 - segdist(T, P, A)) + max(0, 5 - segdist(T, P, A*M))  # screw heads at both axes
        geo += max(0, 15 - TA[0]) + max(0, TA[1] - 100) + max(0, -TA[1] + 5)
        # printable arm (door frame, closed): tip above bed with boss radius 5
        geo += max(0, -1 - np.dot(tip(m.ra, m.beta, 0) - A, e(math.radians(135))))
        # arms and the arm-tip boss stay out of the bracket box
        geo += max(0, 21 - abs(TA[0])) * (1 if TA[1] > 72 else 0)
        # crank pin screw heads (in the arm plane) vs both arms; pins vs the other link; arm B pin vs link A
        for Pp in (PA, PB):
            geo += max(0, 10 - segdist(A, TA, Pp)) + max(0, 10 - segdist(A*M, TB, Pp))
        geo += max(0, 7 - segdist(TA, PA, PB)) + max(0, 7 - segdist(TB, PB, PA)) + max(0, 7 - segdist(TA, PA, TB))
    sweep = abs(ph50 - m.ph0)
    pen += mono*20 + max(0, mu_bad)*3 + max(0, cr_bad)*3 + geo*3 + max(0, sweep - 150)*3 + max(0, 75 - sweep)*1
    # door B also needs to reach 50
    if rows[-1][2] < 48: pen += (48 - rows[-1][2])*10
    cost = mis*10 + pen + 0.01*(m.ra + m.LA + m.LB)/3
    if report: return cost, dict(m=m, rows=rows, sgn=sgn, ph45=ph45, ph50=ph50, mis=mis, mu_bad=mu_bad, cr_bad=cr_bad, geo=geo, mono=mono)
    return cost, None
def f(v): return evaluate(v)[0]
if __name__ == "__main__":
    bounds = [(15, 45), (60, 260), (15, 68), (8, 30), (8, 30), (-180, 180), (-180, 180)]
    res = []
    for seed in range(int(sys.argv[1]) if len(sys.argv) > 1 else 4):
        r = differential_evolution(f, bounds, seed=seed, maxiter=300, popsize=20, tol=1e-9, polish=True, workers=1)
        print(seed, round(r.fun, 3), np.round(r.x, 2).tolist(), flush=True)
        res.append((r.fun, r.x.tolist()))
    res.sort()
    json.dump(res, open("/tmp/wbc/kin3_res.json", "w"))
    c, info = evaluate(np.array(res[0][1]), report=True)
    m = info["m"]
    print("BEST", np.round(res[0][1], 3).tolist(), "cost", round(c, 3), "LA %.2f LB %.2f mis %.3f mu_bad %.1f cr_bad %.1f geo %.2f mono %d ph45 %.1f ph50 %.1f" % (m.LA, m.LB, info["mis"], info["mu_bad"], info["cr_bad"], info["geo"], info["mono"], info["ph45"], info["ph50"]))
    for ph, ta, tb in info["rows"][::6]:
        print("ph %7.1f A %6.2f B %6.2f" % (ph, ta, tb))
