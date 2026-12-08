#!/usr/bin/env python3
"""Unit and mocked integration tests for tighten.py."""

from __future__ import annotations

import json
import os
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

import tighten  # noqa: E402


class TestPreservedBlocks(unittest.TestCase):
    def test_fenced_blocks_and_headings_inside_fences(self) -> None:
        md = (
            "## Alpha\n\n"
            "Intro prose.\n\n"
            "```python\n"
            "# comment\n"
            "## not a section heading\n"
            "x = 1\n"
            "```\n\n"
            "~~~~bash\n"
            "echo '```\n"
            "~~~~~\n"
        )
        sanitized, blocks = tighten.extract_preserved_blocks(md)
        self.assertEqual(len(blocks), 2)
        self.assertIn("[[PRESERVED_0]]", sanitized)
        self.assertIn("[[PRESERVED_1]]", sanitized)

        sections = tighten.split_sections(sanitized)
        self.assertEqual(len(sections), 1)
        self.assertEqual(sections[0].title, "Alpha")
        self.assertEqual(sections[0].tokens, ["[[PRESERVED_0]]", "[[PRESERVED_1]]"])

    def test_blockquoted_and_regular_tables_preserved(self) -> None:
        md = (
            "### **1.5 Governance**\n\n"
            "Regular table:\n\n"
            "| Col A | Col B |\n"
            "| :--- | ---: |\n"
            "| x | 1 |\n\n"
            "Blockquoted table:\n\n"
            "> | Artifact | Role |\n"
            "> | --- | --- |\n"
            "> | Contract | Dual |\n\n"
            "Prose with | pipe | characters is not a table.\n"
        )
        sanitized, blocks = tighten.extract_preserved_blocks(md)
        self.assertEqual(len(blocks), 2)
        self.assertIn("> | Artifact | Role |", blocks["[[PRESERVED_1]]"])
        self.assertIn("Prose with | pipe | characters is not a table.", sanitized)

    def test_restore_recovers_dropped_deduplicates_and_avoids_nested_collision(self) -> None:
        blocks = {
            "[[PRESERVED_0]]": "```\nliteral [[PRESERVED_1]] inside code\n```",
            "[[PRESERVED_1]]": "| A | B |\n|---|---|\n| 1 | 2 |",
        }
        # Model duplicated PRESERVED_0 and dropped PRESERVED_1
        rewritten = "Text.\n\n[[PRESERVED_0]]\n\nExtra [[PRESERVED_0]]"
        restored = tighten.restore_preserved_blocks(
            rewritten, ["[[PRESERVED_0]]", "[[PRESERVED_1]]"], blocks, "Sec"
        )
        self.assertEqual(restored.count("literal [[PRESERVED_1]] inside code"), 1)
        self.assertIn("| A | B |", restored)


class TestSplittingAndBudgets(unittest.TestCase):
    def test_splits_h1_h2_h3_duplicate_titles_and_introduction_heading(self) -> None:
        md = (
            "Preamble text here.\n\n"
            "# Chapter 1\n\n"
            "## Introduction\n\n"
            "First introduction body.\n\n"
            "## Overview\n\n"
            "First overview.\n\n"
            "## Overview\n\n"
            "Second overview.\n\n"
            "---\n"
        )
        sanitized, _ = tighten.extract_preserved_blocks(md)
        sections = tighten.split_sections(sanitized)
        self.assertEqual(len(sections), 5)

        self.assertEqual(sections[0].heading, "")
        self.assertEqual(sections[0].title, "Preamble")
        self.assertTrue(sections[0].rewrite)

        self.assertEqual(sections[1].heading, "# Chapter 1")
        self.assertFalse(sections[1].rewrite)

        self.assertEqual(sections[2].heading, "## Introduction")
        self.assertTrue(sections[2].rewrite)

        self.assertEqual(sections[3].title, "Overview")
        self.assertEqual(sections[4].title, "Overview")
        self.assertNotEqual(sections[3].id, sections[4].id)
        self.assertTrue(sections[4].has_hr)

    def test_compute_target_words_never_expands_short_sections(self) -> None:
        self.assertEqual(tighten.compute_target_words(0, 0.55), 0)
        self.assertEqual(tighten.compute_target_words(4, 0.55), 2)
        self.assertEqual(tighten.compute_target_words(44, 0.55), 24)
        self.assertEqual(tighten.compute_target_words(200, 0.55), 110)
        self.assertLessEqual(tighten.compute_target_words(10, 1.5), 10)

    def test_parses_real_guide_if_present(self) -> None:
        guide = SCRIPT_DIR.parents[3] / "agentic-architecture-guide.md"
        if not guide.is_file():
            self.skipTest("agentic-architecture-guide.md not found in workspace")
        text = guide.read_text(encoding="utf-8")
        sanitized, blocks = tighten.extract_preserved_blocks(text)
        sections = tighten.split_sections(sanitized)
        rewrite_secs = [s for s in sections if s.rewrite]
        # 3 fenced blocks + 5 tables (including blockquoted table in §1.5)
        self.assertEqual(len(blocks), 8)
        self.assertEqual(len(rewrite_secs), 39)


