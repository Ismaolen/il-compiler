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
Before running the compiler, we want to create and activate a virtual environment for it:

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

This command installs the `textX` package and the for `textX` needed package `Arpeggio` in our virtual environment.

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
python main.py --in filename.bminor --out filename.s --ll 2
```

If the output of no information is wanted, so not even errors get printed, use option `ll 0` for setting the log level to `none`:
```Bash
python main.py --in filename.bminor --out filename.s --ll 0
```

# Lexing and Parsing
The lexing and parsing part of this compiler is defined in `textX` grammar and thus `textX` takes over this part.

The used `textX` grammar can be found in the directory [grammar](./grammar). The main grammar file ist called [bminor.tx](./grammar/bminor.tx), which includes the grammar files for [types](./grammar/types.tx), [declarations](./grammar/declarations.tx), [statements](./grammar/statements.tx), [assignments](./grammar/assignment.tx), [conditions](./grammar/conditions.tx), [expressions](./grammar/expressions.tx) and [print-statements](./grammar/print_statements.tx).

The dot graph for the used grammar looks like the following:

![grammarDOT](./data/ast_dot_files/grammar.png)


# Semantic Analysis
Semantic analysis is performed after the `json` AST has been created.

Datatype checks happen at every nesting depth (if, while).

Current analysis include:

## 1) Datatype checks at variable declaration of single value
For example :
```c
false_string: integer = "hello";
```
Throws the following error:

```Bash
'strfalse' has wrong type of declaration value: 'hello' is not 'integer'
```

## 2) Datatype checks at variable declaration of arithmetic expression
For example :
```c
str: string = "hello" + 22;
```
Throws the following error:

```Bash
'str' has wrong type of assignment: '22' is not 'string' 
```

## 3) Datatype checks at variable assignment to a value
For example :
```c
str: string;  
str = 'g';
```
Throws the following error:

```Bash
'str' has wrong type of assignment: ''g'' is not 'string' 
```

## 4) Datatype checks at variable assignment to a variable
For example :
```c
x: integer = 5;
z: integer;
str: string = "hello";
z = x / 5 / str;
```
Throws the following error:

```Bash
'z' has wrong type of assignment : 'str' is not 'integer', it is 'string' 
```

## 5) Check for the usage of non existent variables
For example :
```c
nonexistent = 5;    
```
Throws the following error:

```Bash
Variable 'nonexistent' does not exist
```

## 6) Check for the usage of uninitialized variables
For example :
```c
y: integer;
z: integer;
y = z; 
```
Throws the following error:

```Bash
Cannot assign 'z' to a variable, 'z' has not been initialised yet
```

## 7) Check for correct array declarations, so that the type fits the assign value types
For example :
```c
intarray: array [5] integer = {1,2,"hi",4,5};
```
Throws the following error:

```Bash
'intarray' has wrong type of declaration value: 'hi' is type 'string' and not 'integer' 
```

## 8) Check correct array size
For example :
```c
intarray: array [5] integer = {1,2,3,4}; 
```
Throws the following error:

```Bash
'intarray' has wrong amount of initialization values: '4' are defined, but '5' are expected 
```

And so that the array actually has a valid size:

```c
intarray: array [0] integer;
```
Throws the following error:

```Bash
'intarray' has invalid size: '0' 
```

## 9) Check for correct array assignments
For example :
```c
b: boolean = true;
intarray: array [5] integer = {1,2,3,4,5};

intarray[2] = b;
```
Throws the following error:

```Bash
'intarray' has wrong type of assignment value: 'b' is type 'boolean' and not 'integer'
```

## 10) Check for correct types of the condition of if-statements and while-loops
Conditions with multiple expressions:
For example :
```c
x: integer = 5;
y: integer = 10;
b: boolean = true;

if( ( y == x ) || ( x == y ) && ( x == x )  && ( x == b ) )
{
    intval: integer = 100;
}
```
Throws the following error:

```Bash
If-Statement relational operation: 'x' and 'b' don't have the same type: 'integer' and 'boolean' 
```

And conditions with a single value or variable:
For example :
```c
y: integer = 10;

if( y )
{
    intval: integer = 100;
}
```
Throws the following error:

```Bash
If-Statement logical operation: 'y' doesn't have booelan-type: Type is 'integer' 
```

## 11) Check for correct types in print-statements
Non-printable variables:
For example :
```c
intarray: array [3] integer = {1,2,3};

print intarray[p], "\n";
```
Throws the following error:

```Bash
Variable 'p' does not exist, thus cannot be used for printing
```

Wrong indexing of arrays to be printed:
For example :
```c
intarray: array [3] integer = {1,2,3};

print intarray[4];
```
Throws the following error:

```Bash
Printing index of array 'intarray' has invalid index: '4' 
```

## 12) Check for integer boundaries
For example :
```c
if( 10000000000000 > 20 )
{
    j: integer = 100;

}
```
Throws the following error:

```Bash
Invalid integer size: '10000000000000'
```



## 13) Check for correctness of the body of if-statements and while-loops
Those checks involve the same checks as above.

# Testing
There are three types of tests:
1. [Implementation status](./tests/tests/implementation_status): The Tests in this directory gear towards a continuous and more refined testing of the implementation roadmap.
2. [Parser](./tests/tests/parser): Tests for the parsing part of the compiler, which compares the `ast.json` output of the compiler to a reference `ast.json` .
3. [Thain](./tests/tests/thain): These more general tests have been gathered from the reference page on [Github](https://github.com/dthain/compilerbook-examples/tree/master/tests) of Douglas Thain and modified for our use case.
4. [Algorithms](./tests/tests/complex): Test of complete algorithms and their functionality.

The tests can be run all together by calling:
```Bash
python runtests.py
```

If output of errors are wanted, use option `-p` for printing errors:
```Bash
python runtests.py -p
```


# Authors 
Ismail Al Shuaybi, Leonhard Lehr

