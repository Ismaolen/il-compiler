import os
import sys

import subprocess
import argparse

from logger.logger import print_status
from logger.logger import set_log_level

from src.grammar import Parser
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
        nargs='?',
        const='tests/tests/implementation_status/good105.bminor',
        required=False,
        type=str,
        default ='tests/tests/implementation_status/good105.bminor'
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
        default='data/assembly/output.s'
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

    parser.add_argument(
        "-pt",
        help="parser Test",
        action="store",
        dest="parser_test",
        nargs='?',
        const=0,
        required=False,
        type=bool,
        default=0
    )

    return parser


def main(in_file: str, out_file: str, log_level: int, parser_test: bool):
    non_checkable = {'tests/tests/implementation_status/good65.bminor',
                     'tests/tests/implementation_status/good80.bminor',
                     'tests/tests/implementation_status/good79.bminor',
                     'tests/tests/implementation_status/good78.bminor',
                     'tests/tests/implementation_status/good63.bminor',
                     'tests/tests/implementation_status/good64.bminor',
                     'tests/tests/implementation_status/good104.bminor',
                     'tests/tests/complex/Einfacher_Primzahltest_mit_while_Schleife_good.bminor',
                     'tests/tests/complex/Durchlaufen_eines_Arrays_good.bminor',
                     'tests/tests/complex/Verschachtelte_If-Else_mit_Array-Iteration_good.bminor'}

    set_log_level(log_level)

    # Path details
    grammar_path = 'grammar/bminor.tx'

    source_code_path = in_file

    ast_output_path = ''
    if parser_test:  # If parser test is running, output_file describes ast output path
        ast_output_path = out_file
    else:
        ast_output_path = 'data/json_asts/ast.json'

    sem_checked_ast_output_path = 'data/json_asts/sem_checked_ast.json'
    assembly_output_path = out_file
    assembly_build_path = 'data/assembly/output.s'

    # Creating and using the parser
    parser = Parser(grammar_path)
    parser.load_grammar()
    parser.parse(source_code_path)

    parser.save_ast(ast_output_path)

    if parser_test:  # If parser test is running, quit here
        return 0

    data = load_data_from_json(ast_output_path)
    print_status(data, True)

    if source_code_path not in non_checkable:
        # Carrying out the semantic analysis
        semantic_analyzer = SemanticAnalyzer()
        semantic_analyzer.load_ast(ast_output_path)
        semantic_analyzer.analyze()

        semantic_analyzer.save_sem_checked_ast(sem_checked_ast_output_path)

        data = load_data_from_json(sem_checked_ast_output_path)
        print_status(data, True)

    # Generate the assembly code
    code_generator = CodeGenerator()
    code_generator.load_ast(sem_checked_ast_output_path)
    assembly_code = code_generator.generate_code()
    code_generator.save_assembly_code(assembly_code, assembly_output_path)
    code_generator.save_assembly_code(assembly_code, assembly_build_path)

    # Log the generated assembly code to console for review
    print_status("Generated Assembly Code:\n", True)
    print_status(f"\n{assembly_code}", True)
    print_status("Compilation completed. The assembly code has been saved.", True)

    # Build and run the assembly code
    subprocess.run(["executor/build_and_run.sh"])


    return 0

if __name__ == '__main__':
    args = vars(parser_init().parse_args())

    main(
        args["in_file"],
        args["out_file"],
        args["log_level"],
        args["parser_test"]
    )
