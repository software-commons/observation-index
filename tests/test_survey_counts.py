"""Offline consistency checks for the first survey discovery snapshot."""

from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
ARTIFACTS = "sces/artifacts/survey-counts-02"
EDITION = "uk-ai-adoption-2026"
SOURCES = {
    "report": "774a208003d01d6ec1eef06d940de652c2dcb99ea8490c8e0833951d1b184548",
    "tables": "a632037ae177a50ed2b29263faa2284c20cc79271e0893cebe3cc0c2728a93fd",
}
SAMPLE = "ee6ecc2d1000475391fd8f158fd0a700"
ITEM = "aa5a335e5456433aa686188afd6a50b3"
COUNTS = {
    "uk-ai-2026-interviews": (SAMPLE, 3503, "business-interviews", "unweighted", "B7"),
    "uk-ai-2026-b9-raw": (ITEM, 230, "business-interviews", "unweighted", "B951"),
    "uk-ai-2026-b9-weighted": (ITEM, 200, "weighted-business-base", "weighted", "B952"),
}


def validate(name, data):
    schema = json.loads((ROOT / f"schemas/domain/survey-{name}.schema.json").read_bytes())
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(data)


def ref(kind, name):
    return {"kind": kind, "id": name, "revision": 1}


class SurveyCountsTests(unittest.TestCase):
    def setUp(self):
        snapshot = json.loads((ROOT / "registry/coverage/snapshots/survey-counts.json").read_bytes())
        self.frames = snapshot["frames"]
        self.digests = {e["path"]: e["sha256"] for e in snapshot["evidence"]}
        self.assertEqual(len(snapshot["evidence"]), len(self.digests))
        self.snapshot = snapshot

    def checked(self, path):
        data = (ROOT / path).read_bytes()
        self.assertEqual(sha256(data).hexdigest(), self.digests[path], path)
        return data

    def record(self, kind, name):
        record = json.loads(self.checked(f"sces/records/{kind}/{name}--1.json"))
        self.assertEqual({k: record[k] for k in ("kind", "id", "revision")}, ref(kind, name))
        return record

    def test_current_coverage_matches_the_latest_snapshot(self):
        # Point to the next immutable snapshot when a new frame is reviewed.
        coverage = ROOT / "registry/coverage"
        self.assertEqual((coverage / "current.json").read_bytes(),
                         (coverage / "snapshots/survey-counts.json").read_bytes())

    def test_discovery_frames(self):
        validate("coverage", self.snapshot)
        self.assertEqual(self.snapshot["study_base"], "ee73a6fa0805a24de73cce363fd5552f1948cee1")
        held, examined = sorted(self.frames, key=lambda f: f["task"])
        self.assertCountEqual(examined["planned"], [SAMPLE, ITEM])
        fields = ("open", "examined", "access_holds", "reported_revisions", "admitted", "qualified")
        for frame, task, counts in [(held, "survey-counts-01", (2, 0, 2, 0, 0, 0)),
                                    (examined, "survey-counts-02", (2, 2, 0, 3, 0, 0))]:
            self.assertEqual(frame["task"], task)
            self.assertEqual(tuple(frame[k] for k in fields), counts)
            self.assertEqual(len(frame["planned"]), frame["open"])
            for uid in frame["planned"]:
                lead = json.loads(self.checked(f"registry/candidates/{uid}.json"))
                validate("lead", lead)
                self.assertEqual((lead["id"], lead["task"]), (uid, task))
                self.assertLessEqual(datetime.fromisoformat(lead["recorded_at"]),
                                     datetime.fromisoformat(frame["cutoff"]))
        self.assertIn("Weighted total and displayed sums disagree", examined["unresolved"])
        # Four leads, two sources, five records per reading and three artifacts.
        self.assertEqual(len(self.digests), 4 + len(SOURCES) + 5 * len(COUNTS) + 3)

    def test_bases_and_scope(self):
        for name, (lead, value, unit, weighting, cell) in COUNTS.items():
            with self.subTest(claim=name):
                claim = self.record("claim", name)
                self.assertIs(type(claim["value"]), int)
                self.assertEqual((claim["subject"], claim["value"]), (lead, value))
                self.assertEqual((claim["category"], claim["predicate"]), ("reported", "attribute-count"))
                self.assertTrue(claim["limitations"])
                self.assertEqual(claim["scope"], dict(
                    edition=EDITION, method="cati", period="2026-01-07..2026-04-21",
                    population="uk-private-5plus-eligible-sectors", sample="uk-ai-2026-interviews-3503",
                    subject="quantitative-interviews" if lead == SAMPLE else "b9-1-machine-learning",
                    cohort="survey-completions" if lead == SAMPLE else "businesses-using-machine-learning",
                    unit=unit, weighting=weighting))
                tables = self.record("dependency", name + "-tables")
                self.assertRegex(tables["citation"]["locator"], rf"\b{cell}\b")

    def test_separate_inspections(self):
        executions, captures = set(), set()
        for stage, phase in [("research", "research"), ("review", "independent-review")]:
            path = f"{ARTIFACTS}/{stage}.jsonl"
            events = [json.loads(line) for line in self.checked(path).splitlines()]
            execution = events[0]["execution"]
            executions.add(execution)
            captures.update(event["capture"] for event in events)
            for name in COUNTS:
                check = self.record("verification", f"{name}-{stage}")
                self.assertEqual(check["phase"], phase)
                self.assertEqual(check["claim"], ref("claim", name))
                self.assertEqual(check["claim_sha256"], self.digests[f"sces/records/claim/{name}--1.json"])
                self.assertEqual(check["run"]["execution"], execution)
                self.assertEqual(check["run"]["trace"], dict(path=path, sha256=self.digests[path]))
                if stage == "review":
                    artifact = f"{ARTIFACTS}/review-arithmetic.md"
                    self.assertEqual(check["reproduction"]["artifact"],
                                     dict(path=artifact, sha256=sha256(self.checked(artifact)).hexdigest()))
                self.check_receipts(name, check["acquisitions"], execution, events)
        self.assertEqual((len(executions), len(captures)), (2, 4))

    def check_receipts(self, name, acquisitions, execution, events):
        expected = []
        for label, digest in SOURCES.items():
            source = self.record("source", f"uk-adoption-2026-{label}")
            dep = self.record("dependency", f"{name}-{label}")
            self.assertEqual(dep["claim"], ref("claim", name))
            self.assertEqual(dep["basis"], ref("source", source["id"]))
            self.assertEqual(source["origin"], EDITION)
            self.assertEqual(source["captured_sha256"], digest)
            receipt, = [a for a in acquisitions if a["dependency"] == ref("dependency", dep["id"])]
            self.assertEqual(receipt["source"], dep["basis"])
            self.assertEqual(receipt["locator"], source["locator"])
            self.assertEqual(receipt["sha256"], source["captured_sha256"])
            event = {k: v for k, v in receipt.items() if k != "dependency"}
            expected.append(dict(event, event="direct-inspection", execution=execution))
        self.assertEqual(len(acquisitions), 2)
        self.assertCountEqual(events, expected)
