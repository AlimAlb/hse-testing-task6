#!/usr/bin/env bash
set -euo pipefail

report=${1:-reports/static-analysis.md}
mkdir -p "$(dirname "$report")"
printf '# Результаты статического анализа и тестов\n\n' > "$report"

run_check() {
    local title=$1
    shift
    local status

    {
        printf '## %s\n\n```text\n$' "$title"
        printf ' %q' "$@"
        printf '\n'
    } >> "$report"

    if "$@" 2>&1 | tee -a "$report"; then
        status=0
    else
        status=$?
    fi

    printf '```\n\nКод возврата: %s\n\n' "$status" >> "$report"
    return "$status"
}

run_check Black black --check --diff src tests vulture_whitelist.py
run_check Flake8 flake8 --extend-ignore=CCR001 src
run_check 'Когнитивная сложность' flake8 --select=CCR001 --max-cognitive-complexity=7 src
run_check Pyrefly pyrefly check --config pyrefly.toml
run_check Vulture vulture src vulture_whitelist.py
run_check Bandit bandit -r src
run_check Pytest python -m pytest -q
