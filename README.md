# Bookbot

Bookbot is a small, dependency-free CLI application that analyzes plain-text book files and reports:

- total word count
- frequency of alphabetic characters (case-insensitive)

This project was created as coursework for [Boot.dev](https://www.boot.dev).

## Features

- Count words using `stats.word_count`.
- Count characters (letters only) using `stats.char_count`.
- Sort and display the most frequent characters using `stats.sort_dict`.
- Simple CLI entrypoint in `main.py` with an option to show the top N characters.

## Requirements

- Python 3.6+

## Usage

Run the CLI against any plain-text file:

```bash
python3 main.py path/to/book.txt            # show top 20 characters (default)
python3 main.py path/to/book.txt --top 10   # show top 10 characters
```

Example files are included in the `books/` directory:

- `books/frankenstein.txt`
- `books/mobydick.txt`
- `books/prideandprejudice.txt`

## Development

No extra dependencies are required. To run the analyzer locally:

```bash
python3 main.py books/frankenstein.txt
```

## Implementation notes

- `stats.word_count(text)` — returns an integer word count using `str.split()`.
- `stats.char_count(text)` — returns a dict mapping lowercase alphabetic characters to counts.
- `stats.sort_dict(table)` — returns a list of {"char": <char>, "num": <count>} sorted descending by count.
- `main.py` — CLI using `argparse`, reads files with UTF-8 encoding and prints results.

## License

This project is licensed under the MIT License — see the `LICENSE` file for details.
