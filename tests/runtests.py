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

    filetype_names = "*" + type + "*.bminor"
    pathlist = Path(test_path).rglob(filetype_names)

    for test_file in pathlist:

        filename = test_file.stem + ".s"
        output_filename = assembly_path / Path(filename)

        if printError:
            #result = subprocess.run(["python", "./main.py", "--in", str(test_file) , "--out", str(output_filename)])
            result = subprocess.run(["python", "./main.py", "--in", str(test_file) , "--out", str(output_filename), "--ll", "2"])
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


def run_test_parser(printError):
    test_path = 'tests/parser'
    assembly_path = 'data/parser'

    RESET = '\033[0m'
    RED = '\033[91m'
    GREEN = '\033[92m'

    filetype_names = type + "*.bminor"
    pathlist = Path(test_path).rglob(filetype_names)

    for test_file in pathlist:

        filename = test_file.stem + ".s"
        output_filename = assembly_path / Path(filename)

        if printError:
            #result = subprocess.run(["python", "./main.py", "--in", str(test_file) , "--out", str(output_filename)])
            result = subprocess.run(["python", "./main.py", "--in", str(test_file) , "--out", str(output_filename), "--ll", "2"])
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

    print("\n ---------->>Thain TESTS<<---------- \n")
    test_path = 'tests/thain'
    assembly_path = 'data/assembly/thain'
    run_test_dir(test_path, assembly_path, "good", printError)
    run_test_dir(test_path, assembly_path, "bad", printError)

    print("\n ---------->>PARSER TESTS<<---------- \n")
    #run_test_parser(printError)

    print("\n ---------->>IMPLEMENTATION STATUS TESTS<<---------- \n")
    test_path = 'tests/implementation_status'
    assembly_path = 'data/assembly/implementation_status'
    run_test_dir(test_path, assembly_path, "good", printError)
    run_test_dir(test_path, assembly_path, "bad", printError)
    


if __name__ == '__main__':
    args = vars(parser_init().parse_args())

    main(
        args["printError"],
    )

