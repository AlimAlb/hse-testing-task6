# Результаты статического анализа и тестов

## Black

```text
$ black --check --diff src tests vulture_whitelist.py
All done! ✨ 🍰 ✨
18 files would be left unchanged.
```

Код возврата: 0

## Flake8

```text
$ flake8 --extend-ignore=CCR001 src
```

Код возврата: 0

## Когнитивная сложность

```text
$ flake8 --select=CCR001 --max-cognitive-complexity=7 src
```

Код возврата: 0

## Pyrefly

```text
$ pyrefly check --config pyrefly.toml
 INFO Checking project configured at `pyrefly.toml`
 INFO 0 errors
```

Код возврата: 0

## Vulture

```text
$ vulture src vulture_whitelist.py
```

Код возврата: 0

## Bandit

```text
$ bandit -r src
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.4
Run started:2026-12-14 16:07:59.843928+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 518
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 3

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):
```

Код возврата: 0

## Pytest

```text
$ python -m pytest -q
........................................................................ [ 97%]
..                                                                       [100%]
74 passed in 6.28s
```

Код возврата: 0
