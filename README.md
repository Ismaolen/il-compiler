# IL-Compiler
The IL-Compiler can compile a subset of the programming language of B-Minor. This repository shall define the subset's language barriers and have an entire compiler chain built for it to produce assembly code.

## Installation
For this compiler to work, it will need the `textX` python package. This can be installed with the following command: 

```Bash
pip install textX
```

# Language Barriers
The B-Minor language barriers for this compiler can be found [here](./reference.md).

## Usage
A single `.bminor` file can be compiled into a `.s` file via the following command:
```Bash
python main.py --in filename.bminor --out filename.s
```

## Test 
The tests can be run all together by calling:
```Bash
python runtests.py
```

The tests in Parser, PRinter, Scanner and typecheck have been gathered from the [Github](https://github.com/dthain/compilerbook-examples/tree/master/tests) page of Douglas Thain and some have been modified.


## Authors 
Ismail Al Shuaybi, Leonhard Lehr

