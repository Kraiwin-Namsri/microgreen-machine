# Weighing Bucket - apply Phase B fit results to the active Fusion design (specification Revision 6, sections 4 and 11).
# Fusion 360 API script. Run through Fusion MCP (featureType "script") or as a Fusion script.
#
# Single source of truth: phase-b-results.json next to this script.
# The script reads the JSON, maps each coupon variant ID to its R1 value, validates everything,
# and only then writes the named user parameters into the active design.
# Later geometry (H1 hinge, Phase C) refers only to these parameters, never to a coupon value.
#
# Rules:
# - A fit without a result gets the R1 series centre as a placeholder with a "PENDING" comment.
# - A measured hardware parameter exists only while it is measured: a null value in the JSON removes it.
# - Any error in the JSON stops the script before it changes the design.
# - Timeline features whose name contains "[crush-rib]" are suppressed for a flat-top seat and
#   unsuppressed for a crush-rib seat. Name the rib features in the model that way.
#
# The resolve step is plain Python without adsk imports, so it is testable outside Fusion
# (see test_apply_phase_b_results.py).

import json
import os
import re

try:
    _HERE = os.path.dirname(os.path.abspath(__file__))
except NameError:  # Fusion MCP executes the source without __file__
    _HERE = "/path/to/microgreen-machine/hardware/weighing-bucket/phase-a"

RESULTS_PATH = os.path.join(_HERE, "phase-b-results.json")

PENDING = "PENDING Phase B, not validated"

# ---------------------------------------------------------------- R1 coupon series (build_r1_coupons.py)
# Variant ID -> nominal CAD value in mm. Keep in sync with the R1 build script and the printed labels.
R1_SEAT_H = {
    "H-FT D7.90": ("flat-top", 7.90),
    "H-FT D8.00": ("flat-top", 8.00),
    "H-FT D8.10": ("flat-top", 8.10),
    "H-FT D8.20": ("flat-top", 8.20),
    "H-FT D8.30": ("flat-top", 8.30),
    "H-CR D7.80": ("crush-rib", 7.80),
    "H-CR D7.90": ("crush-rib", 7.90),
    "H-CR D8.00": ("crush-rib", 8.00),
}
R1_CR_BASE_DIA = 8.40
R1_SEAT_V = {"V D7.90": 7.90, "V D8.00": 8.00, "V D8.10": 8.10, "V D8.20": 8.20, "V D8.30": 8.30}
R1_INSERT = {"I1": 3.90, "I2": 4.00, "I3": 4.10, "I4": 4.20, "I5": 4.40}
R1_CLEAR = {"C1": 3.10, "C2": 3.20, "C3": 3.30, "C4": 3.40}

# Placeholders while a result is missing: the centre of the R1 series.
PLACEHOLDER = {
    "bearing_seat": ("flat-top", 8.10),  # centre of H-FT 7.90-8.30
    "bearing_seat_v_dia": 8.10,  # centre of V 7.90-8.30
    "insert_pilot_dia": 4.10,  # I3, centre of 3.90-4.40
    "m3_clearance_dia": 3.25,  # centre of 3.10-3.40 (between C2 and C3)
}

# Plausible ranges in mm. A value outside a range is almost certainly a typing error.
RANGE = {
    "bearing_seat_dia": (7.5, 8.8),
    "bearing_seat_base_dia": (7.8, 9.0),
    "bearing_seat_v_dia": (7.5, 8.8),
    "insert_pilot_dia": (3.5, 4.8),
    "m3_clearance_dia": (3.0, 3.8),
    "bearing_race_land_dia": (3.0, 8.0),
    "bearing_seal_id": (3.0, 8.0),
}

PROFILES = {"FT": "flat-top", "CR": "crush-rib"}
MEASURED = ("bearing_race_land_dia", "bearing_seal_id")
RIB_TAG = "[crush-rib]"
SHIM_OD = 5.0  # metal inner-race shims 3 x 5 x 0.5 to order (spec section 5)


