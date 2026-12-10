
from dataclasses import dataclass, field
from typing import List


# =================================
# Base Node
# =================================

@dataclass
class ASTNode:
    pass


# =================================
# Expression Nodes
# =================================

@dataclass
class NumberNode(ASTNode):
    value: str


@dataclass
class IdentifierNode(ASTNode):
    name: str


@dataclass
class BinaryOpNode(ASTNode):
    operator: str
    left: ASTNode
    right: ASTNode


# =================================
# Statement Nodes
# =================================

@dataclass
class AssignNode(ASTNode):
    identifier: str
    expression: ASTNode


@dataclass
class ReadNode(ASTNode):
    identifier: str


@dataclass
class WriteNode(ASTNode):
    expression: ASTNode


@dataclass
class IfNode(ASTNode):
    condition: ASTNode
    then_body: List[ASTNode] = field(default_factory=list)
    else_body: List[ASTNode] = field(default_factory=list)


@dataclass
class RepeatNode(ASTNode):
    body: List[ASTNode]
    condition: ASTNode


# =================================
# Program Node
# =================================

@dataclass
class ProgramNode(ASTNode):
    statements: List[ASTNode] = field(default_factory=list)
