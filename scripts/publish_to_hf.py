#!/usr/bin/env python3
"""Publish the complete canonical RUPOR benchmark to Hugging Face as Parquet."""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import tempfile
from collections import Counter
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq
from huggingface_hub import CommitOperationAdd, HfApi, hf_hub_download

ROOT = Path(__file__).resolve().parents[1]
REPO = "inkoziev/RUPOR"
UPSTREAM = "https://github.com/Koziev/RUPOR"
PARQUET_PATH = "data/test-00000-of-00001.parquet"
SCHEMA = pa.schema([
    pa.field("id", pa.int64(), nullable=False),
    pa.field("corrupted_text", pa.string()),
    pa.field("fixed_text", pa.string()),
    pa.field("error_type", pa.string()),
    pa.field("domain", pa.string(), nullable=False),
])
FIELDS = set(SCHEMA.names)


def load_source():
    rows = json.loads((ROOT / "rupor.json").read_text(encoding="utf-8"))
    if not isinstance(rows, list) or not rows:
        raise ValueError("Expected a nonempty JSON array")
    counts = Counter()
    for i, row in enumerate(rows):
        if not isinstance(row, dict) or not {"id", "domain"}.issubset(row):
            raise ValueError(f"Unexpected schema in row {i}")
        if type(row["id"]) is not int or not isinstance(row["domain"], str):
            raise ValueError(f"Invalid id or domain in row {i}")
        for key in ("corrupted_text", "fixed_text", "error_type"):
            value = row.get(key)
            if value is not None and not isinstance(value, str):
                raise ValueError(f"Unexpected {key} type in row {i}: {type(value).__name__}")
        corrupted = row.get("corrupted_text") is not None
        fixed = row.get("fixed_text") is not None
        if not (corrupted or fixed):
            raise ValueError(f"Neither text field is present in row {i}")
        counts[(row["domain"], "paired" if corrupted and fixed else
                "corrupted" if corrupted else "fixed")] += 1
    # Compare against the canonical report's first domain table, not a hard-coded
    # snapshot, so future intentional dataset updates can also be published.
    expected = Counter()
    reported_total = None
    for line in (ROOT / "RUPOR.report.md").read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue
        parts = [part.strip() for part in line.strip("|").split("|")]
        if len(parts) != 5:
            continue
        domain, paired, corrupted, fixed, total = parts
        if domain == "TOTAL":
            reported_total = int(total.replace(",", ""))
            break
        if not all(v.isdigit() for v in (paired, corrupted, fixed, total)):
            continue
        for label, amount in zip(("paired", "corrupted", "fixed"),
                                 (paired, corrupted, fixed)):
            expected[(domain, label)] = int(amount)
        if int(paired) + int(corrupted) + int(fixed) != int(total):
            raise ValueError(f"Inconsistent source report for {domain}")
    if reported_total != len(rows) or counts != expected:
        raise ValueError(f"Source differs from RUPOR.report.md: {len(rows)} rows; {counts}")
    return rows, counts


