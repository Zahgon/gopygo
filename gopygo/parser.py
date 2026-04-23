#!/usr/bin/python3
# -*- coding: utf-8 -*-

"""
.. module:: __init__
    :synopsis: Go parser module.
"""

import os

from sly import Lexer, Parser
from sly.yacc import SlyLogger

from gopygo.ast import (
    Ident,
    BasicLit,
    CompositeLit,
    GenDecl,
    DeclStmt,
    Package,
    File,
    ImportSpec,
    FuncDecl,
    FuncType,
    FieldList,
    Field,
    BlockStmt,
    SelectorExpr,
    CallExpr,
    ValueSpec,
    Comment,
    ExprStmt,
    AssignStmt,
    ReturnStmt,
    BinaryExpr,
    UnaryExpr,
    ParenExpr,
    ForStmt,
    BranchStmt,
    LabeledStmt,
    IfStmt,
    SwitchStmt,
    CaseClause,
    ArrayType,
    IndexExpr,
    TypeAssertExpr,
    SliceExpr,
    MapType,
    KeyValueExpr,
    RangeStmt,
    Ellipsis,
    FuncLit,
    StarExpr,
    StructType,
    TypeSpec,
    InterfaceType
)
from gopygo.exceptions import (
    LexerError
)
from gopygo.enums import Token


def flatten(p):
    pass


class GoLexer(Lexer):
    tokens = {
        # Keywords
        PACKAGE, FUNC, RETURN,
        IMPORT, VAR, CONST, TYPE,
        FOR, RANGE, BREAK, CONTINUE, GOTO, FALLTHROUGH,
        IF, ELSE,
        SWITCH, CASE, DEFAULT,
        MAP,
        STRUCT, INTERFACE,

        # Data types
        BOOL,
        INT8, INT16, INT32, INT64,
        UINT8, UINT16, UINT32, UINT64,
        INT, UINT, RUNE, BYTE, UINTPTR,
        FLOAT32, FLOAT64,
        COMPLEX64, COMPLEX128,
        STRING,

        # Identifiers and basic type literals
        IDENT, IMAG_LITERAL, FLOAT_LITERAL, INT_LITERAL, CHAR_LITERAL, STRING_LITERAL, TRUE, FALSE,

        # Comment
        COMMENT,

        # Operators
        ADD_ASSIGN, SUB_ASSIGN, MUL_ASSIGN, QUO_ASSIGN, REM_ASSIGN,
        AND_ASSIGN, OR_ASSIGN, XOR_ASSIGN, AND_NOT_ASSIGN, SHL_ASSIGN, SHR_ASSIGN,
        LAND, LOR, ARROW, INC, DEC, EQL, SHL, SHR, AND_NOT,
        NEQ, LEQ, GEQ, DEFINE, ELLIPSIS,
        ADD, SUB, MUL, QUO, REM, AND, OR, XOR, LSS, GTR, ASSIGN, NOT,

        # Delimiters
        LPAREN, LBRACK, LBRACE, COMMA, PERIOD,
        RPAREN, RBRACK, RBRACE, SEMICOLON, COLON,
        NEWLINE,
    }

    ignore = ' \t'

    # Keywords
    PACKAGE = 'package'
    FUNC = 'func'
    RETURN = 'return'
    IMPORT = 'import'
    VAR = 'var'
    CONST = 'const'
    TYPE = 'type'
    FOR = 'for'
    RANGE = 'range'
    BREAK = 'break'
    CONTINUE = 'continue'
    GOTO = 'goto'
    FALLTHROUGH = 'fallthrough'
    IF = 'if'
    ELSE = 'else'
    SWITCH = 'switch'
    CASE = 'case'
    DEFAULT = 'DEFAULT'
    MAP = 'map'
    STRUCT = 'struct'
    INTERFACE = 'interface'

    # Data types
    BOOL = 'bool'
    INT8 = 'int8'
    INT16 = 'int16'
    INT32 = 'int32'
    INT64 = 'int64'
    UINT8 = 'uint8'
    UINT16 = 'uint16'
    UINT32 = 'uint32'
    UINT64 = 'uint64'
    INT = 'int'
    UINT = 'uint'
    RUNE = 'rune'
    BYTE = 'byte'
    UINTPTR = 'uintptr'
    FLOAT32 = 'float32'
    FLOAT64 = 'float64'
    COMPLEX64 = 'complex64'
    COMPLEX128 = 'complex128'
    STRING = 'string'

    # Identifiers and basic type literals
    IMAG_LITERAL = r'[0-9]+\.[0-9]+i|[0-9]+i'
    FLOAT_LITERAL = r'[0-9]+\.[0-9]+'
    INT_LITERAL = r'[0-9]+e[0-9]+|[0-9]+'
    CHAR_LITERAL = r'\'(\$\{.*\}|\\.|[^\'\\])*\''
    STRING_LITERAL = r'\"(\$\{.*\}|\\.|[^\"\\])*\"'
    TRUE = r'true'
    FALSE = r'false'
    IDENT = r'[a-zA-Z_][a-zA-Z0-9_]*'

    # Comment
    COMMENT = r'//.*\n'

    # Operators
    ADD_ASSIGN = r'\+='
    SUB_ASSIGN = r'-='
    MUL_ASSIGN = r'\*='
    QUO_ASSIGN = r'/='
    REM_ASSIGN = r'%='
    AND_ASSIGN = r'&='
    OR_ASSIGN = r'\|='
    XOR_ASSIGN = r'\^='
    AND_NOT_ASSIGN = r'&\^='
    SHL_ASSIGN = r'<<='
    SHR_ASSIGN = r'>>='

    LAND = r'&&'
    LOR = r'\|\|'
    ARROW = r'<-'
    INC = r'\+\+'
    DEC = r'--'
    EQL = r'=='
    SHL = r'<<'
    SHR = r'>>'
    AND_NOT = r'&\^'
    NEQ = r'!='
    LEQ = r'<='
    GEQ = r'>='
    DEFINE = r':='
    ELLIPSIS = r'\.\.\.'

    ADD = r'\+'
    SUB = r'-'
    MUL = r'\*'
    QUO = r'/'
    REM = r'%'
    AND = r'&'
    OR = r'\|'
    XOR = r'\^'
    LSS = r'<'
    GTR = r'>'
    ASSIGN = r'='
    NOT = r'\!'

    # Delimiters
    LPAREN = r'\('
    LBRACK = r'\['
    LBRACE = r'{'
    COMMA = r'\,'
    PERIOD = r'\.'

    RPAREN = r'\)'
    RBRACK = r'\]'
    RBRACE = r'}'
    SEMICOLON = r';'
    COLON = r':'

    NEWLINE = r'\n'

    # # Ignored pattern
    # ignore_newline = r'\n+'

    # # Extra action for newlines
    # def ignore_newline(self, t):
    #     self.lineno += t.value.count('\n')

    def error(self, t):
        raise LexerError("Illegal character '%s'" % t.value[0])


