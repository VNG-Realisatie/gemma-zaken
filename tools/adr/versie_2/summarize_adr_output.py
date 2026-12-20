#!/usr/bin/env python3
"""Maak een Markdown-samenvatting van de uitvoer van validate-don-adr.sh."""

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
import os
from pathlib import Path
import re
import sys
from typing import Optional
from urllib.parse import quote


DIAGNOSTICS = re.compile(
    r"^Diagnostics: (\d+) \(errors (\d+), warnings (\d+), info (\d+), hints (\d+)\)$"
)
HEADING = re.compile(r"^(Errors|Warnings|Info|Hints) \((\d+)\)$")
ENTRY = re.compile(r"^\s+\d+\. (.+)$")
API_NAMES = {
    "autorisaties": "Autorisaties",
    "besluiten": "Besluiten",
    "catalogi": "Catalogi",
    "documenten": "Documenten",
    "notificaties": "Notificaties",
    "zaken": "Zaken",
}


@dataclass(frozen=True)
class Diagnostic:
    level: str
    rule: str
    message: str
    raw: str


@dataclass
class Result:
    name: str
    diagnostics: list[Diagnostic]
    declared: tuple[int, int, int, int]


def parse_report(text: str) -> list[Result]:
    sections = re.split(r"^===== (.+?) =====\s*$", text, flags=re.MULTILINE)
    if len(sections) == 1:
        raise ValueError("Geen validatieresultaten met API-secties gevonden.")

    results = []
    for index in range(1, len(sections), 2):
        name, body = sections[index : index + 2]
        summary = re.search(DIAGNOSTICS.pattern, body, flags=re.MULTILINE)
        if summary is None:
            raise ValueError(f"{name}: regel met diagnostiektotalen ontbreekt.")
        total, errors, warnings, info, hints = map(int, summary.groups())
        declared = (errors, warnings, info, hints)
        if total != sum(declared):
            raise ValueError(f"{name}: diagnostiektotalen komen niet overeen.")

        counts = Counter()
        diagnostics = []
        level = rule = message = None
        entry_lines: list[str] = []

        def finish_entry() -> None:
            if rule is None:
                return
            if level is None or message is None or not message:
                raise ValueError(f"{name}: melding voor regel {rule!r} ontbreekt.")
            counts[level] += 1
            diagnostics.append(Diagnostic(level, rule, message, "\n".join(entry_lines)))

        for line in body.splitlines():
            heading = HEADING.fullmatch(line)
            entry = ENTRY.fullmatch(line)
            if heading:
                finish_entry()
                level, rule, message = heading.group(1), None, None
                entry_lines = []
            elif entry:
                finish_entry()
                if level is None:
                    raise ValueError(f"{name}: melding buiten een foutniveau.")
                rule, message = entry.group(1), None
                entry_lines = [line]
            else:
                if rule is not None:
                    entry_lines.append(line)
                if line.startswith("     message: "):
                    if rule is None or message is not None:
                        raise ValueError(f"{name}: onverwachte of dubbele meldingstekst.")
                    message = line[len("     message: ") :].strip()
        finish_entry()

        actual = tuple(counts[level] for level in ("Errors", "Warnings", "Info", "Hints"))
        if actual != declared:
            raise ValueError(
                f"{name}: aantallen in uitvoer {actual} komen niet overeen "
                f"met diagnostiektotalen {declared}."
            )
        results.append(Result(name, diagnostics, declared))
    return results


def table_text(value: str) -> str:
    return value.replace("\\", "\\\\").replace("|", "\\|").replace("\n", " ")


