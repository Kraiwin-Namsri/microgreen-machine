# Unit tests for the resolve step of apply_phase_b_results.py (no Fusion needed).
# Run: python3 -m unittest test_apply_phase_b_results -v

import copy
import json
import os
import sys
import types
import unittest
import unittest.mock

import apply_phase_b_results as ab

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS_FILE = os.path.join(HERE, "phase-b-results.json")


def _empty(value):
    """Return the results structure with every recorded value cleared (the empty template)."""
    if isinstance(value, dict):
        return {k: (value[k] if k in ("coupon_round", "print") else _empty(value[k])) for k in value}
    if isinstance(value, list):
        return []
    if isinstance(value, str):
        return ""
    return None


# The live results file supplies the structure; its recorded values are cleared, so the
# tests do not depend on the actual Phase B results.
TEMPLATE = _empty(json.load(open(RESULTS_FILE, encoding="utf-8")))
TEMPLATE["coupon_round"] = "R1"
for _key in ("pla_brand", "pla_colour"):
    TEMPLATE["print"][_key] = None
for _key in ("bearing_seat_h", "bearing_seat_v", "insert_pilot", "m3_clearance"):
    TEMPLATE[_key]["variant"] = None


def results(**fields):
    r = copy.deepcopy(TEMPLATE)
    for key, value in fields.items():
        if isinstance(value, dict) and isinstance(r.get(key), dict):
            r[key].update(value)
        else:
            r[key] = value
    return r


def params(r):
    rows, warnings = ab.resolve(r)
    return {row["name"]: row for row in rows}, warnings


class EmptyTemplate(unittest.TestCase):
    def test_all_fits_are_placeholders(self):
        p, w = params(results())
        self.assertEqual(p["bearing_seat_dia"]["expr"], "8.100 mm")
        self.assertEqual(p["bearing_seat_profile"]["expr"], "flat-top")
        self.assertEqual(p["bearing_seat_variant"]["expr"], "PENDING")
        self.assertEqual(p["bearing_seat_base_dia"]["expr"], "bearing_seat_dia")
        self.assertEqual(p["bearing_seat_v_dia"]["expr"], "8.100 mm")
        self.assertEqual(p["insert_pilot_dia"]["expr"], "4.100 mm")
        self.assertEqual(p["m3_clearance_dia"]["expr"], "3.250 mm")
        for n in ("bearing_seat_dia", "bearing_seat_v_dia", "insert_pilot_dia", "m3_clearance_dia"):
            self.assertIn(ab.PENDING, p[n]["comment"])
        self.assertTrue(p["phase_b_status"]["expr"].startswith("PENDING"))
        self.assertEqual(w, [])

    def test_measured_parameters_are_absent_until_measured(self):
        p, _ = params(results())
        self.assertNotIn("bearing_race_land_dia", p)
        self.assertNotIn("bearing_seal_id", p)


