#!/usr/bin/env python3
import argparse
import fnmatch
import os
from pathlib import Path
import sys
import pandas as pd

# Map file extensions to (Language Name, Single-line Prefix, [(Block Start, Block End), ...])
LANGUAGE_MAP = {
    ".py": ("Python", "#", [('"""', '"""'), ("'''", "'''")]),
    ".js": ("JavaScript", "//", [("/*", "*/")]),
    ".ts": ("TypeScript", "//", [("/*", "*/")]),
    ".jsx": ("JavaScript (React)", "//", [("/*", "*/")]),
    ".tsx": ("TypeScript (React)", "//", [("/*", "*/")]),
    ".java": ("Java", "//", [("/*", "*/")]),
    ".class": ("Java Class", "//", [("/*", "*/")]),
    ".c": ("C", "//", [("/*", "*/")]),
    ".cpp": ("C++", "//", [("/*", "*/")]),
    ".h": ("C/C++ Header", "//", [("/*", "*/")]),
    ".cs": ("C#", "//", [("/*", "*/")]),
    ".go": ("Go", "//", [("/*", "*/")]),
    ".rs": ("Rust", "//", [("/*", "*/")]),
    ".rb": ("Ruby", "#", [("=begin", "=end")]),
    ".php": ("PHP", "//", [("/*", "*/")]),
    ".swift": ("Swift", "//", [("/*", "*/")]),
    ".kt": ("Kotlin", "//", [("/*", "*/")]),
    ".dart": ("Dart", "//", [("/*", "*/")]),
    ".pl": ("Perl", "#", [("=pod", "=cut")]),
    ".lua": ("Lua", "--", [("--[[", "]]")]),
    ".scala": ("Scala", "//", [("/*", "*/")]),
    ".hs": ("Haskell", "--", [("{-", "-}")]),
    ".sql": ("SQL", "--", [("/*", "*/")]),
    ".sh": ("Shell/Bash", "#", []),
    ".yaml": ("YAML", "#", []),
    ".yml": ("YAML", "#", []),
    ".toml": ("TOML", "#", []),
    ".json": ("JSON", None, []),
    ".xml": ("XML", None, [("<!--", "-->")]),
    ".html": ("HTML", None, [("<!--", "-->")]),
    ".css": ("CSS", None, [("/*", "*/")]),
    ".md": ("Markdown", None, [("<!--", "-->")]),
}

DEFAULT_DIR = "."

DEFAULT_IGNORE_DIRS = {
    ".git",
    "__pycache__",
    "node_modules",
    "venv",
    ".venv",
    "env",
    "dist",
    "build",
    ".idea",
    ".vscode",
    "target",
    ".next",
}


