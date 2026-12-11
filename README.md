# tiny-scanner-&-parser

A **scanner (lexical analyzer)** and **parser foundation** for the TINY language,
written in Python. The scanner reads TINY source code and produces
`(tokenvalue, tokentype)` pairs; the parser layer provides the AST node classes,
a token stream, and a Parser tab in the GUI.

<!-- > **Parser status:** the scanner and the Scanner tab are complete. The parser
> building blocks (`parser/ast_nodes.py`, `parser/token_stream.py`) and the
> Parser tab (`parser/parser_ui.py`) are in place, but the actual `Parser` and
> the syntax-tree visualizer are still a work in progress (see the TODOs in
> `parser/parser_ui.py`). -->

## Features

- Scans TINY code using a DFA (`scanner/char_classes.py`)
- Skips whitespace and `{ ... }` comments
- Reports invalid characters, capitalised reserved words and unterminated
  comments with line numbers (`scanner/errors.py`)
- CLI (`main.py`) and Tkinter GUI (`ui.py`) with **Scanner** and **Parser** tabs
- Parser building blocks: AST nodes (`parser/ast_nodes.py`) and a
  `TokenStream` (`parser/token_stream.py`)
- Test suite driven by sample `.tiny` programs
- Can be packaged as a standalone Windows `.exe`

## Requirements

- Python 3.10+ (uses `str | int` type hints and dataclasses)
- Tkinter (bundled with most Python installations)

## Example

Input:

```
read x;
if x < 10 then
  x := x + 4
end
```

Output (`tokens_output.txt`):

```
read, READ
x, IDENTIFIER
;, SEMICOLON
if, IF
x, IDENTIFIER
<, LESSTHAN
10, NUMBER
then, THEN
x, IDENTIFIER
:=, ASSIGN
x, IDENTIFIER
+, PLUS
4, NUMBER
end, END
```

## Supported Tokens

| Token | Example |
|---|---|
| SEMICOLON | `;` |
| IF | `if` |
| THEN | `then` |
| ELSE | `else` |
| END | `end` |
| REPEAT | `repeat` |
| UNTIL | `until` |
| READ | `read` |
| WRITE | `write` |
| ASSIGN | `:=` |
| LESSTHAN | `<` |
| EQUAL | `=` |
| PLUS | `+` |
| MINUS | `-` |
| MULT | `*` |
| DIV | `/` |
| OPENBRACKET | `(` |
| CLOSEDBRACKET | `)` |
| IDENTIFIER | `x`, `abc` |
| NUMBER | `0`, `123` |

Token files use one `value, TYPE` pair per line. Blank lines and lines starting
with `#` are ignored by the test runner.

## How to Run

### GUI

Run from the repository root:

```bash
python ui.py
```

The window has two tabs:

- **Scanner** — open or write TINY code, scan it, and save the tokens.
- **Parser** — load a token list, or load a `.tiny` file and scan it before
  parsing (parsing integration is pending; see the parser status note above).

### CLI

```bash
python main.py sample.tiny
```

Tokens are written to `tokens_output.txt` in the current directory.

## Testing

```bash
python scanner/run_tests.py
```

Sample programs and their expected output live in `scanner/test_samples/`.

## Build EXE

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name TinyScanner ui.py
```

The executable is placed in `dist/`.

## Project Files

```text
tiny-scanner/
├── main.py                 # CLI
├── ui.py                   # GUI (Scanner + Parser tabs)
├── README.md
├── scanner/                # Scanner internals + tests
│   ├── __init__.py         # Public API
│   ├── scanner.py          # Scanner
│   ├── input_reader.py     # Input reader
│   ├── output_writer.py    # Token output writer
│   ├── tokens.py           # Token types and reserved words
│   ├── char_classes.py     # Character classes and DFA transitions
│   ├── errors.py           # Scanner errors and helpers
│   ├── run_tests.py        # Test runner
│   ├── test_samples/       # Sample programs + expected results
│   └── snapshots/          # GUI screenshots
└── parser/                 # Parser internals + parser tab
    ├── __init__.py         # Public API
    ├── ast_nodes.py        # AST node classes
    ├── token_stream.py     # TokenStream helper
    ├── parser_ui.py        # Parser tab
    └── EBNF.md             # TINY grammar
```

## Team

| Member | Task |
|---|---|
| Member 1 | Scanner core (`scanner/scanner.py`) |
| Member 2 | Tokens & DFA (`scanner/tokens.py`, `scanner/char_classes.py`) |
| Member 3 | UI & EXE (`ui.py`, `main.py`) |
| Member 4 | Error handling (`scanner/errors.py`) |
| Member 5 | Input & Output (`scanner/input_reader.py`, `scanner/output_writer.py`) |
| Member 6 | Testing (`scanner/run_tests.py`, `scanner/test_samples/`) |
