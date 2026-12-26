from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS = Path(__file__).parents[1] / "tools"
sys.path.insert(0, str(TOOLS))

import ekta_aeds
from ekta_aeds import build_source_delivery, verify_delivery
from delivery import ekta_delivery


class AEDSDeliveryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def make_source(self) -> Path:
        source = self.root / "source"
        source.mkdir()
        (source / "README.md").write_text("# Sample\n", encoding="utf-8")
        (source / "src").mkdir()
        (source / "src" / "main.py").write_text("print('EKTA')\n", encoding="utf-8")
        return source

    def build(self, source: Path, output: Path, delivery_id: str) -> dict:
        return build_source_delivery(
            source=source,
            output=output,
            delivery_id=delivery_id,
            name="Sample source bundle",
            version="0.1.0",
            source_revision="abcdef0123456789",
            engine="gzip",
        )

    def test_build_source_delivery_creates_verified_package(self) -> None:
        output = self.root / "delivery"
        result = self.build(self.make_source(), output, "EKTA-AEDS-TEST-001")

        self.assertTrue(result["verified"])
        self.assertTrue(Path(result["archive"]).is_file())
        self.assertTrue(Path(result["manifest"]).is_file())
        report = verify_delivery(output, Path(result["manifest"]))
        self.assertTrue(report["verified"])
        manifest = json.loads(Path(result["manifest"]).read_text(encoding="utf-8"))
        self.assertEqual(manifest["artifact_class"], "SOURCE")
        self.assertEqual(manifest["source"]["revision"], "abcdef0123456789")
        self.assertEqual(len(manifest["artifacts"]), 1)
        self.assertEqual({item["status"] for item in manifest["validation"]}, {"PASS"})

    def test_build_source_delivery_refuses_nonempty_output(self) -> None:
        source = self.make_source()
        output = self.root / "delivery"
        output.mkdir()
        sentinel = output / "keep.txt"
        sentinel.write_text("preserve", encoding="utf-8")

        with self.assertRaisesRegex(ValueError, "empty"):
            self.build(source, output, "EKTA-AEDS-TEST-002")

        self.assertEqual(sentinel.read_text(encoding="utf-8"), "preserve")

    def test_build_rejects_symlink_source_root(self) -> None:
        source = self.make_source()
        source_link = self.root / "source-link"
        source_link.symlink_to(source, target_is_directory=True)
        with self.assertRaisesRegex(ValueError, "symbolic link"):
            self.build(source_link, self.root / "delivery", "EKTA-AEDS-TEST-004")

    def test_build_rejects_symlink_output_path(self) -> None:
        source = self.make_source()
        target = self.root / "empty-target"
        target.mkdir()
        output_link = self.root / "delivery-link"
        output_link.symlink_to(target, target_is_directory=True)

        with self.assertRaisesRegex(ValueError, "symbolic link"):
            self.build(source, output_link, "EKTA-AEDS-TEST-005")
        self.assertTrue(target.is_dir())
        self.assertEqual(list(target.iterdir()), [])

    def test_verify_requires_manifest_inside_delivery_root(self) -> None:
        output = self.root / "delivery"
        result = self.build(self.make_source(), output, "EKTA-AEDS-TEST-006")
        external_manifest = self.root / "external-delivery.json"
        external_manifest.write_bytes(Path(result["manifest"]).read_bytes())

        with self.assertRaisesRegex(ValueError, "inside"):
            verify_delivery(output, external_manifest)

    def test_cli_build_and_verify_commands(self) -> None:
        source = self.make_source()
        output = self.root / "cli-delivery"
        with contextlib.redirect_stdout(io.StringIO()):
            build_result = ekta_aeds.main([
                "source-bundle",
                "--source", str(source),
                "--output", str(output),
                "--delivery-id", "EKTA-AEDS-TEST-009",
                "--name", "CLI Source Bundle",
                "--version", "0.1.0",
                "--source-revision", "abcdef0123456789",
                "--engine", "xz",
            ])
        self.assertEqual(build_result, 0)
        manifest = output / "delivery.json"
        with contextlib.redirect_stdout(io.StringIO()):
            verify_result = ekta_aeds.main([
                "verify",
                "--root", str(output),
                "--manifest", str(manifest),
            ])
        self.assertEqual(verify_result, 0)
        self.assertTrue((output / "CLI-Source-Bundle-0.1.0.ekpak").is_file())

    def test_manifest_generation_does_not_claim_verification(self) -> None:
        root = self.root / "payload"
        root.mkdir()
        (root / "artifact.txt").write_text("data", encoding="utf-8")
        manifest = ekta_delivery.create_manifest(
            root,
            self.root / "manifest.json",
            "EKTA-AEDS-TEST-007",
            "Manifest status test",
            "SOURCE",
            "0.1.0",
            "abcdef0123456789",
            "source-portable",
            "any",
            "any",
            "UNKNOWN",
            "UNKNOWN",
        )
        self.assertEqual(manifest["validation"][0]["status"], "NOT_RUN")

    def test_manifest_cli_marks_pass_after_inventory_verification(self) -> None:
        root = self.root / "payload-cli"
        root.mkdir()
        (root / "artifact.txt").write_text("data", encoding="utf-8")
        manifest_path = self.root / "cli-manifest.json"
        with contextlib.redirect_stdout(io.StringIO()):
            result = ekta_delivery.main([
                "manifest",
                "--root", str(root),
                "--output", str(manifest_path),
                "--delivery-id", "EKTA-AEDS-TEST-008",
                "--name", "CLI manifest test",
                "--kind", "SOURCE",
                "--version", "0.1.0",
                "--source-revision", "abcdef0123456789",
            ])
        self.assertEqual(result, 0)
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertEqual(data["validation"][0]["status"], "PASS")

    def test_verify_delivery_detects_archive_tampering(self) -> None:
        output = self.root / "delivery"
        result = self.build(self.make_source(), output, "EKTA-AEDS-TEST-003")
        archive = Path(result["archive"])
        archive.write_bytes(archive.read_bytes() + b"tamper")

        with self.assertRaises(ValueError):
            verify_delivery(output, Path(result["manifest"]))


if __name__ == "__main__":
    unittest.main()
