
from typing import List, Optional

from scanner.tokens import Token, TokenType


# =================================
# Token Type Mapping
# =================================

TOKEN_TYPE_MAP = {
    "SEMICOLON": TokenType.SEMICOLON,
    "IF": TokenType.IF,
    "THEN": TokenType.THEN,
    "ELSE": TokenType.ELSE,
    "END": TokenType.END,
    "REPEAT": TokenType.REPEAT,
    "UNTIL": TokenType.UNTIL,
    "IDENTIFIER": TokenType.IDENTIFIER,
    "ASSIGN": TokenType.ASSIGN,
    "READ": TokenType.READ,
    "WRITE": TokenType.WRITE,
    "LESSTHAN": TokenType.LESSTHAN,
    "EQUAL": TokenType.EQUAL,
    "PLUS": TokenType.PLUS,
    "MINUS": TokenType.MINUS,
    "MULT": TokenType.MULT,
    "DIV": TokenType.DIV,
    "OPENBRACKET": TokenType.OPENBRACKET,
    "CLOSEDBRACKET": TokenType.CLOSEDBRACKET,
    "NUMBER": TokenType.NUMBER,
}


# =================================
# Token Stream
# =================================

class TokenStream:

    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.position = 0


    @classmethod
    def from_text(cls, text: str):

        tokens = []

        for line_number, line in enumerate(
            text.splitlines(), start=1
        ):

            line = line.strip()

            if not line:
                continue

            if "," not in line:
                raise ValueError(
                    f"Line {line_number}: "
                    "Expected tokenvalue,tokentype"
                )

            value, token_type_name = line.split(",", 1)

            value = value.strip()
            token_type_name = token_type_name.strip()

            if token_type_name not in TOKEN_TYPE_MAP:
                raise ValueError(
                    f"Line {line_number}: Unknown token type "
                    f"'{token_type_name}'"
                )

            tokens.append(
                Token(
                    type=TOKEN_TYPE_MAP[token_type_name],
                    value=value
                )
            )

        return cls(tokens)

    # ---------------------------------
    # Create from list of pairs
    # ---------------------------------

    @classmethod
    def from_pairs(cls, pairs):

        tokens = []

        for value, token_type_name in pairs:

            if isinstance(token_type_name, TokenType):
                token_type = token_type_name
            else:
                token_type = TOKEN_TYPE_MAP[token_type_name]

            tokens.append(
                Token(
                    type=token_type,
                    value=str(value).strip()
                )
            )

        return cls(tokens)

    # ---------------------------------
    # Return current token
    # ---------------------------------

    def peek(self, offset=0) -> Optional[Token]:

        index = self.position + offset

        if index < 0 or index >= len(self.tokens):
            return None

        return self.tokens[index]

    # ---------------------------------
    # Consume current token
    # ---------------------------------

    def advance(self) -> Optional[Token]:

        token = self.peek()

        if token is not None:
            self.position += 1

        return token

    # ---------------------------------
    # Match expected token types
    # ---------------------------------

    def match(self, *expected_types):

        token = self.peek()

        if token and token.type in expected_types:
            return self.advance()

        return None

    # ---------------------------------
    # Expect a specific token
    # ---------------------------------

    def expect(self, expected_type):

        token = self.peek()

        if token is None:
            raise ValueError(
                f"Expected {expected_type}, "
                "but reached end of input"
            )

        if token.type != expected_type:
            raise ValueError(
                f"Expected {expected_type}, "
                f"but got {token.type} "
                f"('{token.value}')"
            )

        return self.advance()

    # ---------------------------------
    # Check end of input
    # ---------------------------------

    def is_at_end(self):
        return self.position >= len(self.tokens)

    # ---------------------------------
    # Reset stream
    # ---------------------------------

    def reset(self):
        self.position = 0

    # ---------------------------------
    # Remaining tokens
    # ---------------------------------

    def remaining(self):
        return self.tokens[self.position:]

    # ---------------------------------
    # Current position
    # ---------------------------------

    def current_position(self):
        return self.position
