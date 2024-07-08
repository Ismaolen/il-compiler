#!/bin/python
import os
import subprocess
import json
import glob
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
        dest="print_error",
        required=False,
    )

    return parser


def run_test_dir(test_path, assembly_path, test_type, print_error):
    """
    Runs the tests in a specified directory
    :param test_path: The path to the directory with the tests.
    :param assembly_path: The path to the directory to store the test results in.
    :param test_type: The type of the test, wether it is good or bad code.
    :param print_error: Wether to print out errors or not.
    """

    RESET = '\033[0m'
    RED = '\033[91m'
    GREEN = '\033[92m'
    fail_count = 0
    success_count = 0

    filetype_names = "*" + test_type + "*.bminor"
    pathlist = Path(test_path).rglob(filetype_names)

    for test_file in pathlist:

        filename = test_file.stem + ".s"
        output_filename = assembly_path / Path(filename)

        test_link = f"https://gitlab.rz.htw-berlin.de/s0580078/il-compiler/-/blob/feature/leo/tests/{test_file}?ref_type=heads"

        if print_error:
            result = subprocess.run(["python", "./main.py", "--in", str(test_file) , "--out", str(output_filename), "--ll", "1"], capture_output=True, text=True)
            print("stderr:", result.stderr)
        else:
            #result = subprocess.run(["python", "./main.py", "--in", str(test_file) , "--out", str(output_filename)], capture_output=True, text=True)
            result = subprocess.run(["python", "./main.py", "--in", str(test_file), "--out", str(output_filename)], capture_output=True, text=True)

        if result.returncode == 0:
            if test_type == "good":
                print(f"{GREEN}{test_file} successful! (CORRECT){RESET}  >>  \033[1;34m{test_link}\033[0m")
                success_count = success_count + 1
            else:
                print(f"{RED}{test_file} successful! (INCORRECT){RESET}  >>  \033[1;34m{test_link}\033[0m")
                fail_count = fail_count + 1
        else:
            if test_type == "good":
                print(f"{RED}{test_file} failed! (INCORRECT){RESET}  >>  \033[1;34m{test_link}\033[0m")
                fail_count = fail_count + 1
            else:
                print(f"{GREEN}{test_file} failed! (CORRECT){RESET}  >>  \033[1;34m{test_link}\033[0m")
                success_count = success_count + 1

    print("\n")
    print(f"---------- {GREEN}{success_count} successes {RESET}|{RED} {fail_count} fails {RESET}----------")
    print("\n")


def run_test_parser(print_error):
    """
    Runs the tests in the parser directory
    :param print_error: Wether to print out errors or not.
    """

    test_path = 'tests/tests/parser'
    output_path = 'tests/data/parser'

    RESET = '\033[0m'
    RED = '\033[91m'
    GREEN = '\033[92m'
    fail_count = 0
    success_count = 0

    for dir in os.listdir(test_path):
        folder_path = os.path.join(test_path, dir)
        if os.path.isdir(folder_path):
            output_file = ""
            output_fileComp = ""
            input_file = ""

            for file_name in os.listdir(folder_path):
                if file_name.endswith('.json'):
                    output_fileComp = folder_path / Path(file_name)
                    output_file = output_path / Path(file_name)

                if file_name.endswith('.bminor'):
                    input_file = folder_path / Path(file_name)

            test_link = f"https://gitlab.rz.htw-berlin.de/s0580078/il-compiler/-/blob/feature/leo/tests/{input_file}?ref_type=heads"

            if print_error:
                result = subprocess.run(["python", "./main.py", "--in", str(input_file) , "--out", str(output_file), "--ll", "1", "--pt", "1"])
            else:
                result = subprocess.run(["python", "./main.py", "--in", str(input_file) , "--out", str(output_file), "--pt", "1"], capture_output=True, text=True)

            with open(output_fileComp, "r") as fileIn, open(output_file, "r") as fileOut:
                json_input = json.load(fileIn)
                json_output = json.load(fileOut)

            result = json_input == json_output
            
            if result:
                print(f"{GREEN}{input_file} successful! (CORRECT){RESET}  >>  \033[1;34m{test_link}\033[0m")
                success_count = success_count + 1
            else:
                print(f"{RED}{input_file} failed! (INCORRECT){RESET}  >>  \033[1;34m{test_link}\033[0m")
                fail_count = fail_count + 1

    print("\n")
    print(f"---------- {GREEN}{success_count} successes {RESET}|{RED} {fail_count} fails {RESET}----------")
    print("\n")


def link(uri, label=None):
    if label is None:
        label = uri
    parameters = ''

    # OSC 8 ; params ; URI ST <name> OSC 8 ;; ST
    escape_mask = '\033]8;{};{}\033\\{}\033]8;;\033\\'

    return escape_mask.format(parameters, uri, label)

def main(print_error: bool):


    print("\n ---------->>THAIN TESTS<<---------- \n")
    test_path = 'tests/tests/thain'
    assembly_path = 'tests/data/assembly/thain'
    run_test_dir(test_path, assembly_path, "good", print_error)
    run_test_dir(test_path, assembly_path, "bad", print_error)

    print("\n ---------->>PARSER TESTS<<---------- \n")
    run_test_parser(print_error)

    print("\n ---------->>IMPLEMENTATION STATUS TESTS<<---------- \n")
    test_path = 'tests/tests/implementation_status'
    assembly_path = 'tests/data/assembly/implementation_status'
    run_test_dir(test_path, assembly_path, "good", print_error)
    run_test_dir(test_path, assembly_path, "bad", print_error)

    print("\n ---------->>COMPLEX TESTS<<---------- \n")
    test_path = 'tests/tests/complex'
    assembly_path = 'tests/data/assembly/complex'
    run_test_dir(test_path, assembly_path, "good", print_error)


if __name__ == '__main__':
    args = vars(parser_init().parse_args())

    main(
        args["print_error"],
    )