class GoParser(Parser):
    log = SlyLogger(open(os.devnull, 'w'))  # To enable logging: SlyLogger(sys.stderr)

    tokens = GoLexer.tokens

    precedence = (
        ('left', ADD, SUB),
        ('left', MUL, QUO),
        ('right', USUB, UXOR, UNOT, UADD),
    )

    def __init__(self):
        self.names = { }

    @_(
        'line'
    )
    def start(self, p):
        pass

    @_(
        'package NEWLINE line',
        'package NEWLINE',
        'NEWLINE line',
        '_import NEWLINE line',
        '_import NEWLINE',
        'comment line',
        'comment',
        'func_decl NEWLINE line',
        'func_decl NEWLINE',
        'stmt line',
        'stmt'
    )
    def line(self, p):
        pass

    @_('PACKAGE IDENT')
    def package(self, p):
        pass

    @_(
        'IMPORT STRING_LITERAL',
        'IMPORT IDENT STRING_LITERAL',
        'IMPORT PERIOD STRING_LITERAL',
        'IMPORT LPAREN _import_list NEWLINE RPAREN',
        'IMPORT LPAREN _import_list RPAREN',
        'IMPORT LPAREN NEWLINE _import_list NEWLINE RPAREN',
        'IMPORT LPAREN NEWLINE _import_list RPAREN',
    )
    def _import(self, p):
        pass

    @_(
        'STRING_LITERAL',
        'STRING_LITERAL NEWLINE',
        'STRING_LITERAL _import_list',
        'STRING_LITERAL NEWLINE _import_list',
        'IDENT STRING_LITERAL',
        'IDENT STRING_LITERAL NEWLINE',
        'IDENT STRING_LITERAL _import_list',
        'IDENT STRING_LITERAL NEWLINE _import_list',
        'PERIOD STRING_LITERAL',
        'PERIOD STRING_LITERAL NEWLINE',
        'PERIOD STRING_LITERAL _import_list',
        'PERIOD STRING_LITERAL NEWLINE _import_list'
    )
    def _import_list(self, p):
        pass

    @_('FUNC IDENT func_type block_stmt')
    def func_decl(self, p):
        pass

    @_('FUNC func_type block_stmt')
    def func_lit(self, p):
        pass

    @_(
        'func_lit',
        'func_lit COMMA func_lits',
    )
    def func_lits(self, p):
        pass

    @_(
        'LPAREN field_list RPAREN field_list',
        'LPAREN field_list RPAREN LPAREN field_list RPAREN'
    )
    def func_type(self, p):
        pass

    @_(
        '',
        'field',
        'field COMMA field_list',
        'field NEWLINE field_list'
    )
    def field_list(self, p):
        pass

    @_(
        '_type',
        'ELLIPSIS _type',
        'IDENT _type',
        'IDENT ELLIPSIS _type',
        'FUNC LPAREN RPAREN _type',
        'FUNC LPAREN RPAREN ELLIPSIS _type',
        'IDENT LPAREN RPAREN _type',
        'IDENT LPAREN RPAREN ELLIPSIS _type',
        'MUL _type',
        'ELLIPSIS MUL _type',
        'IDENT MUL _type',
        'IDENT ELLIPSIS MUL _type',
        'FUNC LPAREN RPAREN MUL _type',
        'FUNC LPAREN RPAREN ELLIPSIS MUL _type',
        'IDENT LPAREN RPAREN MUL _type',
        'IDENT LPAREN RPAREN ELLIPSIS MUL _type',
        'MUL expr',
        'ELLIPSIS MUL expr',
        'IDENT MUL expr',
        'IDENT ELLIPSIS MUL expr',
        'FUNC LPAREN RPAREN MUL expr',
        'FUNC LPAREN RPAREN ELLIPSIS MUL expr',
        'IDENT LPAREN RPAREN MUL expr',
        'IDENT LPAREN RPAREN ELLIPSIS MUL expr',
    )
    def field(self, p):
        pass

    @_(
        'LBRACE stmts RBRACE',
        'LBRACE NEWLINE stmts RBRACE',
        'LBRACE case_clause_list RBRACE',
        'LBRACE NEWLINE case_clause_list RBRACE',
    )
    def block_stmt(self, p):
        pass

    @_(
        'case_clause',
        'case_clause case_clause_list',
    )
    def case_clause_list(self, p):
        pass

    @_(
        'stmt',
        'stmt stmts',
        'NEWLINE stmts'
    )
    def stmts(self, p):
        pass

    @_(
        'expr',
        'expr NEWLINE'
    )
    def stmt(self, p):
        pass

    @_('COMMENT')
    def comment(self, p):
        pass

    @_('call_expr')
    def expr(self, p):
        pass

    @_(
        'selector_expr LPAREN args RPAREN',
        'IDENT LPAREN args RPAREN',
        '_type LPAREN args RPAREN',
        'selector_expr LPAREN args ELLIPSIS RPAREN',
        'IDENT LPAREN args ELLIPSIS RPAREN',
        '_type LPAREN args ELLIPSIS RPAREN',
    )
    def call_expr(self, p):
        pass

    @_('selector_expr')
    def expr(self, p):
        pass

    @_(
        'IDENT PERIOD IDENT',
        'selector_expr PERIOD IDENT',
        'call_expr PERIOD IDENT'
    )
    def selector_expr(self, p):
        pass

    @_(
        'IDENT PERIOD LPAREN expr RPAREN',
        'IDENT PERIOD LPAREN TYPE RPAREN',
        'expr PERIOD LPAREN expr RPAREN',
        'expr PERIOD LPAREN TYPE RPAREN',
    )
    def expr(self, p):
        pass

    @_('comment')
    def expr(self, p):
        pass

    @_(
        'assign_stmt NEWLINE',
        'assign_stmt'
    )
    def stmt(self, p):
        pass

    @_('for_stmt NEWLINE')
    def stmt(self, p):
        pass

    @_('range_stmt NEWLINE')
    def stmt(self, p):
        pass

    @_('if_stmt NEWLINE')
    def stmt(self, p):
        pass

    @_('switch_stmt NEWLINE')
    def stmt(self, p):
        pass

    @_(
        'expr DEFINE expr',
        'expr ASSIGN expr',
        'expr ADD_ASSIGN expr',
        'expr SUB_ASSIGN expr',
        'expr MUL_ASSIGN expr',
        'expr QUO_ASSIGN expr',
        'expr REM_ASSIGN expr',
        'expr AND_ASSIGN expr',
        'expr OR_ASSIGN expr',
        'expr XOR_ASSIGN expr',
        'expr AND_NOT_ASSIGN expr',
        'expr SHL_ASSIGN expr',
        'expr SHR_ASSIGN expr',
    )
    def assign_stmt(self, p):
        pass

    @_(
        'FOR block_stmt',
        'FOR expr block_stmt',
        'FOR stmt SEMICOLON expr SEMICOLON stmt block_stmt'
    )
    def for_stmt(self, p):
        pass

    @_(
        'FOR RANGE expr block_stmt',
        'FOR expr DEFINE RANGE expr block_stmt',
        'FOR expr COMMA expr DEFINE RANGE expr block_stmt',
        'FOR expr ASSIGN RANGE expr block_stmt',
        'FOR expr COMMA expr ASSIGN RANGE expr block_stmt',
    )
    def range_stmt(self, p):
        pass

    @_(
        'IF expr block_stmt',
        'IF expr block_stmt ELSE block_stmt',
        'IF expr block_stmt ELSE if_stmt',
        'IF stmt SEMICOLON expr block_stmt',
        'IF stmt SEMICOLON expr block_stmt ELSE block_stmt',
        'IF stmt SEMICOLON expr block_stmt ELSE if_stmt'
    )
    def if_stmt(self, p):
        pass

    @_(
        'SWITCH block_stmt',
        'SWITCH stmt block_stmt',
        'SWITCH expr block_stmt',
        'SWITCH stmt SEMICOLON expr block_stmt'
    )
    def switch_stmt(self, p):
        pass

    @_(
        'CASE expr COLON NEWLINE stmts',
        'CASE _type_list COLON NEWLINE stmts',
        'DEFAULT COLON NEWLINE stmts',
    )
    def case_clause(self, p):
        pass

    @_(
        '_type',
        '_type COMMA _type_list',
    )
    def _type_list(self, p):
        pass

    @_(
        'RETURN args NEWLINE',
        'RETURN func_lits NEWLINE'
    )
    def stmt(self, p):
        pass

    @_(
        'TYPE IDENT STRUCT LBRACE field_list RBRACE NEWLINE',
        'TYPE IDENT STRUCT LBRACE NEWLINE field_list RBRACE NEWLINE',
        'TYPE IDENT STRUCT LBRACE field_list NEWLINE RBRACE NEWLINE',
        'TYPE IDENT STRUCT LBRACE NEWLINE field_list NEWLINE RBRACE NEWLINE',
        'TYPE IDENT INTERFACE LBRACE field_list RBRACE NEWLINE',
        'TYPE IDENT INTERFACE LBRACE NEWLINE field_list RBRACE NEWLINE',
        'TYPE IDENT INTERFACE LBRACE field_list NEWLINE RBRACE NEWLINE',
        'TYPE IDENT INTERFACE LBRACE NEWLINE field_list NEWLINE RBRACE NEWLINE',
        'VAR value_spec NEWLINE',
        'CONST value_spec NEWLINE',
        'IMPORT value_spec NEWLINE',
        'TYPE value_spec NEWLINE',
    )
    def stmt(self, p):
        pass

    @_(
        'BREAK NEWLINE',
        'CONTINUE NEWLINE',
        'GOTO IDENT NEWLINE',
        'FALLTHROUGH NEWLINE'
    )
    def stmt(self, p):
        pass

    @_(
        'IDENT COLON'
    )
    def stmt(self, p):
        pass

    @_(
        '',
        'expr',
        'TYPE',
        'expr COMMA args',
        'TYPE COMMA args',
    )
    def args(self, p):
        pass

    @_(
        'BOOL',
        'INT8',
        'INT16',
        'INT32',
        'INT64',
        'UINT8',
        'UINT16',
        'UINT32',
        'UINT64',
        'INT',
        'UINT',
        'RUNE',
        'BYTE',
        'UINTPTR',
        'FLOAT32',
        'FLOAT64',
        'COMPLEX64',
        'COMPLEX128',
        'STRING',
    )
    def _type(self, p):
        pass

    @_(
        'IDENT COMMA value_spec array_type ASSIGN expr',
        'IDENT COMMA value_spec _type ASSIGN expr',
        'IDENT COMMA value_spec ASSIGN expr',
        'IDENT array_type ASSIGN expr',
        'IDENT _type ASSIGN expr',
        'IDENT ASSIGN expr',
        'IDENT COMMA value_spec array_type',
        'IDENT COMMA value_spec _type',
        'IDENT COMMA value_spec',
        'IDENT array_type',
        'IDENT _type',
    )
    def value_spec(self, p):
        pass

    @_(
        'LBRACK expr RBRACK _type',
        'LBRACK expr RBRACK array_type',
        'LBRACK RBRACK _type',
        'LBRACK RBRACK array_type',
    )
    def array_type(self, p):
        pass

    @_(
        'expr LBRACK expr RBRACK'
    )
    def expr(self, p):
        pass

    @_(
        'expr LBRACK COLON expr RBRACK',
        'expr LBRACK expr COLON RBRACK',
        'expr LBRACK expr COLON expr RBRACK',
        'expr LBRACK expr COLON expr COLON expr RBRACK'
    )
    def expr(self, p):
        pass

    @_('map_type')
    def expr(self, p):
        pass

    @_(
        'MAP LBRACK expr RBRACK expr',
        'MAP LBRACK _type RBRACK _type',
        'MAP LBRACK _type RBRACK interface_type',
    )
    def map_type(self, p):
        pass

    @_(
        'INTERFACE LBRACE field_list RBRACE'
    )
    def interface_type(sef, p):
        pass

    @_(
        'expr COLON expr',
        'expr COLON expr COMMA NEWLINE',
        'expr COLON expr COMMA key_value_list',
        'expr COLON expr COMMA NEWLINE key_value_list',
    )
    def key_value_list(self, p):
        pass

    @_(
        'map_type LBRACE key_value_list RBRACE',
        'map_type LBRACE NEWLINE key_value_list RBRACE',
        'map_type LBRACE RBRACE',
    )
    def expr(self, p):
        pass

    @_(
        'array_type LBRACE expr RBRACE',
        'array_type LBRACE NEWLINE expr RBRACE',
        'array_type LBRACE expr NEWLINE RBRACE',
        'array_type LBRACE NEWLINE expr NEWLINE RBRACE',
        'array_type LBRACE RBRACE',
    )
    def expr(self, p):
        pass

    @_(
        'array_type'
    )
    def expr(self, p):
        pass

    @_(
        'expr LAND expr',
        'expr LOR expr',
        'expr ARROW expr',
        'expr EQL expr',
        'expr SHL expr',
        'expr SHR expr',
        'expr AND_NOT expr',
        'expr NEQ expr',
        'expr LEQ expr',
        'expr GEQ expr',
        'expr ADD expr',
        'expr SUB expr',
        'expr MUL expr',
        'expr QUO expr',
        'expr REM expr',
        'expr AND expr',
        'expr OR expr',
        'expr XOR expr',
        'expr LSS expr',
        'expr GTR expr'
    )
    def expr(self, p):
        pass

    @_(
        'SUB expr %prec USUB',
        'XOR expr %prec UXOR',
        'NOT expr %prec UNOT',
        'AND expr %prec UADD',
    )
    def expr(self, p):
        pass

    @_(
        'INC expr',
        'expr INC',
        'DEC expr',
        'expr DEC'
    )
    def expr(self, p):
        pass

    @_('LPAREN expr RPAREN')
    def expr(self, p):
        pass

    @_('IMAG_LITERAL')
    def expr(self, p):
        pass

    @_('FLOAT_LITERAL')
    def expr(self, p):
        pass

    @_('INT_LITERAL')
    def expr(self, p):
        pass

    @_('CHAR_LITERAL')
    def expr(self, p):
        pass

    @_('STRING_LITERAL')
    def expr(self, p):
        pass

    @_('TRUE')
    def expr(self, p):
        pass

    @_('FALSE')
    def expr(self, p):
        pass

    @_(
        'expr COMMA expr',
        'expr COMMA NEWLINE expr'
    )
    def expr(self, p):
        pass

    @_(
        'expr COMMA',
        'expr COMMA NEWLINE'
    )
    def expr(self, p):
        pass

    @_('MUL IDENT')
    def expr(self, p):
        pass

    @_('IDENT')
    def expr(self, p):
        pass


lexer = GoLexer()
parser = GoParser()

def parse(text):
    return parser.parse(lexer.tokenize(text.lstrip().rstrip() + '\n'))