def make_card(rows, counts, revision, schema):
    total = len(rows)
    domains = sorted({row["domain"] for row in rows},
                     key=lambda d: (-sum(counts[d, k] for k in ("paired", "corrupted", "fixed")), d))
    lines = []
    for domain in domains:
        p, c, f = (counts[domain, k] for k in ("paired", "corrupted", "fixed"))
        lines.append(f"| {domain} | {p:,} | {c:,} | {f:,} | {p+c+f:,} |")
    p, c, f = (sum(counts[d, k] for d in domains) for k in ("paired", "corrupted", "fixed"))
    lines.append(f"| **Total** | **{p:,}** | **{c:,}** | **{f:,}** | **{total:,}** |")
    stats = "\n".join(lines)
    extra_fields = "\n".join(
        f"| `{field.name}` | nullable {field.type} | Original optional annotation ({sum(field.name in row for row in rows):,} source records contain this field); see upstream for meaning. |"
        for field in schema if field.name not in FIELDS
    )
    return f"""---
license: mit
language:
- ru
pretty_name: RUPOR
size_categories:
- 10K<n<100K
task_categories:
- text-classification
- text2text-generation
tags:
- grammatical-error-detection
- grammatical-error-correction
- spellchecking
- poetry
- prose
- domain-shift
configs:
- config_name: default
  data_files:
  - split: test
    path: {PARQUET_PATH}
---

# RUPOR: Russian Grammatical Error Detection, Correction and Spellchecking

RUPOR is a Russian-language benchmark for detecting spelling and grammatical
anomalies and evaluating correction systems, with particular emphasis on
poetry and cross-domain evaluation. It includes human-labeled poetry and prose,
alongside other domains and anomalous texts.

- **Source repository and documentation:** [{UPSTREAM}]({UPSTREAM})
- **Original JSON:** [rupor.json]({UPSTREAM}/blob/{revision}/rupor.json)
- **Detailed dataset statistics:** [RUPOR.report.md]({UPSTREAM}/blob/{revision}/RUPOR.report.md)
- **Paper:** [Detecting Spelling and Grammatical Anomalies in Russian Poetry Texts](https://arxiv.org/abs/2505.04507)
- **Source revision:** `{revision}`

## Dataset composition

The complete source dataset contains **{total:,} records**, stored on the Hub
as a self-contained Parquet file. The source report designates these records
as the test split; no additional training or validation splits are introduced.

| Domain | Corrupted + fixed | Corrupted only | Fixed only | Total |
| --- | ---: | ---: | ---: | ---: |
{stats}

## Fields

| Field | Type | Description |
| --- | --- | --- |
| `id` | integer | Original record identifier. |
| `corrupted_text` | nullable string | Text containing linguistic anomalies; null for records containing only correct text. |
| `fixed_text` | nullable string | Reference correction or a correct text; null when a correction is unavailable or not feasible. |
| `error_type` | nullable string | Optional original error-type annotation. |
| `domain` | string | Original text domain. |
{extra_fields}

The Parquet representation preserves the source values, nulls, record order,
Russian characters and line breaks. Optional columns absent from a JSON record
are represented as null in Parquet. The byte-identical [original JSON](source/rupor.json)
is also archived on the Hub to preserve exact field presence and formatting.
A missing correction is not a clean
negative example or a correction target.

## Usage

```python
from datasets import load_dataset

ds = load_dataset("inkoziev/RUPOR", split="test")
print(len(ds))

# Examples with a supplied reference correction:
paired = ds.filter(
    lambda row: row["corrupted_text"] is not None
    and row["fixed_text"] is not None
)
```

No custom loading script, remote code execution, or GitHub download is needed
to load this dataset.

## Intended use and limitations

Use RUPOR for Russian grammatical anomaly detection, grammatical error correction,
spellchecking, and domain-shift evaluation. Report scores by domain where useful:
the domains have different sizes and different amounts of correction supervision.
For correction evaluation, use records with an available input and reference.
For detection, follow the source annotation and evaluation methodology rather
than treating absent reference corrections as clean examples. This release
contains the source test split, not a separately prepared training partition.

## License and attribution

This release carries the MIT license declared by the upstream repository.
Consult the source repository and paper for provenance and methodology, and
consider rights or restrictions that may apply to underlying third-party texts.

## Citation

```bibtex
@misc{{koziev2025detectingspellinggrammaticalanomalies,
  title={{Detecting Spelling and Grammatical Anomalies in Russian Poetry Texts}},
  author={{Ilya Koziev}},
  year={{2025}},
  eprint={{2505.04507}},
  archivePrefix={{arXiv}},
  primaryClass={{cs.CL}},
  url={{https://arxiv.org/abs/2505.04507}}
}}
```
"""


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    rows, counts = load_source()
    extra_names = sorted(set().union(*(row.keys() for row in rows)) - FIELDS)
    extra_fields = []
    for name in extra_names:
        values = [row.get(name) for row in rows]
        kind = pa.array(values).type
        extra_fields.append(pa.field(name, pa.string() if pa.types.is_null(kind) else kind))
    schema = pa.schema(list(SCHEMA) + extra_fields)
    normalized = [{name: row.get(name) for name in schema.names} for row in rows]
    print(f"Source columns: {schema.names}")
    print(f"Optional field counts: {dict((name, sum(name in row for row in rows)) for name in extra_names)}")
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    print(f"Validated {len(rows):,} source records against source report.")
    print(f"Distinct IDs: {len({row['id'] for row in rows}):,}")
    with tempfile.TemporaryDirectory() as work:
        work = Path(work)
        parquet = work / "test.parquet"
        card = work / "README.md"
        table = pa.Table.from_pylist(normalized, schema=schema)
        pq.write_table(table, parquet, compression="zstd")
        if pq.read_table(parquet).to_pylist() != normalized:
            raise ValueError("Parquet round-trip failed: data differs from source")
        card.write_text(make_card(rows, counts, revision, schema), encoding="utf-8")
        print(f"Lossless Parquet round-trip: {parquet.stat().st_size:,} bytes")
        token = os.environ.get("HF_TOKEN")
        if not token:
            raise RuntimeError("Configure HF_TOKEN as a GitHub Actions secret")
        api = HfApi(token=token)
        info = api.repo_info(REPO, repo_type="dataset")
        if info.private:
            raise RuntimeError("The target dataset is private; set its visibility to public before publishing")
        commit = api.create_commit(
            repo_id=REPO, repo_type="dataset", parent_commit=info.sha,
            operations=[
                CommitOperationAdd(path_in_repo="README.md", path_or_fileobj=str(card)),
                CommitOperationAdd(path_in_repo="LICENSE", path_or_fileobj=str(ROOT / "LICENSE")),
                CommitOperationAdd(path_in_repo=PARQUET_PATH, path_or_fileobj=str(parquet)),
                CommitOperationAdd(path_in_repo="source/rupor.json", path_or_fileobj=str(ROOT / "rupor.json")),
            ],
            commit_message=f"Publish complete RUPOR test split from {revision[:12]}",
        )
        print(f"Hub commit: {commit.oid}")
        # Verify the exact remote file without using the publishing credential.
        remote = hf_hub_download(REPO, PARQUET_PATH, repo_type="dataset",
                                 revision=commit.oid, token=False)
        if sha256(remote) != sha256(parquet):
            raise ValueError("Remote Parquet checksum mismatch")
        if pq.read_table(remote).to_pylist() != normalized:
            raise ValueError("Remote data does not equal source")
        original_remote = hf_hub_download(REPO, "source/rupor.json", repo_type="dataset",
                                          revision=commit.oid, token=False)
        if sha256(original_remote) != sha256(ROOT / "rupor.json"):
            raise ValueError("Remote archived JSON checksum mismatch")
        print(f"Public remote original JSON verified: SHA256 {sha256(original_remote)}")
        print(f"Public remote Parquet verified: {len(rows):,} records, SHA256 {sha256(parquet)}")
        print(f"Published: https://huggingface.co/datasets/{REPO}")
        summary = os.environ.get("GITHUB_STEP_SUMMARY")
        if summary:
            with open(summary, "a", encoding="utf-8") as f:
                f.write(f"## RUPOR publication\n\n"
                        f"- Dataset: https://huggingface.co/datasets/{REPO}\n"
                        f"- Hub commit: `{commit.oid}`\n"
                        f"- Verified records: {len(rows):,}\n"
                        f"- Parquet SHA256: `{sha256(parquet)}`\n")


if __name__ == "__main__":
    main()
