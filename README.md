# Dotenv Example Lint

Check configuration template key names before sharing a sample environment file. It reports duplicate and missing keys, and malformed assignments, without printing values. No dependencies.

    python env_lint.py env.example --require PORT --require API_TOKEN
    python -m unittest -v

Input must be named .env.example, env.example, or .env.sample; symbolic links are rejected. Use only **placeholder templates**, never actual secret files. Empty values, comment lines, optional export prefixes and whitespace around the equals sign are supported. Multiline assignments and shell expansion are not evaluated.

Exit codes: 0 valid, 1 lint issues, 2 input error. This checker validates assignment names; it cannot detect whether a template contains real secrets or whether values are safe.

Python 3.10+. MIT licensed.
