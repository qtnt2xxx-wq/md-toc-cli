# Markdown ToC Generator (md-toc-cli)

A lightweight Python tool and library to automatically generate Table of Contents (ToC) and unique slug anchor IDs for Markdown files.

## Features
- Parses standard Markdown headers (`#` to `######`).
- Generates clean, GitHub-compatible slug IDs for anchors.
- Outputs indented ToC lists.
- Lightweight with zero external dependencies (pure Python).

## Installation
```bash
git clone https://github.com/qtnt2xxx-wq/md-toc-cli.git
cd md-toc-cli
```

## Usage
```python
from md_toc import generate_toc

toc = generate_toc("README.md")
for item in toc:
    print(item)
```

## License
MIT
