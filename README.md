# Dotenv Example Lint

A missing key in an environment template often breaks setup for the next developer. Use this lint check before committing the **sample** configuration file. It checks assignment names, duplicates and required keys without printing the values.

```sh
python env_lint.py env.example --require PORT --require API_TOKEN
# template keys valid
```

The CLI accepts only a basename of `.env.example`, `env.example` or `.env.sample`, and rejects direct symbolic links. Use a placeholder-only template, never an actual environment file containing credentials.

Blank values, comments, whitespace around assignments and optional `export` are accepted. This validates assignment keys; it doesn't interpret multiline values, quoting or shell expansions and cannot verify that the sample's values aren't real secrets.

Return codes:

| Code | Meaning |
| --- | --- |
| 0 | No assignment issues |
| 1 | Duplicates, missing required names or malformed assignments |
| 2 | Invalid input or file error |

Python 3.10+, standard library only. `lint(lines, required=())` returns diagnostics to Python callers.

```sh
python -m unittest -v
```

MIT licensed.
