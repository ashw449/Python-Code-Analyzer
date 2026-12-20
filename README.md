# 🐍 Python Code Analyzer

**A lightweight yet powerful command-line tool for analyzing Python projects and measuring source-code statistics across multiple programming languages.**

Python Code Analyzer scans project directories recursively and generates detailed reports about source files, code lines, comments, blank lines, file sizes, language distribution, and code density.

Whether you're analyzing a small Python script or an entire software repository, Python Code Analyzer helps you understand your project's structure and composition.

---

## 📌 Features

### 🔍 Project Analysis
- Recursively scan project directories.
- Automatically identify supported programming languages.
- Count total lines, code lines, comment lines, and blank lines.
- Calculate project-wide code density.
- Measure individual source-file sizes.
- Identify the largest files based on code-line count.

### 📊 Language Statistics
- Generate language-wise file statistics.
- Calculate code, comment, and blank lines for each language.
- View total source-code distribution across a project.
- Compare the size and composition of different language groups.

### ⚙️ Smart Filtering
- Respect common root-level `.gitignore` patterns.
- Automatically skip common generated and dependency directories.
- Exclude additional directories using command-line options.
- Filter files based on minimum code-line count.

### 📁 Export and Reporting
- Export detailed file-level reports to CSV.
- Export analysis results to JSON.
- Generate reports containing file paths, language information, line counts, and file sizes.
- Support quiet mode for automated reporting workflows.

### 💻 Flexible Interface
- Interactive mode with prompts.
- Command-line argument support.
- Configurable project directories.
- Customizable report limits and filtering options.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.10+ | Core application |
| Pandas | Data organization and reporting |
| Argparse | Command-line argument handling |
| CSV / JSON | Report generation |
| Pathlib | Filesystem navigation |

---

## 📋 Requirements

- Python 3.10 or later
- pip package manager
- pandas

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/ashw449/Python-Code-Analyzer.git
cd Python-Code-Analyzer
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

**Windows (PowerShell):**

```powershell
.venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**

```cmd
.venv\Scripts\activate.bat
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

---

## 🎯 Usage

Python Code Analyzer supports both interactive and command-line execution.

### Interactive Mode

Start the application without specifying arguments:

```bash
python analyzer.py
```

Follow the prompts to select a project directory and configure the analysis.

### Basic Project Analysis

Analyze the current directory:

```bash
python analyzer.py .
```

Analyze a specific project:

```bash
python analyzer.py /path/to/project
```

### Display the Largest Files

Display the 10 largest files based on code-line count:

```bash
python analyzer.py . --top 10
```

### Filter by Minimum Code Lines

Only include files containing at least 20 code lines:

```bash
python analyzer.py . --min-lines 20
```

### Ignore Additional Directories

Exclude specific directories from the analysis:

```bash
python analyzer.py . --ignore migrations docs
```

### Export Reports

Export file-level statistics to CSV:

```bash
python analyzer.py . --export report.csv
```

Export results to JSON:

```bash
python analyzer.py . --export report.json
```

### Quiet Mode

Export a report without displaying summary tables:

```bash
python analyzer.py . --quiet --export report.csv
```

### View Available Options

```bash
python analyzer.py --help
```

---

## 📊 Report Contents

Python Code Analyzer provides three major categories of analysis.

### 1. Project Summary

Provides an overview of the entire project.

| Metric | Description |
|---|---|
| File Count | Total number of analyzed source files |
| Total Size | Combined size of analyzed files |
| Total Lines | All lines across analyzed files |
| Code Lines | Lines containing source code |
| Comment Lines | Lines identified as comments |
| Blank Lines | Empty or whitespace-only lines |
| Code Density | Percentage of lines classified as code |

### 2. Language Breakdown

Groups analyzed files by programming language.

Includes:
- Language name.
- Number of files.
- Total lines.
- Code lines.
- Comment lines.
- Blank lines.
- Total file size.

### 3. Largest Files

Ranks source files according to their code-line count.

This helps identify:
- Large source files.
- Potentially complex modules.
- Files that may benefit from refactoring.
- Areas of a project that deserve closer inspection.

---

## 🌐 Supported Programming Languages and File Types

Python Code Analyzer supports a broad range of programming languages and configuration formats.

| Category | Supported Languages / Formats |
|---|---|
| General-purpose | Python, Java, C, C++, C#, Go, Rust |
| Web development | JavaScript, TypeScript, PHP, HTML, CSS |
| Mobile development | Swift, Kotlin, Dart |
| Scripting | Ruby, Perl, Lua, Shell |
| Functional / Other | Scala, Haskell, SQL |
| Configuration | YAML, TOML, JSON, XML |
| Documentation | Markdown |

---

## 📂 Project Structure

```text
Python-Code-Analyzer/
│
├── analyzer.py
│
├── examples/
│
├── tests/
│
├── .github/
│   └── FUNDING.yml
│
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

---

## 🧪 Testing

Run the project's test suite using:

```bash
python -m unittest discover -s tests -v
```

Make sure the required dependencies are installed before running the tests.

---

## ⚠️ Limitations

Python Code Analyzer uses heuristic-based line classification rather than language-specific parsers.

Consequently:

- Unusual comment placement may be classified incorrectly.
- Nested block comments may not always be interpreted correctly.
- Strings containing comment delimiters may affect classification.
- `.gitignore` support covers common patterns rather than the complete Git ignore specification.
- Compiled files such as `.class` files are not meaningful source-code inputs. Analyze the original `.java` files instead.

The reported statistics should therefore be treated as estimates rather than compiler-verified measurements.

---

## 🛣️ Future Development

Potential improvements for future releases include:

- [ ] HTML report generation.
- [ ] Graphical visualizations of language distribution.
- [ ] Historical analysis and project comparison.
- [ ] Git repository integration.
- [ ] Improved `.gitignore` compatibility.
- [ ] More advanced language-aware comment detection.
- [ ] Cyclomatic complexity analysis.
- [ ] Duplicate code detection.
- [ ] Configurable analysis profiles.

---

## 🤝 Contributing

Contributions are welcome!

If you would like to improve Python Code Analyzer:

1. Fork this repository.
2. Create a feature branch.
3. Implement your changes.
4. Add or update relevant tests.
5. Submit a pull request.

For bug reports and feature requests, please open an issue with a clear description and, whenever possible, a reproducible example.

---

## ❤️ Support the Project

Python Code Analyzer is a free and open-source project.

If this project saves you time, helps you understand your codebase, or proves useful in your development workflow, consider supporting its continued development.

Your contributions help fund:
- New features and improvements.
- Bug fixes and maintenance.
- Additional open-source Python projects.
- Documentation and testing.

**Support development:**

- ☕ [Buy Me a Coffee](https://buymeacoffee.com/ashw449)
- ❤️ [Support me on Patreon](https://www.patreon.com/cw/AshwinRaghu)

### GitHub Sponsors and Funding

Funding options are configured in:

`.github/FUNDING.yml`

---

## 📜 License

This project is licensed under the **MIT License**.

You are free to use, modify, distribute, and build upon this software in accordance with the license terms.

See the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**Ashwin Raghu**

Independent Python Developer | Open-Source Software Developer

- GitHub: [@ashw449](https://github.com/ashw449)
- Patreon: [Ashwin Raghu](https://www.patreon.com/cw/AshwinRaghu)
- Buy Me a Coffee: [ashw449](https://buymeacoffee.com/ashw449)

---

<p align="center">
  <b>Built with Python. Made for developers.</b>
  <br>
  If you find this project useful, consider giving it a ⭐ on GitHub!
</p>