class ResultsError(ValueError):
    pass


# ---------------------------------------------------------------- resolve (pure Python)
def _norm_id(text):
    """Normalise a variant ID: trim, upper case, single spaces, decimal comma to point, D with 2 decimals."""
    t = re.sub(r"\s+", " ", str(text).strip().upper()).replace(",", ".")
    return re.sub(r"\bD(\d+(?:\.\d+)?)\b", lambda m: "D%.2f" % float(m.group(1)), t)


def _number(value, field):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ResultsError("%s must be a number in mm, got %r" % (field, value))
    return float(value)


def _check_range(name, value):
    lo, hi = RANGE[name]
    if not lo <= value <= hi:
        raise ResultsError("%s = %.3f mm is outside the plausible range %.1f-%.1f mm" % (name, value, lo, hi))


def _id_dia(variant):
    """Diameter written in the ID, for example 'H-FT D8.10' -> 8.10, or None."""
    m = re.search(r"\bD(\d+(?:\.\d+)?)\b", variant)
    return float(m.group(1)) if m else None


def _pick(entry, field, table, id_pattern, short_ids=False):
    """Return (variant_id, dia_mm, source) or None when the entry has no result.

    table maps R1 IDs to values. A custom dia_mm is allowed for a later coupon round.
    short_ids: the R1 key is the first word ('I3'); 'I3' and 'I3 D4.10' are both accepted.
    """
    entry = entry or {}
    variant = entry.get("variant")
    dia = entry.get("dia_mm")
    if variant in (None, "") and dia is None:
        return None
    if variant in (None, ""):
        raise ResultsError("%s: dia_mm is given without a variant ID" % field)
    vid = _norm_id(variant)
    if not re.fullmatch(id_pattern, vid):
        raise ResultsError("%s: variant ID %r does not match the expected form" % (field, variant))
    if dia is not None:
        dia = _number(dia, field + ".dia_mm")
    key = vid.split(" ")[0] if short_ids else vid
    r1 = table.get(key)
    if r1 is not None:
        r1_dia = r1[1] if isinstance(r1, tuple) else r1
        if dia is not None and abs(dia - r1_dia) > 1e-6:
            raise ResultsError(
                "%s: %s is %.2f mm in R1, but dia_mm is %.2f; remove dia_mm or use a new-round ID"
                % (field, vid, r1_dia, dia)
            )
        id_dia = _id_dia(vid)
        if id_dia is not None and abs(id_dia - r1_dia) > 1e-6:
            raise ResultsError("%s: %s contradicts the R1 value %.2f mm" % (field, vid, r1_dia))
        canonical = "%s D%.2f" % (key, r1_dia) if short_ids else vid
        return canonical, r1_dia, "R1"
    if dia is None:
        dia = _id_dia(vid)
    if dia is None:
        raise ResultsError("%s: %s is not an R1 variant; give dia_mm for a custom value" % (field, vid))
    return vid, dia, "custom"