def api_link(name: str, output_dir: Path) -> str:
    repo_root = Path(__file__).resolve().parents[3]
    directory = (repo_root / name).resolve()
    try:
        parts = directory.relative_to(repo_root / "docs" / "standaard").parts
    except ValueError:
        parts = ()

    label = name
    if len(parts) >= 3 and parts[0] in API_NAMES and re.fullmatch(r"\d+\.\d+\.\d+", parts[-1]):
        label = f"{API_NAMES[parts[0]]} API {parts[-1]}"
    label = table_text(label).replace("[", "\\[").replace("]", "\\]")
    target = os.path.relpath(directory / "openapi.yaml", output_dir)
    return f"[{label}]({quote(Path(target).as_posix(), safe='/')})"


def detail_index(results: list[Result]) -> dict[str, dict[str, str]]:
    grouped: dict[str, set[str]] = {}
    for result in results:
        rules = grouped.setdefault(result.name, set())
        rules.update(d.rule for d in result.diagnostics if d.level == "Errors")
    return {
        name: {
            rule: f"api-{index:02}-error-{number:02}.md"
            for number, rule in enumerate(sorted(rules), 1)
        }
        for index, (name, rules) in enumerate(grouped.items(), 1)
    }


def code_block(text: str) -> str:
    longest = max((len(match) for match in re.findall(r"`+", text)), default=0)
    fence = "`" * max(3, longest + 1)
    return f"{fence}\n{text.rstrip(chr(10))}\n{fence}\n"


def render_details(results: list[Result], name: str, rule: str, output_dir: Path) -> str:
    lines = ["# ADR-validatiedetails", "", f"API: {api_link(name, output_dir)}", ""]
    for result in results:
        if result.name == name:
            for diagnostic in result.diagnostics:
                if diagnostic.level == "Errors" and diagnostic.rule == rule:
                    lines.extend([code_block(diagnostic.raw), ""])
    return "\n".join(lines)


