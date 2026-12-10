
# TINY Language - EBNF Grammar

## 1. Program

program = stmt_sequence ;

stmt_sequence = statement, { ";", statement } ;

## 2. Statements

statement =
      if_stmt
    | repeat_stmt
    | assign_stmt
    | read_stmt
    | write_stmt ;

## 3. If Statement

if_stmt =
    "if", exp, "then",
    stmt_sequence,
    [ "else", stmt_sequence ],
    "end" ;

## 4. Repeat Statement

repeat_stmt =
    "repeat",
    stmt_sequence,
    "until",
    exp ;

## 5. Assignment Statement

assign_stmt =
    identifier,
    ":=",
    exp ;

## 6. Read and Write

read_stmt =
    "read",
    identifier ;

write_stmt =
    "write",
    exp ;

## 7. Expressions

exp =
    simple_exp,
    [ comparison_op, simple_exp ] ;

simple_exp =
    term,
    { addop, term } ;

term =
    factor,
    { mulop, factor } ;

factor =
      "(" , exp , ")"
    | number
    | identifier ;

## 8. Operators

comparison_op =
      "<"
    | "=" ;

addop =
      "+"
    | "-" ;

mulop =
      "*"
    | "/" ;

## 9. Lexical Elements

identifier = letter, { letter | digit } ;

number = digit, { digit } ;

letter = "A"…"Z" | "a"…"z" ;

digit = "0"…"9" ;
