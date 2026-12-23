"""Real exports, provenance, invalid handoffs and preservation of earlier work."""
import csv
import hashlib
import json
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path
from unittest import mock

import _helpers
from cadkit import openscad, scad


class Parameters(unittest.TestCase):
    def test_invalid_handoffs_fail_before_render(self):
        for changes in ({"plate_width": 6}, {"hole_spacing": 4}, {"chord_error": 1e-14},
                        {"plate_thickness": None}, {"plate_length": "60; cube(100);"}):
            register = openscad.default_register("plate")
            for name,value in changes.items():
                register[name] = replace(register[name], value=value)
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                openscad.geometry("plate", register)
        for changes in ({"clearance_count": 2.5}, {"clearance_count": 101},
                        {"end_wall": 1}, {"notch_size": 20}):
            register = openscad.default_register("coupon")
            for name,value in changes.items():
                register[name] = replace(register[name], value=value)
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                openscad.geometry("coupon", register)

    def test_wrong_units_unknown_fields_and_missing_evidence_are_rejected(self):
        for change in ("units", "extra", "source", "missing"):
            register = openscad.default_register("plate")
            if change == "units":
                register["plate_length"] = replace(register["plate_length"],unit="in")
            elif change == "source":
                register["plate_length"] = replace(register["plate_length"],source_or_rationale="")
            elif change == "extra":
                register["not_a_model_parameter"] = replace(register["plate_length"],parameter_id="not_a_model_parameter")
            else:
                del register["plate_length"]
            with self.subTest(change=change), self.assertRaises(ValueError):
                openscad.geometry("plate", register)

    def test_defaults_are_synthetic_and_match_register_contract(self):
        self.assertEqual(list(openscad.catalog()["csv_columns"]),list(openscad.params.COLUMNS))
        for model in ("plate", "coupon"):
            register = openscad.default_register(model)
            self.assertTrue(all(p.evidence_class == "inferred" for p in register.values()))
            self.assertTrue(all(p.source_or_rationale for p in register.values()))
            self.assertGreater(openscad.geometry(model,register)["volume"],0)


class PortableRecords(unittest.TestCase):
    def test_unrelated_font_paths_are_omitted_from_diagnostics(self):
        command = ["openscad", "-o", "model.stl", "source.scad"]
        for prefix in ("/home/", "/Users/", "C:\\Users\\"):
            log = "WARNING: font " + prefix + "Some Person/fonts/local font.ttf\nRendered 1 object"
            self.assertEqual(openscad._portable_log(log, command, command),
                             "WARNING: font [local path omitted]\nRendered 1 object")

    def test_starter_records_use_portable_commands_and_match_outputs(self):
        for model in ("plate", "coupon"):
            root = _helpers.EXAMPLES/"openscad-starter"/model
            record = json.loads((root/"build.json").read_text())
            self.assertEqual(record["output_dir"], ".")
            self.assertEqual(record["command"],
                             ["openscad", "-o", "model.stl", "--export-format", "binstl", "source.scad"])
            self.assertEqual(record["preview_command"], ["openscad", "-o", "preview.png", "--render",
                             "--autocenter", "--viewall", "--imgsize=1200,800", "source.scad"])
            for name, digest in record["outputs_sha256"].items():
                self.assertEqual(hashlib.sha256((root/name).read_bytes()).hexdigest(), digest)

    def test_build_replaces_paths_in_commands_warnings_and_logs(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)/"private workstation"
            dest = root/"personal build"
            tool = str(root/"tools"/"custom-renderer")

            def render(source, output, executable):
                output.write_bytes((_helpers.EXAMPLES/"openscad-starter/plate/model.stl").read_bytes())
                temp = output.with_name(".model-random.stl")
                args = [executable, "-o", str(temp), "--export-format", "binstl", str(source)]
                warning = f"WARNING: {executable} rendered {source} to {temp}"
                return scad.RenderResult(args, 0, "", warning, output, "test", [warning])

            def preview(source, output, executable):
                output.write_bytes(b"preview fixture")
                args = [str(root/"xvfb-run"), "-a", executable, "-o", str(output), "--render", str(source)]
                return args, " ".join(args)

            with mock.patch.object(scad, "find_openscad", return_value=tool), \
                    mock.patch.object(scad, "render", side_effect=render), \
                    mock.patch.object(openscad, "_preview", side_effect=preview):
                record = openscad.build("plate", dest, preview=True)
            self.assertEqual(json.loads((dest/"build.json").read_text()), record)
            self.assertEqual(record["output_dir"], ".")
            self.assertEqual(record["preview_command"],
                             ["xvfb-run", "-a", "openscad", "-o", "preview.png", "--render", "source.scad"])
            self.assertEqual(record["warnings"], ["WARNING: openscad rendered source.scad to model.stl"])
            self.assertEqual((dest/"render.log").read_text(), record["warnings"][0])
            self.assertEqual((dest/"preview.log").read_text(), " ".join(record["preview_command"]))
            self.assertNotIn("private workstation", json.dumps(record))


