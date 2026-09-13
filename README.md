# sortwords-cli

Sort words by length, then alphabetically. Stable ties, optional reverse.

```
$ printf 'Host web1\n  User deploy\n' > ssh-configs.txt
$ python -m sortwords.cli ssh-configs.txt
Host
User
web1
deploy
```

## Run it

```
git clone https://github.com/slakersfan/sortwords-cli.git
cd sortwords-cli
python -m sortwords.cli ssh-configs.txt
```

Python 3.10 or newer. No third-party packages.

## Options

| Flag | Default | Effect |
| --- | --- | --- |
| `--reverse` | off | Longest words first; reverse alphabetical inside a length |
| `--unique` | off | Drop duplicate words after sorting |
| `--min-length N` | `0` | Ignore words shorter than N |

Exit codes: `0` success, `2` unreadable input or bad flag value.

## Examples

```
$ python -m sortwords.cli ssh-configs.txt --reverse --min-length 4
HostName
deploy
web1
User
Host
```

`--unique` keeps the first occurrence in the sorted order.

## How it works

- Tokenize with `[A-Za-z0-9']+`.
- Sort key is `(len(word), word)`. Python's sort is stable, so equal keys keep input order.
- `--reverse` flips the whole key, not just the length.

## Project layout

```
sortwords/
  __init__.py
  cli.py
  core.py
tests/
  test_cli.py
  test_core.py
```

## Tests

```
python -m unittest discover -s tests -v
```

## Limitations

- ASCII token pattern; accented words split at the non-ASCII character.
- No locale-aware collation.
- Reads the whole file into memory.

## License

MIT. See LICENSE.
