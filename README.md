# IL-Compiler
The IL-Compiler can compile a subset of the programming language B-Minor. This repository shall define the subset's language barriers and have an entire compiler chain built for it to produce valid assembly code for x86_64 Linux systems.

# Overview

```mermaid
flowchart TB
    subgraph  
        direction LR
        subgraph Lexing/Parsing
            direction LR
            .bminor ==> TextX ==> AST ==> ast.json
        end
        subgraph Semantic-Analysis
            direction LR
            ast.json ==> Semantic-Analyzer ==> checked_ast.json
        end
        subgraph Code-Generation
            direction LR
            checked_ast.json ==> Code-Generator ==> .s
        end

    end
```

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

The parameter `--in` is not required and defaults to `./examples/example.bminor`.

The parameter `--out` is not required and defaults to `./data/output.s`.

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
The lexing and parsing part of this compiler is defined in `textX` grammar and thus `textX` takes over this part.


The used `textX` grammar can be found in the directory [grammar](./grammar). The main grammar file ist called [bminor.tx](./grammar/bminor.tx), which includes the grammar files for [types](./grammar/types.tx), [declarations](./grammar/declarations.tx), [statements](./grammar/statements.tx) and [assignments](./grammar/assignment.tx).

The dot graph for the used grammar looks like the following:

![grammarDOT](./data/ast_dot_files/grammar.png)


# Semantic Analysis
Semantic analysis is performed after the `json` AST has been created.

Current analysis include:
- Datatype checks at variable declaration
- Datatype checks at variable assignment to a value
- Datatype checks at variable assignment to another variable
- Datatype checks at every nesting depth (if, while)
- Check for the usage of non existent variables
- Check for the usage of uninitialized variables
- Check for division by zero (0)
- Check for correctness of if statements and its body
- Check for right array declarations, so that the type fits the assign types and assign amount
- Check for array element access is not out of bounds
- Check for correctness of print statements

# Testing
There are three types of tests:
1. [Implementation status](./testing/tests/implementation_status): The Tests in this directory gear towards a continuous and more refined testing of the implementation roadmap.
2. [Parser](./testing/tests/parser): Tests for the parsing part of the compiler, which compares the `ast.json` output of the compiler to a reference `ast.json` .
3. [Thain](./testing/tests/thain): These more general tests have been gathered from the reference page on [Github](https://github.com/dthain/compilerbook-examples/tree/master/tests) of Douglas Thain and modified for our use case.
4. [Algorithms](./testing/tests/algorithms): Test of complete algorithms and their functionality.

The tests can be run all together by calling:
```Bash
cd testing
python runtests.py
```

If output of errors are wanted, use option `-p` for printing errors:
```Bash
python runtests.py -p
```


# Authors 
Ismail Al Shuaybi, Leonhard Lehr