class CompleteR1(unittest.TestCase):
    def setUp(self):
        self.r = results(
            date="2026-11-20",
            print={"pla_brand": "Prusament", "pla_colour": "Galaxy Black"},
            bearing_seat_h={"variant": "H-CR D7.90"},
            bearing_seat_v={"variant": "V D8.00"},
            insert_pilot={"variant": "I3"},
            m3_clearance={"variant": "C2", "screw": "M3 x 10 DIN 912"},
            measured={"bearing_race_land_dia_mm": 4.6, "bearing_seal_id_mm": 5.1},
        )

    def test_values(self):
        p, w = params(self.r)
        self.assertEqual(p["bearing_seat_variant"]["expr"], "H-CR D7.90")
        self.assertEqual(p["bearing_seat_profile"]["expr"], "crush-rib")
        self.assertEqual(p["bearing_seat_dia"]["expr"], "7.900 mm")
        self.assertEqual(p["bearing_seat_base_dia"]["expr"], "8.400 mm")
        self.assertEqual(p["bearing_seat_v_dia"]["expr"], "8.000 mm")
        self.assertEqual(p["insert_pilot_dia"]["expr"], "4.100 mm")
        self.assertIn("I3 D4.10", p["insert_pilot_dia"]["comment"])
        self.assertEqual(p["m3_clearance_dia"]["expr"], "3.200 mm")
        self.assertEqual(p["bearing_race_land_dia"]["expr"], "4.600 mm")
        self.assertEqual(p["bearing_seal_id"]["expr"], "5.100 mm")
        self.assertEqual(p["phase_b_status"]["expr"], "COMPLETE R1 2026-11-20")
        self.assertEqual(w, [])
        for row in p.values():
            self.assertNotIn("PENDING", row["comment"])

    def test_flat_top_base_follows_seat(self):
        self.r["bearing_seat_h"]["variant"] = "h-ft  d8.1"  # loose typing is normalised
        p, _ = params(self.r)
        self.assertEqual(p["bearing_seat_variant"]["expr"], "H-FT D8.10")
        self.assertEqual(p["bearing_seat_dia"]["expr"], "8.100 mm")
        self.assertEqual(p["bearing_seat_base_dia"]["expr"], "bearing_seat_dia")
        self.assertNotIn("custom", p["bearing_seat_dia"]["comment"])

    def test_long_insert_id_and_decimal_comma(self):
        self.r["insert_pilot"]["variant"] = "I5 D4,40"
        p, _ = params(self.r)
        self.assertEqual(p["insert_pilot_dia"]["expr"], "4.400 mm")

    def test_partial(self):
        self.r["insert_pilot"]["variant"] = None
        p, _ = params(self.r)
        self.assertEqual(p["phase_b_status"]["expr"], "PARTIAL R1 - pending: insert_pilot")
        self.assertIn(ab.PENDING, p["insert_pilot_dia"]["comment"])

    def test_small_seal_warns_about_shims(self):
        self.r["measured"].update(bearing_race_land_dia_mm=4.2, bearing_seal_id_mm=4.9)
        _, w = params(self.r)
        self.assertTrue(any("shim" in x for x in w))

    def test_missing_records_warn(self):
        self.r["print"]["pla_brand"] = None
        self.r["m3_clearance"]["screw"] = None
        self.r["date"] = None
        _, w = params(self.r)
        self.assertEqual(len(w), 3)


class SecondRound(unittest.TestCase):
    def test_custom_value_with_new_id(self):
        r = results(coupon_round="R2", bearing_seat_h={"variant": "H-FT D8.15", "dia_mm": 8.15})
        p, _ = params(r)
        self.assertEqual(p["bearing_seat_dia"]["expr"], "8.150 mm")
        self.assertIn("custom", p["bearing_seat_dia"]["comment"])
        self.assertIn("R2", p["bearing_seat_dia"]["comment"])

    def test_custom_crush_rib_base(self):
        r = results(bearing_seat_h={"variant": "H-CR D7.85", "dia_mm": 7.85, "base_dia_mm": 8.5})
        p, _ = params(r)
        self.assertEqual(p["bearing_seat_base_dia"]["expr"], "8.500 mm")

    def test_custom_insert_needs_dia(self):
        with self.assertRaises(ab.ResultsError):
            ab.resolve(results(insert_pilot={"variant": "I6"}))
        p, _ = params(results(insert_pilot={"variant": "I6", "dia_mm": 4.3}))
        self.assertEqual(p["insert_pilot_dia"]["expr"], "4.300 mm")


class Errors(unittest.TestCase):
    def assertRejects(self, **fields):
        with self.assertRaises(ab.ResultsError):
            ab.resolve(results(**fields))

    def test_dia_contradicts_r1_id(self):
        self.assertRejects(bearing_seat_v={"variant": "V D8.00", "dia_mm": 8.05})

    def test_insert_id_contradicts_diameter(self):
        self.assertRejects(insert_pilot={"variant": "I3 D4.20"})

    def test_dia_without_variant(self):
        self.assertRejects(m3_clearance={"dia_mm": 3.2})

    def test_wrong_bank(self):
        self.assertRejects(bearing_seat_h={"variant": "V D8.00"})

    def test_out_of_range_typo(self):
        self.assertRejects(m3_clearance={"variant": "C9", "dia_mm": 32})

    def test_non_numeric(self):
        self.assertRejects(measured={"bearing_seal_id_mm": "5.1"})

    def test_base_on_flat_top(self):
        self.assertRejects(bearing_seat_h={"variant": "H-FT D8.10", "base_dia_mm": 8.4})

    def test_base_not_above_ribs(self):
        self.assertRejects(bearing_seat_h={"variant": "H-CR D7.95", "dia_mm": 7.95, "base_dia_mm": 7.9})


