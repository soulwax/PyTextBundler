# pytextbundler

`pytextbundler` bundles all text files in a specified directory into a single `code.txt`, with separators denoting each file’s relative path.

## Installation

```bash
pip install -e .
```

## Usage

```bash
pytextbundler . 
```

- `.` can be replaced by any relative path (`..`, `src`, etc.).
- Output is written to `code.txt` in your current working directory.

---

## License

GPLv3.0 License (see [LICENSE](LICENSE) for details).
