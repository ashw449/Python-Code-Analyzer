# Python-Code-Analyzer

A lightweight Python command-line tool that scans a project directory and reports source-code statistics: code, comment, and blank lines, file sizes, and language breakdowns.

## Features

- Recursively scan a project directory.
- Count total, code, comment, and blank lines.
- Summarize files by programming language.
- Display the largest files by code-line count.
- Respect common root `.gitignore` patterns.
- Skip common generated and dependency directories.
- Filter files by minimum code-line count.
- Export file-level reports to CSV or JSON.
- Use interactive prompts or command-line arguments.

## Requirements

- Python 3.10+
- `pandas`

## Installation

1. Clone the repository:

```bash
git clone [https://github.com/ashw449/Python-Code-Analyzer.git](https://github.com/ashw449/Python-Code-Analyzer.git)
cd Python-Code-Analyzer

```

2. Create and activate a virtual environment:

```bash
python -m venv .venv

```

**Windows (PowerShell):**

```powershell
.venv\Scripts\activate

```

**macOS / Linux:**

```bash
source .venv/bin/activate

```

3. Install dependencies:

```bash
python -m pip install -r requirements.txt

```

## Usage

Interactive mode:

```bash
python analyzer.py

```

Scan the current directory or a specific project path:

```bash
python analyzer.py .
python analyzer.py /path/to/project

```

Show the 10 largest files:

```bash
python analyzer.py . --top 10

```

Only include files with at least 20 code lines:

```bash
python analyzer.py . --min-lines 20

```

Ignore additional directories:

```bash
python analyzer.py . --ignore migrations docs

```

Export file-level results:

```bash
python analyzer.py . --export report.csv
python analyzer.py . --export report.json

```

Export without printing summary tables:

```bash
python analyzer.py . --quiet --export report.csv

```

View all options:

```bash
python analyzer.py --help

```

## Report Contents

* **Project summary:** file count, total size, total lines, code lines, comment lines, blank lines, and code density.
* **Language breakdown:** file and line totals grouped by language.
* **Largest files:** files ranked by code-line count.

## Supported File Types

Python, JavaScript, TypeScript, Java, C, C++, C#, Go, Rust, Ruby, PHP, Swift, Kotlin, Dart, Perl, Lua, Scala, Haskell, SQL, shell scripts, YAML, TOML, JSON, XML, HTML, CSS, and Markdown.

## Limitations

Line counting is heuristic rather than parser-based. Unusual comment placement, nested block comments, and strings containing comment delimiters may be classified imperfectly. The `.gitignore` support covers common simple patterns, not the full Git ignore specification. Compiled `.class` files are not meaningful source inputs; scan `.java` files instead.

## Project Structure

```text
Python-Code-Analyzer/
├── analyzer.py
├── examples/
├── tests/
├── .github/
│   └── FUNDING.yml
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt

```

## Contributing

Issues and pull requests are welcome. Please include a small reproducible example when reporting a counting issue.

## Support the Project

If Python-Code-Analyzer saves you time, you can support its continued development:

* [Patreon](https://www.patreon.com/cw/AshwinRaghu)
* [Buy Me a Coffee](https://buymeacoffee.com/ashw449)

GitHub funding links are configured in [`.github/FUNDING.yml`](https://www.google.com/search?q=.github/FUNDING.yml).

## License

MIT. See [LICENSE](https://www.google.com/search?q=LICENSE).
