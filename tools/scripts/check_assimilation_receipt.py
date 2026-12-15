"""Check a proposed assimilation receipt against independently reviewed delta IDs."""

import argparse
from collections import Counter
import json
from pathlib import Path


REQUIRED_FIELDS = ('baseline', 'change', 'owner', 'acceptance_check')


def nonempty_text(value):
    return isinstance(value, str) and bool(value.strip())


def validate(approved, receipt):
    if not isinstance(approved, list) or not all(
        nonempty_text(item) and item == item.strip() for item in approved
    ):
        raise ValueError('Approved IDs must be an array of nonblank, trimmed strings.')
    if len(set(approved)) != len(approved):
        raise ValueError('Approved IDs must be unique.')
    if not isinstance(receipt, list):
        raise ValueError('Receipt must be an array of objects.')

    errors = []
    ids = Counter()
    for index, row in enumerate(receipt, start=1):
        if not isinstance(row, dict) or not nonempty_text(row.get('id')):
            errors.append(f'Row {index} requires a nonblank id.')
            continue
        ids[row['id']] += 1
        for field in REQUIRED_FIELDS:
            if not nonempty_text(row.get(field)):
                errors.append(f'Row {index} requires {field}.')

    expected = set(approved)
    errors.extend(f'Duplicate ID: {item!r}' for item, count in ids.items() if count > 1)
    errors.extend(f'Unexpected ID: {item!r}' for item in sorted(ids.keys() - expected))
    errors.extend(f'Missing ID: {item!r}' for item in sorted(expected - ids.keys()))
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('approved_ids', type=Path)
    parser.add_argument('receipt', type=Path)
    args = parser.parse_args()
    try:
        approved = json.loads(args.approved_ids.read_bytes())
        receipt = json.loads(args.receipt.read_bytes())
        errors = validate(approved, receipt)
    except (OSError, ValueError) as error:
        parser.exit(1, f'{error}\n')
    if errors:
        parser.exit(1, '\n'.join(errors) + '\n')
    print(f'Receipt matches {len(approved)} approved mechanism IDs.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
