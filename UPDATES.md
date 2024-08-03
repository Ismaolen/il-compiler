# Introduction
This file is meant to showcase the latest update of the il-compiler for the b-minor language.
The repository's readme can be found [here](./README.md) for further information about the compiler.

# Updates
The main new feature is working `functions` and thus local variables on the stack got introduced to the assembly output.
In the following sections, individual test files will show the current functionality of the compiler. The example files
will be taken from our vast test collection.
You will be guided on how to run the test and examine the result.

## Getting started 
Before running the compiler, we want to create and activate a virtual environment for it:

```bash
$ python3 -m venv .venv
```

Afterwards, we want to activate this environment:
```bash
$ source .venv/bin/activate
```

For this compiler to work, we will need the `textX` python package. This can be installed with the following command: 

```Bash
pip install textX
```

This command installs the `textX` package and the for `textX` needed package `Arpeggio` in our virtual environment.


# Demo

## 1) The main function
As we dive into the implementation of functions, the first big improvement is, that our .bminor 
programs don't have to use the entire file as a global code-space. The main-function is now the basis of every program.

Let's see a working example of a simple program, using the main function as its basis.
```C
main: function integer() = {
    x: integer = 7;
    y: integer = 6;
    
    z: integer = x * y;
    
    print "Result: z = %d\n\n", z;

    return 0;
}
```

To run the example, we simply need to execute the following command in a terminal, while being in the `il-compiler` directory.
```Bash
python main.py --in tests/tests/implementation_status/good105.bminor --out output.s
```

The compiler will run, print the print statement in the code, and print the return code.
The created assembly code can be viewed [here](./output.s).


## 2) Calling another function
Next up we have an actual function call, with multiple function arguments and a return value

The following code shall be our example:
```C
calc: function integer(x: integer, y: integer, z: integer, v: integer) = {
    res: integer = x * y + z + v;

    return res;
}

main: function integer() = {
    x: integer = 80;
    y: integer = 50;
    z: integer = 166;
    v: integer = 76;

    res: integer = calc(x, y, z, v);
    print "Result: z = %d\n\n", res;

    return 0;
}
```

As before, we just run:
```Bash
python main.py --in tests/tests/implementation_status/good110.bminor --out output.s
```

The created assembly code can then be viewed [here](./output.s) like in the first example.

## 3) Nested functions
We saw that one function call works pretty well, but what about function call inside a function?

The next example will call 7 functions in a row:
```C
print5: function integer(toPrint: integer) = {
    print "%d\n\n", toPrint;
}

print4: function integer(toPrint: integer) = {
    print "%d\n", toPrint;
    continue4: integer = 5;
    print5(continue4);
}

print3: function integer(toPrint: integer) = {
    print "%d\n", toPrint;
    continue3: integer = 4;
    print4(continue3);
}

print2: function integer(toPrint: integer) = {
    print "%d\n", toPrint;
    continue2: integer = 3;
    print3(continue2);
}

print1: function integer(toPrint: integer) = {
    print "%d\n", toPrint;
    continue: integer = 2;
    print2(continue);
}

main: function integer() = {
    beginning: integer = 1;

    print1(beginning);

    return 0;
}
```

Run:
```Bash
python main.py --in tests/tests/implementation_status/good116.bminor --out output.s
```

Assembly-Code: [here](./output.s).


## 4) Recursion
Now that it is clear we can call multiple functions in one program, what about calling the same function multiple time recursively?
For the final example, we will see if the proposed algorithm `tak` (see [here](https://en.wikipedia.org/wiki/Tak_(function))) can be implemented and compiled.

The following code is the in C implemented `tarai` function, translated to b-minor:

```C
tak: function integer(x: integer, y: integer, z: integer) = {

    while (x > y)
    {
        oldx: integer = x;
        oldy: integer = y;

        newx: integer = x - 1;
        newy: integer = y - 1;
        newz: integer = z - 1;

        x = tak(newx, y, z);
        y = tak(newy, z, oldx);

        if (x <= y) {
            break;
        }

        z = tak(newz, oldx, oldy);
    }

    return y;
}

main: function integer() = {

    x: integer = 18;
    y: integer = 12;
    z: integer = 6;

    tak: integer = tak(x, y, z);

    print "Tak = %d\n\n", tak;

    return 0;
}
```


Run:
```Bash
python main.py --in tests/tests/complex/simple_tak.bminor --out output.s
```

Assembly-Code: [here](./output.s).

# Authors 
Ismail Al Shuaybi, Leonhard Lehr

