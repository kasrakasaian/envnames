# envnames

Compare dotenv key names without printing values. Supports simple single-line assignments and optional export prefixes. Exit code 1 indicates missing keys.

## Quick start

Use Python 3.10 or later from this directory. No dependencies are required.

```sh
python envnames.py .env.example sample.env
```

Example output

```text
Missing API_KEY
```

Run `python envnames.py --help` for options and `python -m unittest -v` for tests.

## Contributing

Include a minimal example and a regression test with fixes. Use synthetic data in issues.

Released under the MIT License.
