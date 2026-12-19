import unittest
from check_osv_report import collect_findings, count_packages

class OsvReportGateTests(unittest.TestCase):
    def test_empty_report_has_no_packages_and_cannot_certify_cleanliness(self):
        report = {"results": []}
        self.assertEqual([], collect_findings(report))
        self.assertEqual(0, count_packages({"packages": []}))

    def test_deduplicates_findings_across_sources(self):
        vulnerability = {
            "id": "GHSA-example",
            "aliases": ["CVE-2099-0001"],
            "database_specific": {"severity": "HIGH"},
            "affected": [{"ranges": [{"events": [{"introduced": "0"}, {"fixed": "2.0.0"}]}]}],
        }
        report = {"results": [
            {"source": "gradle.lockfile", "packages": [{"package": {"name": "sample", "version": "1.0.0"}, "vulnerabilities": [vulnerability]}]},
            {"source": "verification-metadata.xml", "packages": [{"package": {"name": "sample", "version": "1.0.0"}, "vulnerabilities": [vulnerability]}]},
        ]}
        findings = collect_findings(report)
        sbom = {"packages": [{"name": "sample"}, {"name": "sample"}]}
        self.assertEqual(2, count_packages(sbom))
        self.assertEqual(1, len(findings))
        self.assertEqual(["2.0.0"], findings[0]["fixed_versions"])
        self.assertEqual("HIGH", findings[0]["severity"])

    def test_rejects_malformed_report(self):
        with self.assertRaises(ValueError):
            collect_findings({})
        with self.assertRaises(ValueError):
            count_packages({})

if __name__ == "__main__":
    unittest.main()
