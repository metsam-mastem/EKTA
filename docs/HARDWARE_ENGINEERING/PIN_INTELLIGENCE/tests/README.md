# EPF Contract Tests

Run with Python 3:

~~~bash
python -m unittest discover -s tests -v
~~~

These are repository-level smoke tests for JSON syntax and safety/allowlist contract presence. They do not prove firmware compilation, protocol interoperability, electrical safety, PCB correctness or physical operation. Those remain NOT RUN until the hardware and toolchain are available.
