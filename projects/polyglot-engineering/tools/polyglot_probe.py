#!/usr/bin/env python3
"""Detect and smoke-test EKTA's Rust, Go, R, Python and PHP toolchains."""
from __future__ import annotations
import argparse, json, os, shutil, subprocess, sys, tempfile
from pathlib import Path
from typing import Any

LANGUAGES = ("rust", "go", "r", "python", "php")
MARKER = "EKTA_POLYGLOT_OK"
EXECUTABLES = {"rust": "rustc", "go": "go", "r": "Rscript", "python": sys.executable, "php": "php"}
PROGRAMS = {
    "rust": ('fn main() { println!("EKTA_POLYGLOT_OK:rust"); }\n', "main.rs"),
    "go": ('package main\nimport "fmt"\nfunc main() { fmt.Println("EKTA_POLYGLOT_OK:go") }\n', "main.go"),
    "r": ('cat("EKTA_POLYGLOT_OK:r\\n")\n', "main.R"),
    "python": ('print("EKTA_POLYGLOT_OK:python")\n', "main.py"),
    "php": ('<?php echo "EKTA_POLYGLOT_OK:php\\n";\n', "main.php"),
}


def clean_env() -> dict[str, str]:
    keep = ("PATH", "HOME", "TMPDIR", "TEMP", "TMP", "SYSTEMROOT", "WINDIR", "LD_LIBRARY_PATH", "DYLD_LIBRARY_PATH", "DYLD_FALLBACK_LIBRARY_PATH")
    env = {key: value for key, value in os.environ.items() if key in keep}
    env.update({"LANG": "C", "LC_ALL": "C", "GOTOOLCHAIN": "local", "GOPROXY": "off", "GOSUMDB": "off", "GO111MODULE": "off"})
    return env


def version(executable: str, language: str) -> dict[str, Any]:
    path = shutil.which(executable)
    if not path:
        return {"language": language, "status": "NOT_FOUND", "executable": executable}
    args = [path, "version"] if language == "go" else [path, "--version"]
    try:
        result = subprocess.run(args, capture_output=True, text=True, timeout=8, check=False, env=clean_env())
        output = (result.stdout or result.stderr).strip().splitlines()
        return {"language": language, "status": "AVAILABLE" if result.returncode == 0 else "VERSION_ERROR",
                "executable": path, "version": output[0][:240] if output else "", "returncode": result.returncode}
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {"language": language, "status": "ERROR", "executable": path, "error": str(exc)[:240]}


def doctor() -> dict[str, Any]:
    return {"schema_version": "1.0.0", "component": "EKTA Polyglot Probe", "mode": "doctor",
            "toolchains": [version(EXECUTABLES[name], name) for name in LANGUAGES]}


def smoke(language: str) -> dict[str, Any]:
    if language not in PROGRAMS:
        raise ValueError(f"unsupported language: {language}")
    exe = shutil.which(EXECUTABLES[language])
    if not exe:
        return {"language": language, "status": "NOT_RUN", "reason": "toolchain_not_found"}
    source, filename = PROGRAMS[language]
    try:
        with tempfile.TemporaryDirectory(prefix="ekta-polyglot-") as temp:
            root = Path(temp)
            source_path = root / filename
            source_path.write_text(source, encoding="utf-8")
            if language == "rust":
                binary = root / ("probe.exe" if os.name == "nt" else "probe")
                built = subprocess.run([exe, "--edition=2021", str(source_path), "-o", str(binary)],
                    capture_output=True, text=True, timeout=15, check=False, cwd=root, env=clean_env())
                if built.returncode:
                    return {"language": language, "status": "FAIL", "phase": "compile",
                            "returncode": built.returncode, "stderr": built.stderr[-1000:]}
                command = [str(binary)]
            elif language == "go":
                command = [exe, "run", str(source_path)]
            elif language == "r":
                command = [exe, "--vanilla", str(source_path)]
            elif language == "python":
                command = [exe, "-I", str(source_path)]
            else:
                command = [exe, "-n", str(source_path)]
            result = subprocess.run(command, capture_output=True, text=True, timeout=20, check=False, cwd=root, env=clean_env())
            expected, actual = f"{MARKER}:{language}", result.stdout.strip()
            passed = result.returncode == 0 and actual == expected
            return {"language": language, "status": "PASS" if passed else "FAIL",
                    "command": [Path(x).name if x == exe else x for x in command],
                    "returncode": result.returncode, "stdout": actual[:500],
                    "stderr": result.stderr[-1000:], "expected": expected}
    except subprocess.TimeoutExpired:
        return {"language": language, "status": "FAIL", "reason": "timeout"}
    except OSError as exc:
        return {"language": language, "status": "FAIL", "reason": "execution_error", "error": str(exc)[:500]}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("doctor", help="detect installed compilers and interpreters")
    run = sub.add_parser("smoke", help="run fixed hello-world probes")
    run.add_argument("--language", choices=LANGUAGES + ("all",), default="all")
    args = parser.parse_args(argv)
    if args.command == "doctor":
        print(json.dumps(doctor(), indent=2, ensure_ascii=False))
        return 0
    languages = LANGUAGES if args.language == "all" else (args.language,)
    results = [smoke(name) for name in languages]
    print(json.dumps({"schema_version": "1.0.0", "component": "EKTA Polyglot Probe",
                      "mode": "smoke", "results": results}, indent=2, ensure_ascii=False))
    return 0 if any(item["status"] == "PASS" for item in results) and all(item["status"] != "FAIL" for item in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
