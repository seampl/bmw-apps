import argparse
import json
import tarfile
import tempfile
from pathlib import Path
from urllib.parse import quote

from build import download, filename, read, sha

ROOT = Path(__file__).resolve().parent


def candidate():
    pins = read(ROOT / "pins.json")
    return next(p["upstream"] for p in pins["optional_catalogs"] if p["id"] == "jap_ridetube")


def verify_files(spec, folder):
    assets = {x["name"]: x for x in spec["assets"]}
    origin = f'https://github.com/{spec["repo"]}/releases/download/{spec["asset_release"]}'
    for name, a in assets.items():
        p = folder / filename(name)
        if p.stat().st_size != a["size"] or sha(p) != a["sha256"]:
            raise ValueError(f"Hash or size mismatch: {name}")
    catalog = read(folder / "catalog.json")
    if catalog.get("schema") != 2:
        raise ValueError("Unexpected catalog schema")
    entries = catalog["components"]
    components = {e["id"]: e for e in entries}
    if len(components) != len(entries):
        raise ValueError("Duplicate component IDs")
    for id_, version in spec["required_components"].items():
        e = components[id_]
        if e["version"] != version:
            raise ValueError(f"Unexpected version: {id_}")
        a = e["artifact"]
        name = filename(a["name"])
        pinned = assets[name]
        if a["size"] != pinned["size"] or a["sha256"] != pinned["sha256"]:
            raise ValueError(f"Catalog metadata mismatch: {name}")
        if a["url"] not in (origin + "/" + name, origin + "/" + quote(name, safe="")):
            raise ValueError(f"Unexpected asset origin: {name}")
        with tarfile.open(folder / name, "r:gz") as t:
            members = t.getnames()
            if not members or any("oap-sdk" in n.split("/") for n in members):
                raise ValueError(f"Empty archive or donor SDK found: {name}")
    app = components["jap_ridetube"]
    if app.get("icon") not in assets or app.get("iconSha256") != assets[app["icon"]]["sha256"]:
        raise ValueError("RideTube icon metadata mismatch")
    return {i: components[i]["version"] for i in spec["required_components"]}


def main():
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--download", action="store_true")
    group.add_argument("--input", type=Path)
    args = parser.parse_args()
    spec = candidate()
    if args.input:
        result = verify_files(spec, args.input)
    else:
        with tempfile.TemporaryDirectory() as t:
            folder = Path(t)
            origin = f'https://github.com/{spec["repo"]}/releases/download/{spec["asset_release"]}'
            for a in spec["assets"]:
                name = filename(a["name"])
                download(origin + "/" + quote(name, safe=""), folder / name, a["sha256"], a["size"])
            result = verify_files(spec, folder)
    print(json.dumps({"verified_archive_inventory": result, "publish_ready": False}, indent=2))


if __name__ == "__main__":
    main()
