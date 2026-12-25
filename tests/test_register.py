"""Standard-library checks on the claim register and research handoff.

Run python3 -B -m unittest discover -s tests.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGISTER = ROOT / "research" / "README.md"
STATUSES = {"reviewed", "source", "proposed", "open"}
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
# Unreviewed drafts of PR185 are kept byte for byte. These targets are wrong as written:
# three anchors that do not exist and two formulae with the shape of a link.
FROZEN = {
    ("research/reconstruction/december-sweep/04a.md",
     "../../../research/reconstruction/charged-zero-spaces/circles.md#3-overlap-from-the-turn"),
    ("research/reconstruction/december-sweep/04b.md", "K_b+L"),
    ("research/reconstruction/december-sweep/05a.md",
     "../../../research/reconstruction/diagonal-propagation/propagation.md#1-one-domain-from-two-strips"),
    ("research/reconstruction/december-sweep/05b.md",
     "../../../research/reconstruction/charged-zero-spaces/circles.md#5-the-zero-algebra-for-a-local-rule"),
    ("research/reconstruction/december-sweep/09b.md", "W_n(m"),
}


def slug(heading):
    """GitHub-style anchor of a heading."""
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


def anchors(path):
    return {slug(m.group(1)) for m in re.finditer(r"^#+\s+(.*)$", path.read_text(), re.M)}


def rows():
    out = []
    for line in REGISTER.read_text().splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells[0] in ("Label", "---") or set(cells[0]) <= {"-"}:
            continue
        out.append(cells)
    return out


def deps(cell):
    return [] if cell in ("", "none") else [d.strip() for d in cell.split(",")]


class RegisterTest(unittest.TestCase):
    def test_rows_are_well_formed(self):
        for cells in rows():
            self.assertEqual(len(cells), 6, cells[0])
            self.assertIn(cells[4], STATUSES, cells[0])

    def test_pr_rows_are_in_markdown_tables(self):
        docs = (
            (REGISTER, "| Label | Claim | Scope and assumptions | Depends on | Status | Study and review |", 6),
            (REGISTER.parent / "reconstruction" / "README.md",
             "| Register | Internal labels | What the proof supplies |", 3),
        )
        pr_row = re.compile(r"(?m)^\|[ \t]*(PR\d+|\[PR\d+\]\([^)]+\))[ \t]*\|")
        for doc, header, width in docs:
            delimiter = re.compile(r"^\|(?:[ \t]*:?-{3,}:?[ \t]*\|){" + str(width) + "}$")
            for block in re.finditer(r"(?m)^(?:\|[^\n]*(?:\n|$))+", doc.read_text()):
                lines = block.group().splitlines()
                labels = [match.group(1) for match in pr_row.finditer(block.group())]
                if labels:
                    with self.subTest(doc=doc.relative_to(ROOT), first_row=labels[0]):
                        self.assertEqual(lines[0], header)
                        self.assertGreaterEqual(len(lines), 3)
                        self.assertRegex(lines[1], delimiter)

    def test_labels_are_unique(self):
        labels = [c[0] for c in rows()]
        self.assertEqual(len(labels), len(set(labels)))

    def test_proof_map_matches_register(self):
        proof_map = REGISTER.parent / "reconstruction" / "README.md"
        mapped = re.findall(r"^\|\s*\[(PR\d+)\]\(([^)]+)\)", proof_map.read_text(), re.M)
        studies = {r[0]: r[5] for r in rows() if re.fullmatch(r"PR\d+", r[0])}
        # A claim can span multiple studies, as PR111 does.
        self.assertEqual({label for label, _ in mapped}, set(studies))
        self.assertEqual(len(mapped), len(set(mapped)))
        for label, link in mapped:
            with self.subTest(label=label):
                targets = {t.partition("#")[0] for t in LINK.findall(studies[label])}
                self.assertIn("reconstruction/" + link.partition("#")[0], targets)

    def test_dependencies_exist(self):
        labels = {c[0] for c in rows()}
        for cells in rows():
            for d in deps(cells[3]):
                self.assertIn(d, labels, f"{cells[0]} depends on missing {d}")

    def test_no_cycles(self):
        graph = {c[0]: deps(c[3]) for c in rows()}
        done, active = set(), []

        def visit(node):
            self.assertNotIn(node, active, f"cycle through {node}")
            if node in done:
                return
            active.append(node)
            for d in graph[node]:
                visit(d)
            active.pop()
            done.add(node)

        for node in graph:
            visit(node)

    def test_reviewed_claims_have_reviews_and_consistent_status(self):
        for label, _, _, _, status, links in rows():
            if status != "reviewed":
                continue
            targets = [target.partition("#")[0] for target in LINK.findall(links)]
            self.assertTrue(any(t.startswith("reviews/") for t in targets), label)
            study = next(t for t in targets if not t.startswith("reviews/"))
            text = (REGISTER.parent / study).read_text()
            # Match this specific theorem, allowing separate unreviewed claims.
            marker = (r"(?im)^(?:#+\s+|\*\*)(?:theorem |proposition )?"
                      + re.escape(label) + r"(?=[\s.(\[])[^*\n]*\b(?:proposed|unreviewed)\b")
            self.assertNotRegex(text, marker, f"{label} marked reviewed in the register")

    def test_plan_discoverable_from_entry_points(self):
        for doc in (REGISTER, ROOT / "README.md", ROOT / "AGENTS.md"):
            links = LINK.findall(doc.read_text())
            self.assertIn(ROOT / "PLAN.md", [(doc.parent / link.partition("#")[0]).resolve()
                                             for link in links if "PLAN.md" in link])

    def test_local_links_resolve(self):
        docs = [REGISTER, ROOT / "README.md", ROOT / "PLAN.md", ROOT / "AGENTS.md",
                REGISTER.parent / "uniform-inverse.md"]
        docs.extend((ROOT / "notes").glob("*.md"))
        docs.extend((REGISTER.parent / "reconstruction").rglob("*.md"))
        docs.extend((REGISTER.parent / "reviews").rglob("*.md"))
        for doc in docs:
            for target in LINK.findall(doc.read_text()):
                if re.match(r"[a-z]+:", target):
                    continue
                if (doc.relative_to(ROOT).as_posix(), target) in FROZEN:
                    continue
                name, _, frag = target.partition("#")
                path = (doc.parent / name).resolve() if name else doc
                self.assertTrue(path.exists(), f"{doc.relative_to(ROOT)}: missing {target}")
                if frag and path.suffix == ".md":
                    self.assertIn(frag, anchors(path), f"{doc.relative_to(ROOT)}: no anchor {target}")


if __name__ == "__main__":
    unittest.main()
