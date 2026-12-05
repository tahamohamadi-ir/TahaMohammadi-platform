"""Validate this draft package and exercise the existing importer in memory only.

Run from Back-End: uv run --with jsonschema python ../Docs/01-product/
portfolio-refresh-2026-10-23/verify-package.py
"""

import hashlib
import json
import os
import sys
from datetime import UTC, datetime
from io import StringIO
from pathlib import Path

import jsonschema

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PACKAGE = HERE / "content-records.json"
payload = json.loads(PACKAGE.read_text(encoding="utf-8"))
schema = json.loads(
    (ROOT / "Docs/01-product/owner-content-seed-v1/cms-package/content-model.schema.json")
    .read_text(encoding="utf-8")
)
records = payload["records"]
assert len(records) == 6
assert len({r["content_id"] for r in records}) == 6
for record in records:
    jsonschema.Draft202012Validator(schema).validate(record)
    assert record["status"]["approval_state"] == "needs-owner-input"
    assert record["status"]["publication_state"] == "draft"
    assert record["seo"]["index"] is False
    assert len(record["data"]["sections"]) == 8
    assert len(record["evidence"]) >= 2
for slug in {r["slug"] for r in records}:
    assert {r["locale"] for r in records if r["slug"] == slug} == {"fa", "en"}

# Configure before django.setup so neither local nor production DB settings load.
os.environ["DJANGO_SETTINGS_MODULE"] = "config.settings.test"
sys.path.insert(0, str(ROOT / "Back-End"))
import django  # noqa: E402
from django.conf import settings  # noqa: E402

assert settings.DATABASES["default"]["ENGINE"] == "django.db.backends.sqlite3"
assert settings.DATABASES["default"]["NAME"] == ":memory:"
django.setup()

from django.core.management import call_command  # noqa: E402
from django.test import Client  # noqa: E402

from apps.content.models import (  # noqa: E402
    ContentSeedRecord,
    LifecycleStatus,
    Project,
)
from apps.siteconfig.models import SiteSettings  # noqa: E402

call_command("migrate", verbosity=0, stdout=StringIO())
# An explicit existing singleton prevents importing historical seed settings.
settings_row, _ = SiteSettings.objects.get_or_create(site_key="default")
settings_before = SiteSettings.objects.values().get(pk=settings_row.pk)
args = {"seed_file": str(PACKAGE), "stdout": StringIO()}
call_command("import_content_seed", dry_run=True, **args)
assert ContentSeedRecord.objects.count() == 0
assert Project.objects.count() == 0
call_command("import_content_seed", **args)
assert ContentSeedRecord.objects.count() == 6
assert Project.objects.count() == 6
assert set(Project.objects.values_list("status", flat=True)) == {LifecycleStatus.DRAFT}
assert not Project.objects.exclude(published_at=None).exists()
for record in records:
    row = Project.objects.get(locale=record["locale"], slug=record["slug"])
    assert row.methods_summary == record["body_markdown"]
    assert row.code_url == record["links"][0]["url"]
    assert row.title == record["title"]
client = Client()
for locale in ("en", "fa"):
    response = client.get(f"/api/projects/{locale}")
    assert response.status_code == 200
    assert response.json()["count"] == 0
    for record in (r for r in records if r["locale"] == locale):
        assert client.get(f"/api/projects/{locale}/{record['slug']}").status_code == 404

owner_row = Project.objects.get(locale="en", slug="wearlab-watch8")
owner_row.title = "Owner-edited draft fixture"
owner_row.methods_summary = "Owner-edited methods fixture"
owner_row.save()
before = list(Project.objects.order_by("pk").values())
call_command("import_content_seed", **args)
assert list(Project.objects.order_by("pk").values()) == before
assert SiteSettings.objects.values().get(pk=settings_row.pk) == settings_before
assert ContentSeedRecord.objects.count() == 6

result = {
    "checked_at": datetime.now(UTC).isoformat(),
    "package_sha256": hashlib.sha256(PACKAGE.read_bytes()).hexdigest(),
    "verifier_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "database": "sqlite :memory: only; discarded at process exit",
    "records": 6,
    "schema": "PASS: JSON Schema 2020-12",
    "bilingual_pairs": "PASS: 3 exact-locale pairs, 8 sections each",
    "dry_run": "PASS: rollback leaves zero imported records",
    "cms_draft_import": "PASS: 6 Projects and 6 ContentSeedRecords",
    "public_draft_exclusion": "PASS: both lists empty, all 6 details return 404",
    "owner_edit_preservation": "PASS: rerun preserved every project field",
    "site_settings_preservation": "PASS: existing settings unchanged",
    "production": "NOT_RUN: no production database or publication mutation",
    "mapping_limit": (
        "Existing importer maps body to methods_summary; structured data.sections remain "
        "in seed payload, not StoryDocument or typed case-study relations."
    ),
}
(HERE / "VALIDATION.json").write_text(
    json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
print(json.dumps(result, ensure_ascii=False, indent=2))