def render_report(
    results: list[Result], source: Path, output_dir: Optional[Path] = None,
    details_name: str = "adr-output-details",
) -> str:
    if output_dir is None:
        output_dir = Path.cwd()
    details = detail_index(results)
    groups: dict[str, dict[str, Counter[str]]] = defaultdict(lambda: defaultdict(Counter))
    errors_per_api: dict[str, Counter[str]] = defaultdict(Counter)
    totals = Counter()
    for result in results:
        for diagnostic in result.diagnostics:
            totals[diagnostic.level] += 1
            groups[diagnostic.level][diagnostic.rule][diagnostic.message] += 1
            if diagnostic.level == "Errors":
                errors_per_api[diagnostic.rule][result.name] += 1

    errors = totals["Errors"]
    warnings = totals["Warnings"]
    variants = sum(
        len(messages)
        for level in ("Errors", "Warnings")
        for messages in groups[level].values()
    )
    lines = [
        "# Samenvatting ADR-validatieresultaten",
        "",
        f"Bron: {table_text(str(source))}. Meldingen zijn gegroepeerd op foutniveau en regel;",
        "concrete namen kunnen verschillende meldingsteksten binnen dezelfde regel opleveren.",
        "",
        "## Totaal",
        "",
        "| Foutniveau | Aantal |",
        "|---|---:|",
        f"| Errors | {errors} |",
        f"| Warnings | {warnings} |",
        f"| **Totaal** | **{errors + warnings}** |",
        "",
        f"Er zijn **{len(groups['Errors'])} unieke errorregels** en "
        f"**{len(groups['Warnings'])} unieke warningregels**, met samen "
        f"**{variants} verschillende concrete meldingen**.",
        "",
    ]
    if totals["Info"] or totals["Hints"]:
        lines.extend([
            f"Daarnaast bevat de bron {totals['Info']} info-meldingen en "
            f"{totals['Hints']} hints; die zijn hieronder niet opgenomen.",
            "",
        ])
    lines.extend([
        "## Resultaten per API",
        "",
        "| API-sectie | Errors | Warnings | Totaal |",
        "|---|---:|---:|---:|",
    ])
    for result in results:
        error_count, warning_count = result.declared[:2]
        lines.append(
            f"| {api_link(result.name, output_dir)} | {error_count} | {warning_count} | "
            f"{error_count + warning_count} |"
        )
    lines.extend([
        f"| **Totaal** | **{errors}** | **{warnings}** | **{errors + warnings}** |",
        "",
    ])

    for level, title in (("Errors", "Unieke errors"), ("Warnings", "Unieke warnings")):
        lines.extend([
            f"## {title}",
            "",
            "| Regel | Aantal | Verschillende meldingsteksten | Voorbeeld |",
            "|---|---:|---:|---|",
        ])
        for rule, messages in sorted(
            groups[level].items(), key=lambda item: (-sum(item[1].values()), item[0])
        ):
            example = next(iter(messages))
            lines.append(
                f"| {table_text(rule)} | {sum(messages.values())} | "
                f"{len(messages)} | {table_text(example)} |"
            )
        lines.extend([
            f"| **Totaal** | **{totals[level]}** | "
            f"**{sum(len(messages) for messages in groups[level].values())}** | |",
            "",
        ])
        if level == "Errors":
            lines.extend([
                "### Unieke errorregels per API",
                "",
                "| Regel | API-sectie | Aantal |",
                "|---|---|---:|",
            ])
            for rule, messages in sorted(
                groups[level].items(), key=lambda item: (-sum(item[1].values()), item[0])
            ):
                for index, api_name in enumerate(dict.fromkeys(result.name for result in results)):
                    rule_cell = table_text(rule) if index == 0 else ""
                    count = errors_per_api[rule][api_name]
                    count_cell = str(count)
                    if count:
                        filename = details[api_name][rule]
                        target = quote(f"{details_name}/{filename}", safe="/")
                        count_cell = f"[{count}]({target})"
                    lines.append(
                        f"| {rule_cell} | {api_link(api_name, output_dir)} | "
                        f"{count_cell} |"
                    )
            lines.append("")
    lines.append("De volledige meldingsteksten en paden staan in het bronbestand.")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="Voorbeeld: python3 tools/adr/versie_2/summarize_adr_output.py -o tools/adr/versie_2/adr-output-summary.md",
    )
    parser.add_argument(
        "input",
        nargs="?",
        type=Path,
        default=Path(__file__).with_name("adr-output.txt"),
        help="ADR-uitvoerbestand (standaard: tools/adr/versie_2/adr-output.txt)",
    )
    parser.add_argument(
        "-o", "--output", type=Path, help="Markdown-bestand (standaard: standaarduitvoer)"
    )
    args = parser.parse_args()
    try:
        if args.output and args.input.resolve() == args.output.resolve():
            raise ValueError("Invoer- en uitvoerbestand mogen niet hetzelfde zijn.")
        results = parse_report(args.input.read_text(encoding="utf-8"))
        output_dir = args.output.resolve().parent if args.output else Path.cwd()
        details_name = f"{args.output.stem}-details" if args.output else "adr-output-details"
        details = detail_index(results)
        details_dir = output_dir / details_name
        protected = {args.input.resolve()}
        if args.output:
            protected.add(args.output.resolve())
        detail_paths = [
            details_dir / filename for rules in details.values() for filename in rules.values()
        ]
        if any(path.resolve() in protected for path in detail_paths):
            raise ValueError("Een detailbestand mag niet hetzelfde zijn als het invoer- of uitvoerbestand.")
        report = render_report(results, args.input, output_dir, details_name)
        details_dir.mkdir(parents=True, exist_ok=True)
        for name, rules in details.items():
            for rule, filename in rules.items():
                (details_dir / filename).write_text(
                    render_details(results, name, rule, details_dir), encoding="utf-8"
                )
        if args.output:
            args.output.write_text(report, encoding="utf-8")
        else:
            sys.stdout.write(report)
    except (OSError, UnicodeError, ValueError) as error:
        parser.exit(1, f"Fout bij verwerken van ADR-resultaten: {error}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
