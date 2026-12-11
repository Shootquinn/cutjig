"""Process-repo rows of research/sean/jig_test_plan.md: F-16 (Manager bookends) and F-17 (accumulator entries per persona).
Each check is a function of a scratch dir or accumulator text, so the live repo is the zero control and a planted copy is the known-bad control.
F-16: step8.75_manager_open.md and step8.75_manager_close.md exist and the last '## Verdict:' heading of the close reads READY (file times do not
survive a checkout, so the order is read from the verdict).
F-17: every persona that wrote a step8.* report has a 'Cycle 8' line in its accumulator section, a persona of a step8.75_* report has a 'Cycle 8.75' line,
and the header date is 2026-12-09 or later."""
import os
import pathlib
import re

import pytest

import cad_helpers as H

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "research" / "sean" / "cr_scratch"
ACC = ROOT / "research" / "sean" / "accumulator.md"
SECTION = {"manager": "The Manager", "engineer": "The Engineer", "se": "The Software Engineer", "software": "The Software Engineer",
           "systems": "The Systems Engineer", "designer": "The Designer", "loftsman": "The Loftsman", "topologist": "The Topologist",
           "fact": "The Fact-Checker", "writer": "The Writer", "editor": "The Editor"}


def f16_problems(d):
    d = pathlib.Path(d)
    op, cl = d / "step8.75_manager_open.md", d / "step8.75_manager_close.md"
    if not op.exists() or not cl.exists():
        return [f"{n.name} absent" for n in (op, cl) if not n.exists()]
    v = re.findall(r"^## Verdict: *(.+?)\.? *$", cl.read_text(encoding="utf-8"), re.M)
    return [] if v and v[-1] == "READY" else [f"manager close verdict is {v[-1] if v else 'absent'}"]


def personas(d, prefix):
    out = {}
    for p in pathlib.Path(d).glob(prefix + "*.md"):
        tok = re.sub(r"^step8[.0-9]*_", "", p.name).split("_")[0]
        if tok in SECTION:
            out.setdefault(SECTION[tok], []).append(p.name)
    return out


def f17_problems(d, acc_text):
    sections = {m.group(1): m.group(2) for m in re.finditer(r"^### (.+?)\n(.*?)(?=^### |\Z)", acc_text, re.S | re.M)}
    probs = []
    for prefix, tag in (("step8.", "- Cycle 8"), ("step8.75_", "- Cycle 8.75")):
        for name in sorted(personas(d, prefix)):
            if tag not in sections.get(name, ""):
                probs.append(f"{name} has no '{tag}' entry")
    m = re.search(r"^## Last updated: (\d{4}-\d\d-\d\d)", acc_text, re.M)
    if not m or m.group(1) < "2026-12-09":
        probs.append(f"header date {m.group(1) if m else 'absent'} is before 2026-12-09")
    return probs


def _dir(tmp_path, names):
    for n in names:
        (tmp_path / n).write_text("x", encoding="utf-8")
    return tmp_path


@H.label("discriminator", 8)
def test_F16_manager_open_and_close_exist_and_close_is_ready():
    assert f16_problems(SCRATCH) == []


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_F16_control_zero_and_known_bad(tmp_path):
    d = _dir(tmp_path, ["step8.75_manager_open.md", "step8.75_manager_close.md"])
    cl = d / "step8.75_manager_close.md"
    cl.write_text("## Verdict: NOT READY\n\n## Verdict: READY\n", encoding="utf-8")
    assert f16_problems(d) == []
    cl.write_text("## Verdict: NOT READY\n", encoding="utf-8")
    assert f16_problems(d) == ["manager close verdict is NOT READY"]
    cl.write_text("no verdict\n", encoding="utf-8")
    assert f16_problems(d) == ["manager close verdict is absent"]
    (d / "step8.75_manager_close.md").unlink()
    assert f16_problems(d) == ["step8.75_manager_close.md absent"]


@H.label("discriminator", 8)
def test_F17_accumulator_has_cycle_8_entries_for_each_persona_and_a_current_header():
    assert f17_problems(SCRATCH, ACC.read_text(encoding="utf-8")) == []


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_F17_control_zero_and_known_bad(tmp_path):
    d = _dir(tmp_path, ["step8.2_systems_engineer_review.md", "step8.75_se_plan.md", "step8.75_fact_checker_x.md", "step8.1_loftsman_check.md"])
    ok = "# A\n## Last updated: 2026-12-11 (x)\n\n### The Systems Engineer\n- Cycle 8.2 (r)\n### The Software Engineer\n- Cycle 8.75 (p)\n### The Fact-Checker\n- Cycle 8.75 (g)\n### The Loftsman\n- Cycle 8.1 (h)\n"
    assert f17_problems(d, ok) == []
    assert f17_problems(d, ok.replace("- Cycle 8.1 (h)\n", "- Cycle 7 (h)\n")) == ["The Loftsman has no '- Cycle 8' entry"]
    assert f17_problems(d, ok.replace("- Cycle 8.75 (g)", "- Cycle 8.2 (g)")) == ["The Fact-Checker has no '- Cycle 8.75' entry"]
    assert len(f17_problems(d, ok.replace("2026-12-11", "2026-12-05"))) == 1
    assert pytest.approx(len(personas(d, "step8."))) == 4


def f04_problems(d):
    """F-04: a report written after the 8.75 open that says FreeCAD is not installed lists the folders searched. A line starting 'Old:' or a table row is a quote."""
    out = []
    for p in sorted(pathlib.Path(d).glob("step8.75_*.md")):
        for n, ln in enumerate(p.read_text(encoding="utf-8", errors="ignore").split("\n"), 1):
            if re.search(r"freecad is not installed", ln, re.I) and not ln.lstrip().startswith(("Old:", "|")) and not re.search(r"folder|searched|[A-Z]:[/\\]", ln):
                out.append(f"{p.name}:{n}")
    return out


@H.label("discriminator", 8)
def test_F04_no_folderless_not_installed_claim():
    assert f04_problems(SCRATCH) == []


@pytest.mark.invariant
@pytest.mark.green_at_4
def test_control_F04_zero_and_known_bad(tmp_path):
    (tmp_path / "step8.75_a.md").write_text("Old: FreeCAD is not installed\nFreeCAD is not installed (searched D:/Program Files, C:/Program Files)\n", encoding="utf-8")
    assert f04_problems(tmp_path) == []
    (tmp_path / "step8.75_b.md").write_text("ok\nFreeCAD is not installed on this machine.\n", encoding="utf-8")
    assert f04_problems(tmp_path) == ["step8.75_b.md:2"]
