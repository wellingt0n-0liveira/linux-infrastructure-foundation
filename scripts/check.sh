#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.."

require_shellcheck=0
require_markdownlint=0
for arg in "$@"; do
    case "$arg" in
        --require-shellcheck) require_shellcheck=1 ;;
        --require-markdownlint) require_markdownlint=1 ;;
        *) printf 'Unknown argument: %s\n' "$arg" >&2; exit 2 ;;
    esac
done

bash -n scripts/check.sh
printf '[PASS] Bash syntax\n'
python3 -B -m unittest discover -s tests/unit -v
python3 -B scripts/inventory_contract.py evidence/examples/inventory-v1.json

if command -v shellcheck >/dev/null; then
    shellcheck scripts/check.sh
    printf '[PASS] ShellCheck\n'
elif (( require_shellcheck )); then
    printf '[FAIL] ShellCheck required\n' >&2
    exit 1
else
    printf '[PENDING] ShellCheck not available\n'
fi

if command -v markdownlint-cli2 >/dev/null; then
    markdownlint-cli2 'README*.md' 'AGENTS.md' 'CHANGELOG.md' 'docs/**/*.md' \
        'ansible/**/*.md' 'provisioning/**/*.md' 'evidence/**/*.md' 'tests/**/*.md'
    printf '[PASS] Markdownlint\n'
elif (( require_markdownlint )); then
    printf '[FAIL] Markdownlint CLI2 required\n' >&2
    exit 1
else
    printf '[PENDING] Markdownlint CLI2 not available\n'
fi

printf '[PASS] Available offline scaffold checks completed\n'