def resolve(results):
    """Map a parsed phase-b-results.json to parameter rows.

    Returns (rows, warnings). Each row is a dict with name, expr, unit, comment, kind ("length" or "text").
    Raises ResultsError on any inconsistency; then nothing must be written.
    """
    if not isinstance(results, dict):
        raise ResultsError("the results file must contain one JSON object")
    rnd = results.get("coupon_round") or "R1"
    date = results.get("date")
    stamp = " (%s, %s)" % (rnd, date) if date else " (%s)" % rnd
    rows, warnings, done, pending = [], [], [], []

    def length(name, value, comment):
        _check_range(name, value)
        rows.append({"name": name, "expr": "%.3f mm" % value, "unit": "mm", "comment": comment, "kind": "length"})

    def text(name, value, comment):
        rows.append({"name": name, "expr": value, "unit": "", "comment": comment, "kind": "text"})

    # Horizontal bearing seat: the production seat in the hinge tube.
    seat = results.get("bearing_seat_h") or {}
    got = _pick(seat, "bearing_seat_h", R1_SEAT_H, r"H-(FT|CR) D\d+(\.\d+)?")
    if got:
        vid, dia, src = got
        profile = PROFILES[vid.split(" ")[0].split("-")[1]]
        base = seat.get("base_dia_mm")
        if profile == "crush-rib":
            if base is None:
                base = R1_CR_BASE_DIA
            base = _number(base, "bearing_seat_h.base_dia_mm")
            if base <= dia:
                raise ResultsError("bearing_seat_h: base_dia_mm %.2f must exceed the rib tip diameter %.2f" % (base, dia))
        elif base is not None:
            raise ResultsError("bearing_seat_h: base_dia_mm applies only to a crush-rib seat")
        note = "Phase B result %s%s" % (vid, stamp) + ("" if src == "R1" else ", custom value")
        text("bearing_seat_variant", vid, note)
        text("bearing_seat_profile", profile, note)
        length("bearing_seat_dia", dia, note + ("; rib tip diameter" if profile == "crush-rib" else "; seat diameter"))
        if profile == "crush-rib":
            length("bearing_seat_base_dia", base, note + "; flat-top base diameter under the ribs")
        done.append("bearing_seat_h")
    else:
        profile, dia = PLACEHOLDER["bearing_seat"]
        note = PENDING + "; placeholder = R1 H-FT series centre"
        text("bearing_seat_variant", "PENDING", note)
        text("bearing_seat_profile", profile, note)
        length("bearing_seat_dia", dia, note)
        pending.append("bearing_seat_h")
    if not any(r["name"] == "bearing_seat_base_dia" for r in rows):
        # Flat-top seat: no ribs, so base and seat coincide. Geometry can always use both parameters.
        rows.append({
            "name": "bearing_seat_base_dia", "expr": "bearing_seat_dia", "unit": "mm", "kind": "length",
            "comment": "flat-top: equal to bearing_seat_dia (no ribs)",
        })

    for field, name, table, pattern, short_ids in (
        ("bearing_seat_v", "bearing_seat_v_dia", R1_SEAT_V, r"V D\d+(\.\d+)?", False),
        ("insert_pilot", "insert_pilot_dia", R1_INSERT, r"I\d+( D\d+(\.\d+)?)?", True),
        ("m3_clearance", "m3_clearance_dia", R1_CLEAR, r"C\d+( D\d+(\.\d+)?)?", True),
    ):
        got = _pick(results.get(field), field, table, pattern, short_ids)
        if got:
            vid, dia, src = got
            length(name, dia, "Phase B result %s%s" % (vid, stamp) + ("" if src == "R1" else ", custom value"))
            done.append(field)
        else:
            length(name, PLACEHOLDER[name], PENDING + "; placeholder = R1 series centre")
            pending.append(field)

    clear = results.get("m3_clearance") or {}
    if "m3_clearance" in done and not clear.get("screw"):
        warnings.append("m3_clearance: record the actual screw used (field 'screw')")

    measured = results.get("measured") or {}
    for key in MEASURED:
        value = measured.get(key + "_mm")
        if value is not None:
            length(key, _number(value, "measured." + key + "_mm"), "Measured with a caliper%s" % stamp)
    land, seal = measured.get("bearing_race_land_dia_mm"), measured.get("bearing_seal_id_mm")
    if land is not None and seal is not None and land > seal:
        warnings.append("measured: race land diameter exceeds the seal inner diameter; check the measurement")
    if seal is not None and seal <= SHIM_OD:
        warnings.append("measured: seal inner diameter %.2f is not above the %.1f mm shim OD; order smaller shims" % (seal, SHIM_OD))

    if not pending:
        status = "COMPLETE %s%s" % (rnd, " " + date if date else "")
    elif not done:
        status = "PENDING - no Phase B results; fit parameters are placeholders"
    else:
        status = "PARTIAL %s - pending: %s" % (rnd, ", ".join(pending))
    text("phase_b_status", status, "Written by apply_phase_b_results.py from phase-b-results.json")

    if done:
        prn = results.get("print") or {}
        missing = [k for k in ("pla_brand", "pla_colour") if not prn.get(k)]
        if missing:
            warnings.append("print: record %s (the fits are valid only for this spool)" % " and ".join(missing))
        if not date:
            warnings.append("date: record the test date")
    return rows, warnings


