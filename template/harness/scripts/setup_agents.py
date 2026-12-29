#!/usr/bin/env python3
"""
Multi-Agent Entrypoint Installer & Verifier for LouisAiHarness.

Zero external dependencies (Python 3.8+ standard library only).
Copies all multi-agent auto-hook files from `harness/templates/` into the
project root so every major AI coding tool and model family automatically
attaches to the harness without the user having to say "read AGENTS.md".

Supported tools & ecosystems:
  - AGENTS.md                        -> OpenAI Codex / ChatGPT, OpenCode, Antigravity,
                                        GitHub Copilot, Cursor, Windsurf, Cline, Roo Code,
                                        Aider, Zed, Amp, Devin (universal standard)
  - CLAUDE.md                        -> Anthropic Claude Code, Claude Desktop / Agent SDK
  - GEMINI.md                        -> Google Antigravity, Gemini CLI, Gemini Code Assist
  - .github/copilot-instructions.md  -> GitHub Copilot (IDE, CLI, GitHub.com Agent)
  - .cursor/rules/harness.mdc        -> Cursor (modern alwaysApply rule)
  - .windsurf/rules/harness.md       -> Windsurf (always_on rule)
  - .clinerules/harness.md           -> Cline (multi-model: DeepSeek, Gemini, Claude, GPT, ecc.)
  - .roo/rules/harness.md            -> Roo Code (multi-model: DeepSeek, Gemini, Claude, GPT, ecc.)

Usage:
  python harness/scripts/setup_agents.py                 # Install missing entrypoints
  python harness/scripts/setup_agents.py --force         # Overwrite/sync all entrypoints
  python harness/scripts/setup_agents.py --check         # Verify all entrypoints exist (exit 1 if missing)
  python harness/scripts/setup_agents.py --root path/dir # Target a specific project root
"""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path
from typing import List, Tuple

ENTRYPOINT_MAP: List[Tuple[str, str, str]] = [
    (
        "AGENTS.md",
        "AGENTS.md",
        "Universal (OpenAI Codex/ChatGPT, OpenCode, Antigravity, Copilot, Cursor, Windsurf, Cline, Roo, Aider)",
    ),
    (
        "CLAUDE.md",
        "CLAUDE.md",
        "Anthropic (Claude Code, Claude Desktop / Agent SDK)",
    ),
    (
        "GEMINI.md",
        "GEMINI.md",
        "Google (Antigravity, Gemini CLI, Gemini Code Assist)",
    ),
    (
        "copilot-instructions.md",
        ".github/copilot-instructions.md",
        "GitHub Copilot (VS Code, JetBrains, CLI, GitHub.com)",
    ),
    (
        "cursor-harness.mdc",
        ".cursor/rules/harness.mdc",
        "Cursor (alwaysApply rule)",
    ),
    (
        "windsurf-harness.md",
        ".windsurf/rules/harness.md",
        "Windsurf (always_on rule)",
    ),
    (
        "cline-harness.md",
        ".clinerules/harness.md",
        "Cline (multi-model: DeepSeek, Gemini, Claude, GPT, OpenRouter, Ollama)",
    ),
    (
        "roo-harness.md",
        ".roo/rules/harness.md",
        "Roo Code (multi-model: DeepSeek, Gemini, Claude, GPT, OpenRouter, Ollama)",
    ),
]


def main(argv: List[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass

    parser = argparse.ArgumentParser(
        description="Installa o verifica gli entrypoint multi-agente di LouisAiHarness."
    )
    parser.add_argument(
        "--root",
        default=".",
        help="Directory radice del progetto target (default: directory corrente).",
    )
    parser.add_argument(
        "--templates-dir",
        default=None,
        help="Directory sorgente dei template (default: <root>/harness/templates).",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Sovrascrive anche gli entrypoint già presenti nella root (sync completo).",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Modalità sola lettura: verifica che tutti gli entrypoint esistano (exit 1 se ne manca qualcuno).",
    )

    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    templates_dir = (
        Path(args.templates_dir).resolve()
        if args.templates_dir
        else root / "harness" / "templates"
    )

    if not templates_dir.is_dir():
        print(
            f"[ERROR] Directory template non trovata: {templates_dir.as_posix()}",
            file=sys.stderr,
        )
        return 1

    created = 0
    updated = 0
    skipped = 0
    missing = 0

    print(f"=== LouisAiHarness Multi-Agent Setup (root={root.as_posix()}) ===")
    for src_name, dst_rel, label in ENTRYPOINT_MAP:
        src_path = templates_dir / src_name
        dst_path = root / dst_rel

        if not src_path.is_file():
            print(f"[ERROR] Template mancante: {src_path.as_posix()}", file=sys.stderr)
            return 1

        if args.check:
            if dst_path.is_file():
                print(f"[OK]      {dst_rel} — {label}")
            else:
                print(f"[MISSING] {dst_rel} — {label}")
                missing += 1
            continue

        if dst_path.is_file() and not args.force:
            print(f"[KEEP]    {dst_rel} (già presente)")
            skipped += 1
            continue

        dst_path.parent.mkdir(parents=True, exist_ok=True)
        existed = dst_path.is_file()
        shutil.copyfile(src_path, dst_path)
        if existed:
            print(f"[SYNC]    {dst_rel} — {label}")
            updated += 1
        else:
            print(f"[CREATE]  {dst_rel} — {label}")
            created += 1

    if args.check:
        if missing > 0:
            print(
                f"\nMancano {missing} entrypoint. Esegui `python harness/scripts/setup_agents.py` per installarli."
            )
            return 1
        print(f"\nPASS: Tutti gli {len(ENTRYPOINT_MAP)} entrypoint multi-agente sono installati.")
        return 0

    print(
        f"\nCompletato: {created} creati, {updated} aggiornati, {skipped} già presenti."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
