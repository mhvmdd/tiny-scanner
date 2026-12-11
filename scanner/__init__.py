"""TINY scanner (lexical analyzer) internals.

Public API re-exported for convenient importing:

    from scanner import Scanner, InputReader, write_tokens
    from scanner.errors import check_source, fix_case
"""

from .char_classes import CharClass, State, DFA_TRANSITIONS, get_char_class
from .tokens import Token, TokenType, RESERVED_WORDS, SPECIAL_SYMBOLS
from .input_reader import InputReader
from .output_writer import write_tokens
from .scanner import Scanner
from .errors import (
    ScannerError,
    InvalidCharError,
    InvalidIdentifierError,
    UnterminatedComment,
    NestedComment,
    InvalidCharacterError,
    UnterminatedCommentError,
    skip_whitespace_and_comments,
    skip_ignored,
    skipWhitespaceAndComments,
    skip_whitespace_and_comment,
    check_source,
    scan_text,
    fix_case,
)

__all__ = [
    "CharClass",
    "State",
    "DFA_TRANSITIONS",
    "get_char_class",
    "Token",
    "TokenType",
    "RESERVED_WORDS",
    "SPECIAL_SYMBOLS",
    "InputReader",
    "write_tokens",
    "Scanner",
    "ScannerError",
    "InvalidCharError",
    "InvalidIdentifierError",
    "UnterminatedComment",
    "NestedComment",
    "InvalidCharacterError",
    "UnterminatedCommentError",
    "skip_whitespace_and_comments",
    "skip_ignored",
    "skipWhitespaceAndComments",
    "skip_whitespace_and_comment",
    "check_source",
    "scan_text",
    "fix_case",
]
