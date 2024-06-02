import os
import sys

import subprocess
import argparse

from logger.logger import print_status
from logger.logger import set_log_level

from src.grammarJ import Parser
from src.semantics import SemanticAnalyzer
from src.codegen import CodeGenerator
from src.data_storage import load_data_from_json


def parser_init():
    """
    Function to declare an argument parser for all the possible command line arguments used in this script
    @return: instance of ArgumentParser
    """
    parser = argparse.ArgumentParser(
        description="Tool for creating assembly code from a file written in b-minor"
    )

    parser.add_argument(
        "--in",
        help="Path to file with b-minor code",
        action="store",
        dest="in_file",
        required=True,
        type=str,
    )

    parser.add_argument(
        "--out",
        help="Path to assembly output file",
        action="store",
        dest="out_file",
        nargs='?',
        const='data/output.s',
        required=False,
        type=str,
        default='data/json_asts/ast.json'
    )

    parser.add_argument(
        "--ll",
        help="Log level",
        action="store",
        dest="log_level",
        nargs='?',
        const=1,
        required=False,
        type=int,
        default=1
    )

    return parser


def main(in_file: str, out_file: str, log_level: int):

    set_log_level(log_level)

    # Path details
    grammar_path = 'grammar/bminor.tx'
    source_code_path = in_file
    ast_output_path = out_file

    # Creating and using the parser
    parser = Parser(grammar_path)
    parser.load_grammar()
    parser.parse(source_code_path)

    parser.save_ast(ast_output_path)

    return 0

if __name__ == '__main__':
    args = vars(parser_init().parse_args())

    main(
        args["in_file"],
        args["out_file"],
        args["log_level"]
    )
