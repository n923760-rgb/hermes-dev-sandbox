# hermes-dev-sandbox

Hermes development qualification.

## Text statistics CLI

With Python 3.11 or newer, run the dependency-free CLI from the repository root:

```bash
python3 -m text_stats path/to/input.txt
```

For a file containing `hello world` on the first line and `one more line` on the second, the output is:

```text
Lines: 2
Words: 5
```

Input must be UTF-8. Lines follow Python's `str.splitlines()` semantics, including blank lines; a final line break does not add another line. Words are separated by whitespace. An empty file yields zero for both counts. If the file cannot be read or decoded, the CLI prints a diagnostic to stderr and exits with status 1. This pilot reads the entire input into memory and is intended for small files.

## Tests

```bash
python3 -m unittest discover -s tests -v
```
