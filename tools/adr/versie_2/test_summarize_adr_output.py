import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from urllib.parse import unquote

from summarize_adr_output import api_link, parse_report, render_details, render_report


FIXTURE = """\
DON checker ADR validation output
===== api/one =====
Diagnostics: 3 (errors 2, warnings 1, info 0, hints 0)

Errors (2)
  1. rule:error
     message: First | value
  2. rule:error
     message: Second value
Warnings (1)
  3. rule:warning
     message: Warning

===== api/two =====
Diagnostics: 2 (errors 1, warnings 0, info 1, hints 0)
Errors (1)
  1. rule:error
     message: First | value
Info (1)
  2. rule:info
     message: Informational
"""


class SummaryTests(unittest.TestCase):
    def test_validation_from_another_directory_uses_repository_root(self):
        source_dir = Path(__file__).parent
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "repo"
            script_dir = root / "tools" / "adr" / "versie_2"
            script_dir.mkdir(parents=True)
            for name in ("run-adr-validation.sh", "validate-don-adr.sh", "summarize_adr_output.py"):
                shutil.copy(source_dir / name, script_dir / name)

            for name in (
                "autorisaties/ac/1.1.x/1.1.0",
                "besluiten/brc/1.1.0",
                "catalogi/ztc/1.4.x/1.4.0",
                "documenten/drc/1.8.x/1.8.0",
                "notificaties/nrc/1.1.0",
                "zaken/zrc/1.8.x/1.8.0",
            ):
                api_dir = root / "docs" / "standaard" / name
                api_dir.mkdir(parents=True)
                (api_dir / "openapi.yaml").touch()

            bin_dir = Path(directory) / "bin"
            bin_dir.mkdir()
            npx = bin_dir / "npx"
            npx.write_text(
                "#!/bin/sh\nprintf '%s\\n' 'Diagnostics: 0 (errors 0, warnings 0, info 0, hints 0)'\n",
                encoding="utf-8",
            )
            npx.chmod(0o755)
            environment = os.environ.copy()
            environment["PATH"] = f"{bin_dir}{os.pathsep}{environment['PATH']}"
            completed = subprocess.run(
                ["bash", str(script_dir / "run-adr-validation.sh")],
                cwd=directory,
                env=environment,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(completed.returncode, 0, completed.stderr)
            self.assertEqual((script_dir / "adr-output.txt").read_text().count("Diagnostics:"), 6)
            summary = (script_dir / "adr-output-summary.md").read_text()
            self.assertIn("[Autorisaties API 1.1.0](../../../docs/standaard/autorisaties/ac/1.1.x/1.1.0/openapi.yaml)", summary)
            self.assertIn(summary, completed.stdout)

    def test_counts_variants_and_escapes_markdown(self):
        report = render_report(parse_report(FIXTURE), Path("input.txt"))
        self.assertIn("| Errors | 3 |", report)
        self.assertIn("| Warnings | 1 |", report)
        self.assertIn("| rule:error | 3 | 2 | First \\| value |", report)
        self.assertIn(f"| {api_link('api/two', Path.cwd())} | 1 | 0 | 1 |", report)
        self.assertIn("1 info-meldingen en 0 hints", report)

    def test_error_rules_per_api_include_zero_and_exclude_warnings(self):
        extra_api = (
            "===== api/three =====\n"
            "Diagnostics: 1 (errors 0, warnings 1, info 0, hints 0)\n"
            "Warnings (1)\n"
            "  1. rule:error\n"
            "     message: Warning with the same rule\n"
        )
        report = render_report(parse_report(FIXTURE + extra_api), Path("input.txt"))
        breakdown = report.split("### Unieke errorregels per API\n", 1)[1].split(
            "## Unieke warnings", 1
        )[0]
        self.assertIn(f"| rule:error | {api_link('api/one', Path.cwd())} | [2](adr-output-details/api-01-error-01.md) |", breakdown)
        self.assertIn(f"|  | {api_link('api/two', Path.cwd())} | [1](adr-output-details/api-02-error-01.md) |", breakdown)
        self.assertIn(f"|  | {api_link('api/three', Path.cwd())} | 0 |", breakdown)
        self.assertNotIn("rule:warning", breakdown)

    def test_error_rule_name_reappears_for_each_rule(self):
        fixture = FIXTURE.replace("  2. rule:error", "  2. rule:other")
        report = render_report(parse_report(fixture), Path("input.txt"))
        breakdown = report.split("### Unieke errorregels per API\n", 1)[1].split(
            "## Unieke warnings", 1
        )[0]
        one = api_link("api/one", Path.cwd())
        two = api_link("api/two", Path.cwd())
        self.assertIn(
            f"| rule:error | {one} | [1](adr-output-details/api-01-error-01.md) |\n"
            f"|  | {two} | [1](adr-output-details/api-02-error-01.md) |", breakdown
        )
        self.assertIn(
            f"| rule:other | {one} | [1](adr-output-details/api-01-error-02.md) |\n"
            f"|  | {two} | 0 |", breakdown
        )

    def test_drilldown_links_include_original_details_for_each_api_and_rule(self):
        fixture = FIXTURE.replace(
            "     message: First | value\n",
            "     message: First | value\n"
            "     path: [\"/first\"]\n"
            "     source: /api/openapi.yaml\n"
            "     docs: https://example.test/rule\n",
        ).replace("  2. rule:error", "  2. rule:other")
        script = Path(__file__).with_name("summarize_adr_output.py").resolve()
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "input.txt"
            source.write_text(fixture, encoding="utf-8")
            output = root / "report with spaces.md"
            subprocess.run(
                [sys.executable, str(script), str(source), "-o", str(output)],
                check=True, capture_output=True, text=True,
            )
            report = output.read_text(encoding="utf-8")
            details = root / "report with spaces-details"
            first = (details / "api-01-error-01.md").read_text(encoding="utf-8")
            second = (details / "api-01-error-02.md").read_text(encoding="utf-8")
            page_two = (details / "api-02-error-01.md").read_text(encoding="utf-8")
            self.assertIn("[1](report%20with%20spaces-details/api-01-error-01.md)", report)
            self.assertIn("[1](report%20with%20spaces-details/api-01-error-02.md)", report)
            self.assertIn("[1](report%20with%20spaces-details/api-02-error-01.md)", report)
            self.assertIn('     path: ["/first"]\n     source: /api/openapi.yaml\n'
                          '     docs: https://example.test/rule', first)
            self.assertIn("  1. rule:error", first)
            self.assertNotIn("rule:other", first)
            self.assertIn("  2. rule:other", second)
            self.assertNotIn("rule:error", second)
            self.assertNotIn("Warnings (1)", first)
            self.assertNotIn("Info (1)", page_two)
            self.assertNotIn("Second value", page_two)

            stdout = subprocess.run(
                [sys.executable, str(script), str(source)],
                cwd=root, check=True, capture_output=True, text=True,
            ).stdout
            self.assertIn("[1](adr-output-details/api-01-error-01.md)", stdout)
            self.assertTrue((root / "adr-output-details" / "api-01-error-01.md").is_file())

    def test_detail_page_contains_all_matching_errors_only(self):
        page = render_details(parse_report(FIXTURE), "api/one", "rule:error", Path.cwd())
        self.assertIn("  1. rule:error\n     message: First | value", page)
        self.assertIn("  2. rule:error\n     message: Second value", page)
        self.assertEqual(page.count("rule:error"), 2)
        self.assertNotIn("rule:warning", page)
        self.assertNotIn("Informational", page)

    def test_zero_diagnostics(self):
        result = parse_report(
            "===== empty =====\n"
            "Diagnostics: 0 (errors 0, warnings 0, info 0, hints 0)\n"
        )
        self.assertIn(f"| {api_link('empty', Path.cwd())} | 0 | 0 | 0 |", render_report(result, Path("input")))

    def test_api_links_use_report_location_and_escape_paths(self):
        script = Path(__file__).with_name("summarize_adr_output.py").resolve()
        root = script.parents[3]
        api = "docs/standaard/besluiten/brc/1.1.0"
        zaken = "docs/standaard/zaken/zrc/1.8.x/1.8.0"
        fixture = FIXTURE.replace("api/one", api).replace("api/two", str(root / zaken))
        with tempfile.TemporaryDirectory() as directory:
            temp = Path(directory)
            source = temp / "input.txt"
            source.write_text(fixture, encoding="utf-8")
            output = temp / "report folder" / "report.md"
            output.parent.mkdir()
            subprocess.run(
                [sys.executable, str(script), str(source), "-o", str(output)],
                cwd=temp,
                check=True,
                capture_output=True,
                text=True,
            )
            report = output.read_text(encoding="utf-8")
            target = os.path.relpath(root / api / "openapi.yaml", output.parent)
            link = api_link(api, output.parent)
            self.assertIn("[Besluiten API 1.1.0]", link)
            self.assertEqual(report.count(link), 2)
            self.assertEqual(report.count(api_link(str(root / zaken), output.parent)), 2)
            self.assertEqual((output.parent / unquote(link.split("](", 1)[1][:-1])).resolve(),
                             (output.parent / target).resolve())
            self.assertTrue((output.parent / target).is_file())

        with tempfile.TemporaryDirectory() as directory:
            link = api_link("custom path/[api]#1", Path(directory))
            self.assertIn(r"[custom path/\[api\]#1]", link)
            self.assertIn("custom%20path/%5Bapi%5D%231/openapi.yaml", link)

    def test_rejects_missing_message_and_incomplete_sections(self):
        with self.assertRaisesRegex(ValueError, "melding.*ontbreekt"):
            parse_report(FIXTURE.replace("     message: Warning\n", ""))
        with self.assertRaisesRegex(ValueError, "komen niet overeen"):
            parse_report(FIXTURE.replace("errors 2, warnings 1", "errors 1, warnings 2"))
        with self.assertRaisesRegex(ValueError, "diagnostiektotalen ontbreekt"):
            parse_report("===== missing =====\nDirectory not found\n")
        with self.assertRaisesRegex(ValueError, "Geen validatieresultaten"):
            parse_report("unexpected output\n")

    def test_cli_preserves_existing_output_on_invalid_input(self):
        script = Path(__file__).with_name("summarize_adr_output.py")
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "input.txt"
            output = Path(directory) / "output.md"
            source.write_text("invalid", encoding="utf-8")
            output.write_text("existing", encoding="utf-8")
            completed = subprocess.run(
                [sys.executable, str(script), str(source), "-o", str(output)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertNotEqual(completed.returncode, 0)
            self.assertIn("Fout bij verwerken", completed.stderr)
            self.assertEqual(output.read_text(encoding="utf-8"), "existing")


if __name__ == "__main__":
    unittest.main()