# ---------------------------------------------------------------- apply step against a fake Fusion design
class _List:
    def __init__(self, items=()):
        self._items = list(items)

    @property
    def count(self):
        return len(self._items)

    def item(self, i):
        return self._items[i]

    def __iter__(self):
        return iter(self._items)


class _Param:
    def __init__(self, params, name, expression, comment=""):
        self._params, self.name, self.expression, self.comment = params, name, expression, comment
        self.dependents = []

    @property
    def dependentParameters(self):
        return _List(self.dependents)

    def deleteMe(self):
        if self.dependents:
            return False
        del self._params.items[self.name]
        return True


class _Params:
    def __init__(self):
        self.items = {}

    def itemByName(self, name):
        return self.items.get(name)

    def add(self, name, value, unit, comment):
        self.items[name] = _Param(self, name, value, comment)
        return self.items[name]


class _Design:
    def __init__(self):
        self.userParameters = _Params()
        self.allParameters = self.userParameters
        self.timeline = _List()


def _fake_adsk():
    core = types.ModuleType("adsk.core")
    core.ValueInput = types.SimpleNamespace(createByString=lambda s: s)
    adsk = types.ModuleType("adsk")
    adsk.core = core
    return {"adsk": adsk, "adsk.core": core}


class ApplyMeasured(unittest.TestCase):
    """A measured parameter exists in the design only while the JSON has a value for it (spec section 4)."""

    def setUp(self):
        patcher = unittest.mock.patch.dict(sys.modules, _fake_adsk())
        patcher.start()
        self.addCleanup(patcher.stop)
        self.des = _Design()
        self.measured = results(measured={"bearing_race_land_dia_mm": 4.2, "bearing_seal_id_mm": 5.6})

    def apply(self, r):
        rows, _ = ab.resolve(r)
        return ab.apply(self.des, rows)

    def names(self):
        return set(self.des.userParameters.items)

    def test_measured_values_are_written(self):
        self.apply(self.measured)
        self.assertEqual(self.des.userParameters.itemByName("bearing_seal_id").expression, "5.600 mm")

    def test_stale_measured_parameters_are_removed(self):
        self.apply(self.measured)
        changes = self.apply(results())
        self.assertNotIn("bearing_race_land_dia", self.names())
        self.assertNotIn("bearing_seal_id", self.names())
        self.assertTrue(any(c.startswith("removed") and "bearing_seal_id" in c for c in changes))

    def test_referenced_stale_parameter_stops_before_any_write(self):
        self.apply(self.measured)
        seal = self.des.userParameters.itemByName("bearing_seal_id")
        seal.dependents.append(_Param(self.des.userParameters, "spacer_od", "bearing_seal_id - 0.4 mm"))
        before = {n: p.expression for n, p in self.des.userParameters.items.items()}
        r = results(insert_pilot={"variant": "I1"})
        with self.assertRaises(ab.ResultsError) as e:
            self.apply(r)
        self.assertIn("spacer_od", str(e.exception))
        self.assertEqual({n: p.expression for n, p in self.des.userParameters.items.items()}, before)

    def test_second_run_without_measurements_is_a_no_op(self):
        self.apply(results())
        self.assertEqual(self.apply(results()), [])


if __name__ == "__main__":
    unittest.main()


class LiveResultsFile(unittest.TestCase):
    def test_live_file_resolves(self):
        ab.resolve(json.load(open(RESULTS_FILE, encoding="utf-8")))
