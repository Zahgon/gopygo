#!/usr/bin/python3
# -*- coding: utf-8 -*-

"""
.. module:: __init__
    :synopsis: Go unparser (code generator) module.
"""

import re
import json

from gopygo.enums import Token
from gopygo.ast import Ident, FuncType

INDENT = '    '

camel_to_snake_pattern = re.compile(r'(?<!^)(?=[A-Z])')


def _camel_to_snake(string):
    return camel_to_snake_pattern.sub('_', string).lower()


def _get_node_type(object):
    return _camel_to_snake(object.__class__.__name__)


class Generator():
    def __init__(self):
        self.indent = 0

    def file(self, node):
        pass

    def package(self, node):
        pass

    def import_spec(self, node):
        pass

    def func_decl(self, node):
        pass

    def func_type(self, node):
        pass

    def field_list(self, node, separator=', ', indent=''):
        pass

    def field(self, node):
        pass

    def block_stmt(self, node):
        pass

    def selector_expr(self, node):
        pass

    def call_expr(self, node):
        pass

    def value_spec(self, node):
        pass

    def comment(self, node):
        pass

    def str(self, node):
        pass

    def expr_stmt(self, node):
        pass

    def assign_stmt(self, node):
        pass

    def return_stmt(self, node):
        pass

    def binary_expr(self, node):
        pass

    def unary_expr(self, node):
        pass

    def paren_expr(self, node):
        pass

    def list(self, node, separator=', ', indent=''):
        pass

    def for_stmt(self, node):
        pass

    def range_stmt(self, node):
        pass

    def branch_stmt(self, node):
        pass

    def labeled_stmt(self, node):
        pass

    def if_stmt(self, node):
        pass

    def switch_stmt(self, node):
        pass

    def case_clause(self, node):
        pass

    def array_type(self, node):
        pass

    def index_expr(self, node):
        pass

    def basic_lit(self, node):
        pass

    def composite_lit(self, node):
        pass

    def decl_stmt(self, node):
        pass

    def gen_decl(self, node):
        pass

    def ident(self, node):
        pass

    def type_assert_expr(self, node):
        pass

    def slice_expr(self, node):
        pass

    def map_type(self, node):
        pass

    def key_value_expr(self, node):
        pass

    def ellipsis(self, node):
        pass

    def func_lit(self, node):
        pass

    def star_expr(self, node):
        pass

    def type_spec(self, node):
        pass

    def struct_type(self, node):
        pass

    def interface_type(self, node):
        pass


def unparse(tree):
    generator = Generator()
    if isinstance(tree, (tuple, list)):
        result = ''
        for elt in tree:
            result += getattr(generator, _get_node_type(elt))(elt).rstrip() + '\n'
        return result
    else:
        return getattr(generator, _get_node_type(tree))(tree).rstrip() + '\n'
