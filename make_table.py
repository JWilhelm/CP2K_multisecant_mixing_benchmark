#!/usr/bin/env python3
"""Evaluate outputs/current_master and outputs/pull_request and write table_all_cases.md.

A run counts as right if the SCF converged and its energy agrees with the reference energy of the system
(BROYDEN_MIXING, EPS_SCF 1.0E-9) within 1.0E-6 Ha.
"""
import os
import re

LIMIT = 1.0e-6  # Ha
VERSIONS = [("current_master", "the current CP2K master"), ("pull_request", "this pull request")]
SETTINGS = [("broyden", "BROYDEN_MIXING (control)"), ("multisecant_default", "MULTISECANT_MIXING, defaults"),
            ("multisecant_paper", "MULTISECANT_MIXING, values of the paper"),
            ("multisecant_old_defaults", "MULTISECANT_MIXING, R_FACTOR 0.05, MAX_STEP 0.1 (old defaults)")]


def read(path):
    """(SCF steps, energy, state) of one output."""
    if not os.path.exists(path):
        return None
    with open(path, errors="replace") as f:
        text = f.read()
    steps = re.findall(r"^ +(\d+) \S+/Diag\. ", text, re.M)
    energy = re.findall(r"ENERGY\| Total FORCE_EVAL.*?(-?\d+\.\d+)\s*$", text, re.M)
    converged = re.search(r"SCF run converged in +(\d+) steps", text)
    if converged and energy:
        return int(converged.group(1)), float(energy[-1]), "converged"
    if "SCF run NOT converged" in text:
        return int(steps[-1]), None, "not converged"
    if "ABORT" in text:
        return int(steps[-1]) if steps else 0, None, "aborts"
    return int(steps[-1]) if steps else 0, None, "stopped without result"


def table(name_list, settings):
    """Tables of all runs of one test set and the lines of the count table."""
    with open(name_list) as f:
        systems = [n[:-len("_reference")] for n in f.read().split() if n.endswith("_reference")]
    reference = {s: read(f"outputs/current_master/{s}_reference_n2.out")[1] for s in systems}
    lines, summary = [], []
    for setting, title in settings:
        columns = [(v, r) for v, _ in VERSIONS for r in (1, 2)
                   if any(os.path.exists(f"outputs/{v}/{s}_{setting}_n{r}.out") for s in systems)]
        lines += [f"### {title}", "", "| system | reference energy (Ha) | " + " | ".join(
            f"{dict(VERSIONS)[v]}, {r} rank{'s' if r > 1 else ''}" for v, r in columns) + " |",
            "|---|---|" + "---|" * len(columns)]
        counts = {v: [0, 0, 0] for v, _ in columns}
        for s in systems:
            row = [s, f"{reference[s]:.8f}"]
            for v, r in columns:
                result = read(f"outputs/{v}/{s}_{setting}_n{r}.out")
                converged = right = False
                cell = "no output"
                if result is not None:
                    steps, energy, state = result
                    converged = state == "converged"
                    cell = f"{state} ({steps} steps)"
                    if converged:
                        right = abs(energy - reference[s]) <= LIMIT
                        cell = f"{steps}, {energy - reference[s]:+.1e}"
                counts[v] = [counts[v][0] + converged, counts[v][1] + right, counts[v][2] + 1]
                row.append(cell if right else f"**{cell}**")
            lines.append("| " + " | ".join(row) + " |")
        lines.append("")
        for v, (converged, right, total) in counts.items():
            summary.append(f"| {title} | {dict(VERSIONS)[v]} | {converged} of {total} | {right} of {total} |")
    return lines, summary


def main():
    text = ["# All test cases", "",
            "Every cell: SCF steps, then the energy difference to the reference in Ha. **Bold**: not converged, "
            f"or the energy differs by more than {LIMIT:.0e} Ha.", ""]
    for title, name_list, settings in (("First set", "names.txt", SETTINGS),
                                       ("Second set", "names_second_set.txt", SETTINGS[:2])):
        lines, summary = table(name_list, settings)
        text += [f"## {title}", "", "| setting | code | converged | converged to the reference energy |",
                 "|---|---|---|---|"] + summary + [""] + lines
        print(title, *summary, sep="\n")
    with open("table_all_cases.md", "w") as f:
        f.write("\n".join(text))


main()