class TestEndToEndMockedPipeline(unittest.TestCase):
    def _run_mocked_pipeline(
        self, md_text: str, audit_status: str = "retained", omit_plan_id: str | None = None
    ) -> tuple[int, str]:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            src = tmp_path / "input.md"
            out = tmp_path / "reworked.md"
            src.write_text(md_text, encoding="utf-8")

            def fake_run_agy(prompt: str, schema_path: Path | None = None, timeout: int = 300) -> str:
                if schema_path and schema_path.name == "claims_schema.json":
                    sec_line = next(
                        ln for ln in prompt.splitlines() if ln.startswith("SECTION ID: ")
                    )
                    sec_id = sec_line.split(": ", 1)[1].strip()
                    return json.dumps({"claims": [f"Claim for {sec_id}"]})

                if schema_path and schema_path.name == "plan_schema.json":
                    sections_out = []
                    for line in prompt.splitlines():
                        if line.startswith("### ["):
                            # ### [sec_0] Title
                            rest = line[5:]
                            sec_id, _, title = rest.partition("] ")
                            if sec_id == omit_plan_id:
                                continue
                            sections_out.append(
                                {
                                    "id": sec_id,
                                    "title": title,
                                    "keep_claims": [f"Claim for {sec_id}"],
                                    "drop_duplicates": [],
                                }
                            )
                    return json.dumps({"sections": sections_out})

                if schema_path and schema_path.name == "audit_schema.json":
                    claims_line = next(
                        ln for ln in prompt.splitlines() if ln.startswith("[")
                    )
                    claims = json.loads(claims_line)
                    # Verify the body passed to audit is non-empty!
                    body = prompt.split("REWRITTEN SECTION:\n", 1)[1].strip()
                    self.assertTrue(len(body) > 0, f"Empty body passed to audit: {prompt}")
                    return json.dumps(
                        {
                            "results": [
                                {
                                    "claim": c,
                                    "status": audit_status,
                                    "reason": "checked",
                                }
                                for c in claims
                            ]
                        }
                    )

                # Stage 3 rewrite: include injected subheading to verify audit resilience
                tokens = tighten.TOKEN_RE.findall(prompt.split("ORIGINAL TEXT:\n", 1)[1])
                tok_text = "\n".join(f"[[PRESERVED_{t}]]" for t in tokens)
                return f"Tightened prose.\n\n### Accidental Subheading\n\nMore prose.\n\n{tok_text}".strip()

            with patch.object(tighten, "run_agy", side_effect=fake_run_agy):
                rc = tighten.main(str(src), 0.55, output_file=str(out), max_workers=2)
            return rc, out.read_text(encoding="utf-8")

    def test_pipeline_success_preserves_tables_duplicates_and_introduction(self) -> None:
        md = (
            "## Introduction\n\n"
            "Intro prose words here.\n\n"
            "## Repeated\n\n"
            "First repeated section.\n\n"
            "> | A | B |\n"
            "> | - | - |\n"
            "> | 1 | 2 |\n\n"
            "## Repeated\n\n"
            "Second repeated section.\n"
        )
        rc, reworked = self._run_mocked_pipeline(md, audit_status="retained", omit_plan_id="sec_2")
        self.assertEqual(rc, 0)
        self.assertIn("## Introduction", reworked)
        self.assertEqual(reworked.count("## Repeated"), 2)
        self.assertIn("> | A | B |", reworked)

    def test_pipeline_returns_1_on_dropped_claim(self) -> None:
        md = "## Only Section\n\nSome content here.\n"
        rc, _ = self._run_mocked_pipeline(md, audit_status="dropped")
        self.assertEqual(rc, 1)


class TestCLIAndExecutable(unittest.TestCase):
    def test_shebang_and_executable_invocation(self) -> None:
        script = SCRIPT_DIR / "tighten.py"
        first_line = script.read_text(encoding="utf-8").splitlines()[0]
        self.assertEqual(first_line, "#!/usr/bin/env python3")
        mode = script.stat().st_mode
        if not (mode & stat.S_IXUSR):
            os.chmod(script, mode | stat.S_IXUSR)

        help_res = subprocess.run(
            [str(script), "--help"], capture_output=True, text=True, check=False
        )
        self.assertEqual(help_res.returncode, 0, help_res.stderr)
        self.assertIn("input_file", help_res.stdout)

        missing_res = subprocess.run(
            [str(script)], capture_output=True, text=True, check=False
        )
        self.assertNotEqual(missing_res.returncode, 0)


if __name__ == "__main__":
    unittest.main()