@unittest.skipUnless(_helpers.HAS_OPENSCAD, "OpenSCAD is not installed")
class Build(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_actual_models_and_hashes(self):
        for model in ("plate", "coupon"):
            dest = self.root/model
            record = openscad.build(model,dest)
            self.assertEqual(record["status"],"passed")
            self.assertTrue(all(c["status"] == "pass" for c in record["checks"]))
            self.assertTrue(record["mesh"]["watertight"])
            self.assertEqual(record["mesh"]["components"],1)
            saved = json.loads((dest/"build.json").read_text())
            self.assertEqual(saved,record)
            for name,digest in record["outputs_sha256"].items():
                self.assertEqual(hashlib.sha256((dest/name).read_bytes()).hexdigest(),digest)
            with (dest/"validation-results.csv").open() as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(len(rows),len(record["checks"]))

    def test_custom_csv_changes_geometry_and_complete_revision(self):
        first = openscad.build("plate",self.root/"first")
        register = openscad.default_register("plate")
        register["plate_length"] = replace(register["plate_length"],value=80,evidence_class="measured",
                                            source_or_rationale="Synthetic test fixture simulating a reading; no actual part")
        path = self.root/"custom.csv"
        path.write_text(openscad.register_csv(register))
        second = openscad.build("plate",self.root/"second",path)
        self.assertEqual(second["mesh"]["extents"],[80,30,4])
        self.assertNotEqual(first["model_revision_sha256"],second["model_revision_sha256"])
        self.assertEqual(second["parameters"]["plate_length"]["evidence_class"],"measured")
        self.assertEqual((self.root/"second/parameters.csv").read_bytes(),path.read_bytes())

    def test_existing_build_and_failed_build_leave_data_intact(self):
        dest = self.root/"existing"
        openscad.build("plate",dest)
        before = {p.name:p.read_bytes() for p in dest.iterdir()}
        with self.assertRaises(FileExistsError):
            openscad.build("coupon",dest)
        self.assertEqual(before,{p.name:p.read_bytes() for p in dest.iterdir()})
        with mock.patch.object(scad,"render",side_effect=RuntimeError("fixture render failed")):
            with self.assertRaises(RuntimeError):
                openscad.build("plate",self.root/"failed")
        self.assertFalse((self.root/"failed").exists())
        self.assertFalse(list(self.root.glob(".cadkit-build-*")))
        self.assertEqual(before,{p.name:p.read_bytes() for p in dest.iterdir()})

    def test_mesh_mismatch_does_not_publish_a_build(self):
        with mock.patch.object(openscad,"check_mesh",return_value=({},[{"feature_id":"fixture","status":"fail"}])):
            with self.assertRaisesRegex(RuntimeError,"fixture"):
                openscad.build("plate",self.root/"wrong")
        self.assertFalse((self.root/"wrong").exists())

    def test_parameter_bytes_are_captured_once_for_render_and_receipt(self):
        path = self.root/"params.csv"
        original = openscad.register_csv(openscad.default_register("plate")).encode()
        path.write_bytes(original)
        read_bytes = Path.read_bytes
        reads = []

        def snapshot(file):
            if file == path:
                reads.append(file)
                if len(reads) > 1:
                    raise AssertionError("Input CSV was read twice; concurrent edits could change the receipt")
            return read_bytes(file)

        with mock.patch.object(Path,"read_bytes",snapshot):
            record = openscad.build("plate",self.root/"snapshot",path)
        self.assertEqual(len(reads),1)
        self.assertEqual((self.root/"snapshot/parameters.csv").read_bytes(),original)
        self.assertEqual(record["input_sha256"]["parameters"],hashlib.sha256(original).hexdigest())


if __name__ == "__main__":
    unittest.main()
