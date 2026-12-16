import hashlib
import json
import zipfile
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
ZIP_DIR = ROOT / "ganjoor_direct_zips"
MANIFEST = ZIP_DIR / "download_manifest.json"
OUT = ROOT / "sources"
REPOS, DATA, AUDIT = OUT / "repos", OUT / "data", OUT / "audit"
SKIP = {".git", "__MACOSX", "node_modules", ".vs", ".idea", "bin", "obj"}
DATA_EXT = {".json", ".jsonl", ".ndjson", ".csv", ".tsv", ".xml", ".yaml",
            ".yml", ".sql", ".sqlite", ".sqlite3", ".s3db", ".db", ".parquet"}


def digest_file(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(262144), b""):
            h.update(chunk)
    return h.hexdigest()


def safe_path(base, name):
    path = PurePosixPath(name)
    if path.is_absolute() or any(p in ("", ".", "..") for p in path.parts):
        return None
    if path.parts and ":" in path.parts[0]:
        return None
    target = (base.joinpath(*path.parts)).resolve()
    root = base.resolve()
    return target if target == root or root in target.parents else None


def relative_member(name):
    parts = PurePosixPath(name).parts
    return PurePosixPath(*parts[1:]) if len(parts) > 1 else PurePosixPath(*parts)


def is_data(path, repo):
    return path.suffix.lower() in DATA_EXT or any(
        token in path.name.lower() for token in ("manifest", "poem", "poet", "verse", "metre")
    ) and any(token in repo.lower() for token in ("data", "embedding"))


def main():
    for directory in (REPOS, DATA, AUDIT):
        directory.mkdir(parents=True, exist_ok=True)
    entries = json.loads(MANIFEST.read_text(encoding="utf-8")) if MANIFEST.exists() else []
    archives = [(x["full_name"].replace("/", "__"), Path(x["zip_file"]))
                for x in entries if x.get("status") == "downloaded"
                and x.get("zip_file") and Path(x["zip_file"]).is_file()]
    seen, repo_reports, data_records = {}, [], []
    total = 0
    for slug, archive_path in archives:
        extracted, data_count, skipped, errors = 0, 0, 0, []
        repo_dir = REPOS / slug
        repo_dir.mkdir(parents=True, exist_ok=True)
        try:
            with zipfile.ZipFile(archive_path) as archive:
                for info in archive.infolist():
                    if info.is_dir():
                        continue
                    rel = relative_member(info.filename)
                    if not rel.parts or any(p in SKIP for p in rel.parts):
                        skipped += 1
                        continue
                    destination = safe_path(repo_dir, str(rel))
                    if destination is None:
                        errors.append("Unsafe path rejected: " + info.filename)
                        continue
                    try:
                        destination.parent.mkdir(parents=True, exist_ok=True)
                        incoming_hash = hashlib.sha256()
                        if destination.exists():
                            with archive.open(info) as src:
                                for chunk in iter(lambda: src.read(262144), b""):
                                    incoming_hash.update(chunk)
                            if digest_file(destination) != incoming_hash.hexdigest():
                                errors.append("Collision preserved: " + str(destination))
                                continue
                        else:
                            with archive.open(info) as src, destination.open("xb") as dst:
                                for chunk in iter(lambda: src.read(262144), b""):
                                    dst.write(chunk)
                        extracted += 1
                        total += 1
                        if is_data(rel, slug):
                            target = DATA / slug / rel
                            target.parent.mkdir(parents=True, exist_ok=True)
                            if not target.exists():
                                target.write_bytes(destination.read_bytes())
                            file_hash = digest_file(target)
                            duplicate = seen.get(file_hash)
                            if duplicate is None:
                                seen[file_hash] = str(target)
                            data_records.append({
                                "repo": slug, "path": str(target), "sha256": file_hash,
                                "size_bytes": target.stat().st_size,
                                "is_canonical_hash": int(duplicate is None),
                                "duplicate_of": duplicate,
                            })
                            data_count += 1
                    except Exception as exc:
                        errors.append(f"{info.filename}: {exc}")
        except (zipfile.BadZipFile, OSError) as exc:
            errors.append(str(exc))
        repo_reports.append({"repo_slug": slug, "zip_file": str(archive_path),
                             "extracted_count": extracted, "data_files_count": data_count,
                             "skipped_count": skipped, "errors": errors})
    report = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "summary": {"zips_processed": len(archives), "total_extracted_files": total,
                    "total_data_files": len(data_records), "unique_data_hashes": len(seen),
                    "duplicate_data_files": sum(x["is_canonical_hash"] == 0 for x in data_records)},
        "repos": repo_reports, "data_files": data_records,
    }
    (AUDIT / "catalog_report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = ["# Ganjoor extracted-source catalog", "",
             f"- ZIPs processed: {len(archives)}",
             f"- Extracted files: {total}",
             f"- Data files: {len(data_records)}", "",
             "| Repository | Extracted | Data | Errors |", "|---|---:|---:|---:|"]
    lines.extend(f"| {r['repo_slug']} | {r['extracted_count']} | {r['data_files_count']} | {len(r['errors'])} |"
                 for r in repo_reports)
    (OUT / "CATALOG.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("ZIP extraction audit completed.")


if __name__ == "__main__":
    main()
