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
        dest="printError",
        required=False,
    )

    return parser


def run_test_dir(test_path, assembly_path, type, printError):
    RESET = '\033[0m'
    RED = '\033[91m'
    GREEN = '\033[92m'
    fail_count = 0
    success_count = 0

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
                success_count = success_count + 1
            else:
                print(f"{RED}{test_file} successful! (INCORRECT){RESET}")
                fail_count = fail_count + 1
        else:
            if type == "good":
                print(f"{RED}{test_file} failed! (INCORRECT){RESET}")
                fail_count = fail_count + 1
            else:
                print(f"{GREEN}{test_file} failed! (CORRECT){RESET}")
                success_count = success_count + 1

    print("\n")
    print(f"---------- {GREEN}{success_count} successes {RESET}|{RED} {fail_count} fails {RESET}----------")
    print("\n")


def run_test_parser(printError):
    test_path = 'tests/parser'
    output_path = 'data/parser'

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

            if printError:
                #result = subprocess.run(["python", "./main.py", "--in", str(test_file) , "--out", str(output_filename)])
                result = subprocess.run(["python", "./mainJ.py", "--in", str(input_file) , "--out", str(output_file), "--ll", "2"])
            else:
                result = subprocess.run(["python", "./mainJ.py", "--in", str(input_file) , "--out", str(output_file)], capture_output=True, text=True)

            with open(output_fileComp, "r") as fileIn, open(output_file, "r") as fileOut:
                json_input = json.load(fileIn)
                json_output = json.load(fileOut)

            result = json_input == json_output
            
            if result:
                print(f"{GREEN}{input_file} successful! (CORRECT){RESET}")
                success_count = success_count + 1
            else:
                print(f"{RED}{input_file} failed! (INCORRECT){RESET}")
                fail_count = fail_count + 1

    print("\n")
    print(f"---------- {GREEN}{success_count} successes {RESET}|{RED} {fail_count} fails {RESET}----------")
    print("\n")


def main(printError: bool):

    print("\n ---------->>THAIN TESTS<<---------- \n")
    test_path = 'tests/thain'
    assembly_path = 'data/assembly/thain'
    run_test_dir(test_path, assembly_path, "good", printError)
    run_test_dir(test_path, assembly_path, "bad", printError)

    print("\n ---------->>PARSER TESTS<<---------- \n")
    run_test_parser(printError)

    print("\n ---------->>IMPLEMENTATION STATUS TESTS<<---------- \n")
    test_path = 'tests/implementation_status'
    assembly_path = 'data/assembly/implementation_status'
    run_test_dir(test_path, assembly_path, "good", printError)
    run_test_dir(test_path, assembly_path, "bad", printError)

    print("\n ---------->>ALGORITHM TESTS<<---------- \n")
    test_path = 'tests/algorithms'
    assembly_path = 'data/assembly/algorithms'
    run_test_dir(test_path, assembly_path, "good", printError)
    

if __name__ == '__main__':
    args = vars(parser_init().parse_args())

    main(
        args["printError"],
    )

