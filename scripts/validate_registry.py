"""Static validation for the registry repository; synthetic/public project files only."""
import json
import sys
from pathlib import Path
from jsonschema import FormatChecker\nfrom jsonschema.validators import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
errors = []

def load(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"{path.relative_to(ROOT)}: invalid JSON: {exc}")
        return None

schema_paths = sorted((ROOT / "schemas").glob("*.schema.json"))
schemas = {}
for path in schema_paths:
    doc = load(path)
    if doc is not None:
        try:
            Draft202012Validator.check_schema(doc)
            schemas[path.name] = doc
            print(f"VALID SCHEMA {path.relative_to(ROOT)}")
        except Exception as exc:
            errors.append(f"{path.relative_to(ROOT)}: invalid Draft 2020-12 schema: {exc}")

for folder in ("data", "inventory"):
    for path in sorted((ROOT / folder).rglob("*.json")):
        if load(path) is not None:
            print(f"VALID JSON {path.relative_to(ROOT)}")

manifest_path = ROOT / "inventory/manifest.json"
manifest = load(manifest_path)
if manifest:
    entries = manifest.get("files", [])
    paths = [item.get("path") for item in entries]
    if len(paths) != len(set(paths)):
        errors.append("inventory/manifest.json: duplicate paths")
    for rel in paths:
        if not rel or not (ROOT / rel).is_file():
            errors.append(f"inventory/manifest.json: missing listed file {rel!r}")
    for required in ("README.md", "INVENTORY.md", "ANOMALIES.md", "inventory/manifest.json"):
        if required not in paths:
            errors.append(f"inventory/manifest.json: required inventory path missing: {required}")

# Relationship self-links are semantically invalid even though the JSON Schema
# validates the shape of each endpoint independently.
rel_schema = schemas.get("relationship-assertion.schema.json")
if rel_schema:
    checker = Draft202012Validator(rel_schema, format_checker=FormatChecker())
    fixture = {
        "id":"11111111-1111-4111-8111-111111111111",
        "subject_id":"22222222-2222-4222-8222-222222222222",
        "predicate":"represented_as_supporting",
        "object_id":"33333333-3333-4333-8333-333333333333",
        "assertion_class":"source_claim",
        "status":"pending_review",
        "rationale":"The source represented one component as supporting another.",
        "version":1
    }
    fixture_errors = list(checker.iter_errors(fixture))
    if fixture_errors:
        errors.extend(f"relationship fixture: {e.message}" for e in fixture_errors)
    def relationship_semantically_valid(record):
        return record["subject_id"] != record["object_id"]
    if not relationship_semantically_valid(fixture):
        errors.append("relationship fixture: valid distinct endpoints rejected")
    self_link = dict(fixture, object_id=fixture["subject_id"])
    if relationship_semantically_valid(self_link):
        errors.append("relationship self-link incorrectly passed semantic validation")

if errors:
    print("\nVALIDATION ERRORS")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)
print(f"\nPASS: {len(schemas)} JSON Schemas checked; manifest paths verified.")