def load_gitignore_patterns(root_path: Path) -> list[str]:
    """Reads non-empty, non-comment patterns from a root .gitignore file."""
    gitignore_path = root_path / ".gitignore"
    if not gitignore_path.is_file():
        return []

    patterns = []
    try:
        with open(gitignore_path, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                stripped = line.strip()
                if stripped and not stripped.startswith("#") and not stripped.startswith("!"):
                    patterns.append(stripped.rstrip("/"))
    except OSError:
        pass
    return patterns


def is_ignored(rel_path: str, name: str, patterns: list[str]) -> bool:
    """Checks if a file or directory matches any simple .gitignore pattern."""
    norm_path = rel_path.replace("\\", "/")
    for pattern in patterns:
        if fnmatch.fnmatch(name, pattern) or fnmatch.fnmatch(norm_path, pattern):
            return True
        if fnmatch.fnmatch(norm_path, f"*/{pattern}") or norm_path.startswith(f"{pattern}/"):
            return True
    return False


def analyze_file(
    file_path: Path,
    single_prefix: str | None,
    block_delimiters: list[tuple[str, str]],
) -> dict | None:
    """Counts total, blank, comment (including multi-line/docstrings), and code lines."""
    total_lines = 0
    blank_lines = 0
    comment_lines = 0
    code_lines = 0

    is_python = file_path.suffix.lower() == ".py"
    in_block_end: str | None = None

    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                total_lines += 1
                stripped = line.strip()

                if not stripped:
                    blank_lines += 1
                    continue

                # Case 1: Currently inside a multi-line block comment or docstring
                if in_block_end is not None:
                    end_idx = stripped.find(in_block_end)
                    if end_idx != -1:
                        trailing = stripped[end_idx + len(in_block_end) :].strip()
                        in_block_end = None
                        if trailing and not (single_prefix and trailing.startswith(single_prefix)):
                            code_lines += 1
                        else:
                            comment_lines += 1
                    else:
                        comment_lines += 1
                    continue

                # Case 2: Single-line comment
                if single_prefix and stripped.startswith(single_prefix):
                    comment_lines += 1
                    continue

                # Case 3: Start of a block comment or standalone Python docstring
                matched_block = False
                for start_delim, end_delim in block_delimiters:
                    if stripped.startswith(start_delim):
                        rest = stripped[len(start_delim) :]
                        end_idx = rest.find(end_delim)
                        if end_idx != -1:
                            trailing = rest[end_idx + len(end_delim) :].strip()
                            if trailing and not (single_prefix and trailing.startswith(single_prefix)):
                                code_lines += 1
                            else:
                                comment_lines += 1
                        else:
                            comment_lines += 1
                            in_block_end = end_delim
                        matched_block = True
                        break

                if matched_block:
                    continue

                # Case 4: Standard code line
                code_lines += 1
                # Detect block comments that open mid-line and continue to subsequent lines
                for start_delim, end_delim in block_delimiters:
                    if is_python and start_delim in ('"""', "'''"):
                        continue
                    start_idx = stripped.find(start_delim)
                    if start_idx != -1:
                        rest = stripped[start_idx + len(start_delim) :]
                        if end_delim not in rest:
                            in_block_end = end_delim
                            break

    except (OSError, IOError) as e:
        print(f"Warning: Skipping {file_path} ({e})", file=sys.stderr)
        return None

    size_kb = round(file_path.stat().st_size / 1024, 2)

    return {
        "file_name": file_path.name,
        "relative_path": str(file_path),
        "extension": file_path.suffix.lower(),
        "size_kb": size_kb,
        "total_lines": total_lines,
        "code_lines": code_lines,
        "comment_lines": comment_lines,
        "blank_lines": blank_lines,
    }


def scan_directory(
    target_dir: str,
    ignore_dirs: set[str] | None = None,
    min_lines: int = 0,
    use_gitignore: bool = True,
) -> pd.DataFrame:
    """Walks through the directory and compiles statistics into a Pandas DataFrame."""
    if ignore_dirs is None:
        ignore_dirs = DEFAULT_IGNORE_DIRS

    root_path = Path(target_dir).resolve()
    gitignore_patterns = load_gitignore_patterns(root_path) if use_gitignore else []
    records = []

    for current_root, dirs, files in os.walk(root_path):
        rel_root = Path(current_root).relative_to(root_path)

        # Prune ignored directories in-place so os.walk skips them
        pruned_dirs = []
        for d in dirs:
            if d in ignore_dirs:
                continue
            rel_dir = str(rel_root / d) if str(rel_root) != "." else d
            if gitignore_patterns and is_ignored(rel_dir, d, gitignore_patterns):
                continue
            pruned_dirs.append(d)
        dirs[:] = pruned_dirs

        for file in files:
            file_path = Path(current_root) / file
            rel_file = str(file_path.relative_to(root_path))

            if gitignore_patterns and is_ignored(rel_file, file, gitignore_patterns):
                continue

            ext = file_path.suffix.lower()
            if ext in LANGUAGE_MAP:
                lang_name, single_prefix, block_delimiters = LANGUAGE_MAP[ext]
                stats = analyze_file(file_path, single_prefix, block_delimiters)

                if stats and stats["code_lines"] >= min_lines:
                    stats["language"] = lang_name
                    stats["relative_path"] = rel_file
                    records.append(stats)

    df = pd.DataFrame(records)
    if df.empty:
        return df

    df["code_density_%"] = (
        (df["code_lines"] / df["total_lines"].replace(0, pd.NA)) * 100
    ).round(1)
    df["comment_ratio_%"] = (
        (df["comment_lines"] / df["code_lines"].replace(0, pd.NA)) * 100
    ).round(1)

    return df


def print_report(df: pd.DataFrame, top_n: int = 5):
    """Generates and prints formatted summary tables from the DataFrame."""
    if df.empty:
        print("No matching source code files found.")
        return

    total_lines = df["total_lines"].sum()
    code_lines = df["code_lines"].sum()
    comment_lines = df["comment_lines"].sum()
    blank_lines = df["blank_lines"].sum()

    density = (code_lines / total_lines * 100) if total_lines > 0 else 0.0
    comment_ratio = (comment_lines / code_lines * 100) if code_lines > 0 else 0.0

    # 1. Overall Project Summary
    print("\n" + "=" * 60)
    print("PROJECT SUMMARY")
    print("=" * 60)
    print(f"Total Files   : {len(df):,}")
    print(f"Total Size    : {df['size_kb'].sum():,.2f} KB")
    print(f"Total Lines   : {total_lines:,}")
    print(f"Code Lines    : {code_lines:,} ({density:.1f}% density)")
    print(f"Comment Lines : {comment_lines:,} ({comment_ratio:.1f}% of code)")
    print(f"Blank Lines   : {blank_lines:,}")

    # 2. Language Breakdown
    lang_summary = (
        df.groupby("language")
        .agg(
            files=("file_name", "count"),
            size_kb=("size_kb", "sum"),
            total_lines=("total_lines", "sum"),
            code_lines=("code_lines", "sum"),
            comment_lines=("comment_lines", "sum"),
            blank_lines=("blank_lines", "sum"),
        )
        .sort_values(by="code_lines", ascending=False)
    )

    if code_lines > 0:
        lang_summary["share_%"] = (
            (lang_summary["code_lines"] / code_lines) * 100
        ).round(1)
    else:
        lang_summary["share_%"] = 0.0

    print("\n" + "=" * 60)
    print("BREAKDOWN BY LANGUAGE")
    print("=" * 60)
    print(lang_summary.to_string())

    # 3. Top N Largest Files
    if top_n > 0:
        top_files = df.nlargest(top_n, "code_lines")[
            ["relative_path", "language", "code_lines", "comment_lines", "size_kb"]
        ]
        print("\n" + "=" * 60)
        print(f"TOP {min(top_n, len(df))} LARGEST FILES (by Code Lines)")
        print("=" * 60)
        print(top_files.to_string(index=False))


def export_report(df: pd.DataFrame, export: str):
    """Exports the statistics DataFrame to CSV or JSON."""
    if df.empty:
        print("\nSkipping export: no data to save.")
        return

    export_path = Path(export)
    suffix = export_path.suffix.lower()

    if suffix == ".csv":
        df.to_csv(export_path, index=False)
        print(f"\nExported CSV report to '{export_path}'.")
    elif suffix == ".json":
        df.to_json(export_path, orient="records", indent=2)
        print(f"\nExported JSON report to '{export_path}'.")
    else:
        print(
            f"\nError: Unsupported export format '{suffix}'. Use .csv or .json.",
            file=sys.stderr,
        )


def run_analysis(
    directory: str,
    ignore_dirs: set[str],
    min_lines: int = 0,
    top_n: int = 5,
    export: str | None = None,
    quiet: bool = False,
    use_gitignore: bool = True,
):
    """Shared execution flow for both CLI and interactive modes."""
    resolved = Path(directory).resolve()
    if not quiet:
        print(f"Scanning '{resolved}'...")

    stats_df = scan_directory(
        directory,
        ignore_dirs=ignore_dirs,
        min_lines=min_lines,
        use_gitignore=use_gitignore,
    )

    if not quiet:
        print_report(stats_df, top_n=top_n)

    if export:
        export_report(stats_df, export)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="code-stats",
        description="Analyze codebase statistics (LOC, comments, blanks, language breakdown) using pandas.",
    )
    parser.add_argument(
        "directory",
        nargs="?",
        default=DEFAULT_DIR,
        help="Target directory to scan (default: current working directory).",
    )
    parser.add_argument(
        "-I",
        "--interactive",
        action="store_true",
        help="Run in interactive prompt mode (also used automatically when no arguments are given).",
    )
    parser.add_argument(
        "-t",
        "--top",
        type=int,
        default=5,
        help="Number of largest files to display (default: 5; set to 0 to hide).",
    )
    parser.add_argument(
        "-m",
        "--min-lines",
        type=int,
        default=0,
        help="Only include files with at least this many code lines (default: 0).",
    )
    parser.add_argument(
        "-i",
        "--ignore",
        nargs="+",
        default=[],
        help="Additional directory names to ignore (e.g., --ignore migrations docs).",
    )
    parser.add_argument(
        "--no-gitignore",
        action="store_true",
        help="Do not skip files/directories listed in .gitignore.",
    )
    parser.add_argument(
        "-e",
        "--export",
        type=str,
        help="Export file-level statistics to a CSV or JSON file (e.g., report.csv or report.json).",
    )
    parser.add_argument(
        "-q",
        "--quiet",
        action="store_true",
        help="Suppress console summary tables (useful when exporting directly to a file).",
    )
    return parser


