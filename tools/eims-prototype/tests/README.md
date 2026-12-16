# EIMS Prototype Test Suite

Run from this directory after installing the package:

```bash
python -m pip install -e .
python -m unittest discover -s tests -v
```

Tests cover key generation, identity creation, signing, verification, tamper rejection and the signed-manifest requirement for QR generation. This is a prototype test suite, not a security certification.
