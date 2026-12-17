# csv-column-profiler

Profile CSV columns: type guess, missing values, and numeric ranges.

## Features
- Guesses integer/float/text per column
- Counts missing values
- Reports min/max/mean for numeric columns
- No external dependencies (Python 3.9+ standard library only)

## Usage

```bash
python3 csv_column_profiler.py data.csv
python3 csv_column_profiler.py --help
```

## Tests

```bash
python3 -m unittest test_csv_column_profiler -v
```

## License

MIT
