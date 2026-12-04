#!/usr/bin/env python3
"""Convert the Overpass JSON extract to OSM XML (.osm) for archival.

The data is unchanged, only the container format: nodes, ways, relations and
their tags are copied one to one. Data (c) OpenStreetMap contributors, ODbL.

Usage: python json_to_osm.py source/map.json source/map.osm
"""
import json
import sys
import xml.etree.ElementTree as ET


def main():
    src, dst = sys.argv[1], sys.argv[2]
    data = json.load(open(src, encoding="utf-8"))
    root = ET.Element("osm", version="0.6", generator="city3d-skill json_to_osm")
    for el in data.get("elements", []):
        if el["type"] == "node":
            n = ET.SubElement(root, "node", id=str(el["id"]),
                              lat=str(el["lat"]), lon=str(el["lon"]),
                              version="1")
            for k, v in (el.get("tags") or {}).items():
                ET.SubElement(n, "tag", k=k, v=v)
        elif el["type"] == "way":
            w = ET.SubElement(root, "way", id=str(el["id"]), version="1")
            for ref in el.get("nodes", []):
                ET.SubElement(w, "nd", ref=str(ref))
            for k, v in (el.get("tags") or {}).items():
                ET.SubElement(w, "tag", k=k, v=v)
        elif el["type"] == "relation":
            r = ET.SubElement(root, "relation", id=str(el["id"]), version="1")
            for m in el.get("members", []):
                ET.SubElement(r, "member", type=m["type"], ref=str(m["ref"]),
                              role=m.get("role", ""))
            for k, v in (el.get("tags") or {}).items():
                ET.SubElement(r, "tag", k=k, v=v)
    ET.ElementTree(root).write(dst, encoding="utf-8", xml_declaration=True)
    print(f"wrote {dst}: {len(data.get('elements', []))} elements")


if __name__ == "__main__":
    main()
