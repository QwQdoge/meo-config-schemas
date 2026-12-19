#!/usr/bin/env python3
"""Validate all meo-config/v1 schema JSON files."""
import json
import sys
from pathlib import Path

SUPPORTED_FORMATS = {"ini", "json", "env", "modprobe"}
SUPPORTED_TYPES = {"toggle", "slider", "choice", "text"}
ALLOWED_HOOKS = {"", "grub-mkconfig"}

root = Path(__file__).resolve().parents[1] / "schemas"
errors = []
seen_ids = set()

for path in sorted(root.glob("*.json")):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"{path.name}: invalid JSON ({exc})")
        continue
    if data.get("schema") != "meo-config/v1":
        errors.append(f"{path.name}: schema must be 'meo-config/v1'")
    cid = data.get("id", "")
    if not cid or cid in seen_ids:
        errors.append(f"{path.name}: missing or duplicate id '{cid}'")
    seen_ids.add(cid)
    if data.get("format") not in SUPPORTED_FORMATS:
        errors.append(f"{path.name}: unsupported format '{data.get('format')}'")
    if data.get("scope") not in {"user", "system"}:
        errors.append(f"{path.name}: scope must be 'user' or 'system'")
    if data.get("postApplyHook", "") not in ALLOWED_HOOKS:
        errors.append(f"{path.name}: disallowed postApplyHook '{data.get('postApplyHook')}'")
    for sec in data.get("sections", []):
        for field in sec.get("fields", []):
            if field.get("type") not in SUPPORTED_TYPES:
                errors.append(f"{path.name}: unsupported field type '{field.get('type')}'")
            if not field.get("key") or not field.get("label"):
                errors.append(f"{path.name}: field missing key or label")

if errors:
    for e in errors:
        print("ERROR:", e, file=sys.stderr)
    sys.exit(1)

print(f"OK: validated {len(seen_ids)} meo-config/v1 schema(s).")