def run_interactive():
    print("Python code analyzer (Interactive Mode).")
    while True:
        directory = input(
            f"\nEnter the directory [default: {Path(DEFAULT_DIR).resolve()}] (or 'q' to quit): "
        ).strip()
        if directory.lower() == "q":
            print("Exiting.")
            break

        if not directory:
            directory = DEFAULT_DIR

        if not os.path.isdir(directory):
            print(f"Error: '{directory}' is not a valid directory.", file=sys.stderr)
            continue

        min_lines_input = input("Minimum lines per file [default: 0]: ").strip()
        min_lines = int(min_lines_input) if min_lines_input.isdigit() else 0

        top_input = input("Number of top files to display [default: 5]: ").strip()
        top_n = int(top_input) if top_input.isdigit() else 5

        ignore_input = input(
            "Additional directories to ignore (comma-separated, blank for default): "
        ).strip()
        ignore_dirs = (
            DEFAULT_IGNORE_DIRS.union(
                {d.strip() for d in ignore_input.split(",") if d.strip()}
            )
            if ignore_input
            else DEFAULT_IGNORE_DIRS
        )

        use_gitignore = input("Respect .gitignore? (Y/n): ").strip().lower() != "n"
        quiet = input("Quiet mode? (y/N): ").strip().lower() == "y"
        export = input("Export file path (.csv/.json, blank to skip): ").strip() or None

        run_analysis(
            directory=directory,
            ignore_dirs=ignore_dirs,
            min_lines=min_lines,
            top_n=top_n,
            export=export,
            quiet=quiet,
            use_gitignore=use_gitignore,
        )


def main():
    parser = build_parser()

    if len(sys.argv) == 1:
        run_interactive()
        return

    args = parser.parse_args()

    if args.interactive:
        run_interactive()
        return

    if not os.path.isdir(args.directory):
        print(f"Error: '{args.directory}' is not a valid directory.", file=sys.stderr)
        sys.exit(1)

    ignore_dirs = DEFAULT_IGNORE_DIRS.union(args.ignore)
    run_analysis(
        directory=args.directory,
        ignore_dirs=ignore_dirs,
        min_lines=args.min_lines,
        top_n=args.top,
        export=args.export,
        quiet=args.quiet,
        use_gitignore=not args.no_gitignore,
    )


if __name__ == "__main__":
    main()