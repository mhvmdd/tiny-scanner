from scanner.tokens import TokenType 
from .token_stream import TokenStream
from .ast_nodes import ProgramNode
from .parser_stmts import parse_stmt_sequence

class Parser:
    def __init__(self, tokens):
        if isinstance(tokens, TokenStream):
            self.stream = tokens

        elif tokens and isinstance(tokens[0], (tuple, list)):
            self.stream = TokenStream.from_pairs(tokens)

        else:
            self.stream = TokenStream(tokens)

    #Get token
    def current_token(self):
        return self.stream.peek()

    #Advance to the next token
    def advance(self):
         return self.stream.advance()

    #check token matches expected type
    def match(self, expected_type):
         token = self.stream.match(expected_type)
         return token is not None

    def expect(self, expected_type :TokenType):
        try:
            return self.stream.expect(expected_type)

        except ValueError as error:
            raise SyntaxError(str(error))

    def parse(self):
        statements = parse_stmt_sequence(self)

        if not self.stream.is_at_end():
            token = self.current_token()

            raise SyntaxError(
                f"Unexpected token: {token.value} "
                f"({token.type.name})"
            )

        return ProgramNode(statements = statements)
    
