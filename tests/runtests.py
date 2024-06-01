#!/bin/python
import subprocess
from pathlib import Path

import argparse

def parser_init():
    """
    Function to declare an argument parser for all the possible command line arguments used in this script
    @return: instance of ArgumentParser
    """
    parser = argparse.ArgumentParser(
        description="Test automation for bminor compiler"
    )

    parser.add_argument(
        "-p",
        help="Prints out the exception of a failed test",
        action="store_true",
        dest="printError",
        required=False,
    )

    return parser


def run_test_dir(test_path, assembly_path, type, printError):
    RESET = '\033[0m'
    RED = '\033[91m'
    GREEN = '\033[92m'

    filetype_names = type + "*.bminor"
    pathlist = Path(test_path).rglob(filetype_names)

    for test_file in pathlist:

        filename = test_file.stem + ".s"
        output_filename = assembly_path / Path(filename)

        if printError:
            result = subprocess.run(["python", "./main.py", "--in", str(test_file) , "--out", str(output_filename)])
        else:
            result = subprocess.run(["python", "./main.py", "--in", str(test_file) , "--out", str(output_filename)], capture_output=True, text=True)

        if result.returncode == 0:
            if type == "good":
                print(f"{GREEN}{test_file} successful! (CORRECT){RESET}")
            else:
                print(f"{RED}{test_file} successful! (INCORRECT){RESET}")
        else:
            if type == "good":
                print(f"{RED}{test_file} failed! (INCORRECT){RESET}")
            else:
                print(f"{GREEN}{test_file} failed! (CORRECT){RESET}")
            
def main(printError: bool):

    parser_test_dir = 'tests/parser'
    parser_output_dir = 'data/parser'

    printer_test_dir = 'tests/printer'
    printer_output_dir = 'data/printer'

    scanner_test_dir = 'tests/scanner'
    scanner_output_dir = 'data/scanner'

    typecheck_test_dir = 'tests/typecheck'
    typecheck_output_dir = 'data/typecheck'

    selfmade_test_dir = 'tests/selfmade'
    selfmade_output_dir = 'data/selfmade'

    implementation_status_test_dir = 'tests/implementation_status'
    implementation_status_output_dir = 'data/implementation_status'

    print("\n ---------->>PARSER TESTS<<---------- \n")
    run_test_dir(parser_test_dir, parser_output_dir, "good", printError)
    run_test_dir(parser_test_dir, parser_output_dir, "bad", printError)

    print("\n ---------->>PRINTER TESTS<<---------- \n")
    run_test_dir(printer_test_dir, printer_output_dir, "good", printError)
    run_test_dir(printer_test_dir, printer_output_dir, "bad", printError)

    print("\n ---------->>SCANER TESTS<<---------- \n")
    run_test_dir(scanner_test_dir, scanner_output_dir, "good", printError)
    run_test_dir(scanner_test_dir, scanner_output_dir, "bad", printError)

    print("\n ---------->>TYPECHECK TESTS<<---------- \n")
    run_test_dir(typecheck_test_dir, typecheck_output_dir, "good", printError)
    run_test_dir(typecheck_test_dir, typecheck_output_dir, "bad", printError)

    print("\n ---------->>SELFMADE TESTS<<---------- \n")
    run_test_dir(selfmade_test_dir, selfmade_output_dir, "good", printError)
    run_test_dir(selfmade_test_dir, selfmade_output_dir, "bad", printError)

    print("\n ---------->>IMPLEMENTATION STATUS TESTS<<---------- \n")
    run_test_dir(implementation_status_test_dir, implementation_status_output_dir, "good", printError)
    run_test_dir(implementation_status_test_dir, implementation_status_output_dir, "bad", printError)


if __name__ == '__main__':
    args = vars(parser_init().parse_args())

    main(
        args["printError"],
    )

