# hermes-dev-sandbox
Hermes development qualification

## File manifest

`file_manifest.py` produces a deterministic JSON manifest (path, size, mode,
SHA-256) for delivery evidence. It skips `.git`, symlinks and non-regular files.

```bash
python3 file_manifest.py .
python3 file_manifest.py . --exclude '*.pyc' --exclude '__pycache__/*'
```

Tests:

```bash
python3 -m unittest discover -s tests -t . -v
```

Signed approval operational canary.
