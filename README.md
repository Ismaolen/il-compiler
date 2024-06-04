# IL-Compiler
The IL-Compiler can compile a subset of the programming language B-Minor. This repository shall define the subset's language barriers and have an entire compiler chain built for it to produce valid assembly code for x86_64 Linux systems.

# Overview

# Getting started 
Before runnning the compiler, we want to create and activate a virtual environment for it:

```bash
$ python3 -m venv .venv
```

Afterwards, we want to activate this environment:
```bash
$ source .venv/bin/activate
```

For this compiler to work, it will need the `textX` python package. This can be installed with the following command: 

```Bash
pip install textX
```

This command installs the `textX` and the for `textX` needed package `Arpeggio` in our virtual environment.

# Language Barriers
The B-Minor language barriers for this compiler can be found [here](./reference.md).

# Usage

## Input and output files
A single `.bminor` file can be compiled into a `.s` file via the following command:
```Bash
python main.py --in filename.bminor --out filename.s
```

The parameter `--in` is required, while `--out` is not required and defaults to `./data/output.s`.

## Log levels
The parameter `--ll` is not required.
The default log level is `1` (equal to calling `--ll 1`) , which refers to the log level `error` for only putting out error messages, but no debugging information.

If the output of debugging information is wanted, use option `--ll 2` for setting the log level to `debug`:
```Bash
python main.py --in filename.bminor --out filename.s -ll 2
```

If the output of no information is wanted, so not even errors get printed, use option `ll 0` for setting the log level to `none`:
```Bash
python main.py --in filename.bminor --out filename.s -ll 0
```

# Lexing and Parsing
# Testing
The tests can be run all together by calling:
```Bash
python runtests.py
```

If output of errors is wanted, use option `-p` for printing errors:
```Bash
python runtests.py -p
```

The tests in 'thain' have been gathered from the [Github](https://github.com/dthain/compilerbook-examples/tree/master/tests) page of Douglas Thain and have been modified for our use case.


# Authors 
Ismail Al Shuaybi, Leonhard Lehr