def load(path=RESULTS_PATH):
    with open(path, encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError as e:
            raise ResultsError("%s is not valid JSON: %s" % (os.path.basename(path), e))


# ---------------------------------------------------------------- write (Fusion)
def _text_expr(value):
    return "'" + value.replace("'", "") + "'"


def apply(des, rows):
    """Write the rows as user parameters. Returns a list of change lines."""
    import adsk.core

    up = des.userParameters
    # Check every name first, so a conflict cannot leave a half-written design.
    for r in rows:
        if up.itemByName(r["name"]) is None and des.allParameters.itemByName(r["name"]) is not None:
            raise ResultsError("%s exists as a model parameter; rename it before applying" % r["name"])
    # A measured parameter without a value in the JSON is stale: it must leave the design.
    # A parameter that other parameters refer to cannot go, so stop before anything changes.
    written = {r["name"] for r in rows}
    stale = [up.itemByName(n) for n in MEASURED if n not in written and up.itemByName(n) is not None]
    for p in stale:
        users = [d.name for d in p.dependentParameters]
        if users:
            raise ResultsError(
                "%s has no measured value in the JSON, but %s refer(s) to it; "
                "record the measurement or remove the reference first" % (p.name, ", ".join(users))
            )
    changes = []
    for r in rows:
        name, comment = r["name"], r["comment"]
        if r["kind"] == "text":
            expr = _text_expr(r["expr"])
            unit = "Text"
        else:
            expr, unit = r["expr"], r["unit"]
        p = up.itemByName(name)
        if p is None:
            up.add(name, adsk.core.ValueInput.createByString(expr), unit, comment)
            changes.append("added   %-22s = %s" % (name, expr))
            continue
        old = p.expression
        if old != expr:
            p.expression = expr
            changes.append("changed %-22s : %s -> %s" % (name, old, expr))
        if p.comment != comment:
            p.comment = comment
    profile = next(r["expr"] for r in rows if r["name"] == "bearing_seat_profile")
    tl = des.timeline
    for i in range(tl.count):
        item = tl.item(i)
        if RIB_TAG not in item.name:
            continue
        want = profile != "crush-rib"
        if item.isSuppressed != want:
            item.isSuppressed = want
            changes.append("%s %s" % ("suppressed  " if want else "unsuppressed", item.name))
    for p in stale:
        name = p.name
        if not p.deleteMe():
            raise ResultsError("Fusion refused to delete %s" % name)
        changes.append("removed %-22s (no measured value in the JSON)" % name)
    return changes


def run(_context: str):
    import adsk.core
    import adsk.fusion

    app = adsk.core.Application.get()
    des = adsk.fusion.Design.cast(app.activeProduct)
    try:
        if des is None:
            raise ResultsError("the active product is not a Fusion design")
        rows, warnings = resolve(load())
        changes = apply(des, rows)
    except ResultsError as e:
        print("ERROR: %s" % e)
        print("Nothing was written.")
        return
    doc = app.activeDocument.name
    print("Applied phase-b-results.json to '%s'" % doc)
    for c in changes or ["no changes; the design already matches the results"]:
        print("  " + c)
    for w in warnings:
        print("WARNING: " + w)
    print("phase_b_status = %s" % des.userParameters.itemByName("phase_b_status").textValue)
