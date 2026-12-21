import importlib.util, subprocess, zipfile
from pathlib import Path
from unittest.mock import patch
MODULE=Path(__file__).parents[1]/"tools"/"ekta_archive_publish.py"
SPEC=importlib.util.spec_from_file_location("ekta_archive_publish",MODULE)
publisher=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(publisher)
def make_zip(path):
    with zipfile.ZipFile(path,"w") as z: z.writestr("README.md","EKTA test archive")
def test_zip_integrity_and_content_addressed_tag(tmp_path):
    p=tmp_path/"test bundle.zip"; make_zip(p); d=publisher.inspect_file(p)
    assert d["zip_integrity"]=="PASS" and d["zip_entries"]==1 and len(d["sha256"])==64
    assert publisher.safe_tag(p.name,d["sha256"]).endswith(d["sha256"][:12])
def test_invalid_zip_rejected(tmp_path):
    p=tmp_path/"broken.zip"; p.write_bytes(b"not zip")
    try: publisher.inspect_file(p)
    except publisher.PublishError as e: assert "invalid ZIP" in str(e)
    else: raise AssertionError("invalid ZIP accepted")
def test_empty_file_rejected(tmp_path):
    p=tmp_path/"empty.bin"; p.write_bytes(b"")
    try: publisher.inspect_file(p)
    except publisher.PublishError as e: assert "empty" in str(e)
    else: raise AssertionError("empty file accepted")
def test_dry_run_does_not_call_gh(tmp_path):
    p=tmp_path/"offline.zip"; make_zip(p)
    with patch.object(publisher.shutil,"which",side_effect=AssertionError("gh called")):
        result=publisher.publish(p,dry_run=True)
    assert result["status"]=="DRY_RUN"
def test_existing_release_tag_never_overwritten(tmp_path):
    p=tmp_path/"archive.zip"; make_zip(p)
    with patch.object(publisher.shutil,"which",return_value="/usr/bin/gh"),patch.object(publisher.subprocess,"run",return_value=subprocess.CompletedProcess([],0,"exists","")) as run:
        try: publisher.publish(p,tag="existing-tag")
        except publisher.PublishError as e: assert "refusing overwrite" in str(e)
        else: raise AssertionError("existing tag overwritten")
        assert run.call_count==1

def test_symlink_input_rejected(tmp_path):
    real=tmp_path/"real.zip"; make_zip(real)
    link=tmp_path/"alias.zip"
    link.symlink_to(real)
    try: publisher.inspect_file(link)
    except publisher.PublishError as e: assert "symlink" in str(e)
    else: raise AssertionError("symlink input accepted")
