import os
import subprocess

import argparse

from src.grammar import Parser
from src.semantics import SemanticAnalyzer
from src.codegen import CodeGenerator
from src.data_storage import load_data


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
        required=True,
        type=str,
    )

    return parser


def main(in_file: str, out_file: str):
    # Path details
    grammar_path = 'grammar/bminor.tx'
    source_code_path = in_file
    ast_output_path = 'data/ast.json'
    sem_checked_ast_output_path = 'data/sem_checked_ast.json'
    assembly_output_path = out_file

    # Creating and using the parser
    parser = Parser(grammar_path)
    parser.load_grammar()
    ast = parser.parse(source_code_path)

    parser.save_ast(ast_output_path)

    # print
    data = load_data(ast_output_path)
    print("\n", data, "\n")

    # Carrying out the semantic analysis
    semantic_analyzer = SemanticAnalyzer()
    semantic_analyzer.load_ast(ast_output_path)
    semantic_analyzer.analyze()

    semantic_analyzer.save_sem_checked_ast(sem_checked_ast_output_path)

    data = load_data(sem_checked_ast_output_path)
    print("\n", data, "\n")

    # Generate the assembly code
    code_generator = CodeGenerator()
    code_generator.load_ast(sem_checked_ast_output_path)
    assembly_code = code_generator.generate_code()
    code_generator.save_assembly_code(assembly_code, assembly_output_path)

    # Log the generated assembly code to console for review
    print("Generated Assembly Code:\n")
    print(assembly_code)
    print("\nCompilation completed. The assembly code has been saved.")

    # Build and run the assembly code
    # print("Current directory:", os.getcwd())
    result = subprocess.run(["executer/build_and_run.sh"])

    return result.returncode


if __name__ == '__main__':
    args = vars(parser_init().parse_args())

    main(
        args["in_file"],
        args["out_file"],
    )
