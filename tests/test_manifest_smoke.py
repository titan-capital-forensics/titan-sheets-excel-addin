import json
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_repo_has_license():
    assert (ROOT / "LICENSE").is_file()


def test_manifest_xml_valid():
    tree = ET.parse(ROOT / "manifest.xml")
    assert tree.getroot() is not None


def test_appsscript_json_valid():
    data = json.loads((ROOT / "appsscript.json").read_text(encoding="utf-8"))
    assert isinstance(data, dict)


def test_taskpane_html_valid():
    html = (ROOT / "taskpane.html").read_text(encoding="utf-8").lower()
    assert "<html" in html and "</html>" in html
