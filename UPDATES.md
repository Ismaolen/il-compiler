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

## The main function
As we dive into the implementation of functions, the first big improvement is, that our .bminor 
programs don't have to use the entire file as a global code-space. The main-function is now the basis of every program.

Let's see a working example of a simple program, using the main function as its basis.
```C
main: function integer() = {
    x: integer = 7;
    y: integer = 6;
    
    z: integer = x * y;
    
    print "Result: z = %d\n", z;

    return 0;
}
```

To run the example, we simply need to execute the following command in a terminal, while being in the `il-compiler` directory.
```Bash
python main.py --in tests/tests/implementation_status/good105.bminor --out output.s
```

The compiler will run, print the print statement in the code, and print the return code.
The created assembly code can be viewed [here](./output.s).


## Calling another function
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
    print "Result: z = %d\n", res;

    return 0;
}
```

As before, we just run:
```Bash
python main.py --in tests/tests/implementation_status/good110.bminor --out output.s
```

The created assembly code can then be viewed [here](./output.s) like in the first example.

## Nested functions
We saw that one function call works pretty well, but what about function call inside a function?

The next example will call 7 functions in a row:
```C
print7: function integer(toPrint: char) = {
    print "%c", toPrint;
}

print6: function integer(toPrint: char) = {
    print "%c", toPrint;
    continue6: char = 'o';
    print7(continue6);
}

print5: function integer(toPrint: char) = {
    print "%c", toPrint;
    continue5: char = 'w';
    print6(continue5);
}

print4: function integer(toPrint: char) = {
    print "%c", toPrint;
    continue4: char = 'T';
    print5(continue4);
}

print3: function integer(toPrint: char) = {
    print "%c", toPrint;
    continue3: char = 'r';
    print4(continue3);
}*

print2: function integer(toPrint: char) = {
    print "%c", toPrint;
    continue2: char = 'u';
    print3(continue2);
}

print1: function integer(toPrint: char) = {
    print "%c", toPrint;
    continue: char = 'o';
    print2(continue);
}

main: function integer() = {
    beginning: char = 'F';

    print1(beginning);

    return 0;
}
```

Run:
```Bash
python main.py --in tests/tests/implementation_status/good116.bminor --out output.s
```

Assembly-Code: [here](./output.s).


## Recursion
Now that it is clear we can call multiple functions in one program, what about calling the same function multiple time recursively?

We have a real-life use example program, that will calculate the sum of first N natural numbers using recursion. N is 5 in this case.

/*```C
nSum: function integer(n: integer) = {
    // base condition to terminate the recursion when N = 0
    if (n == 0)
    {
        return 0;
    }

    // recursive case / recursive call
    res: integer = n + nSum(n - 1);

    return res;
}

main: function integer() = {
    n: integer = 5;

    // calling the function
    sum: integer = nSum(n);

    print "Sum : %d\n", sum;

    return 0;
}
```*/

```C
nSum: function integer(n: integer) = {
    // base condition to terminate the recursion when N = 0
    if (n == 0)
    {
        return 0;
    }

    // recursive case / recursive call
    newN: integer = n - 1;
    sum: integer = nSum(newN);
    res: integer = n + sum;

    return res;
}

main: function integer() = {
    n: integer = 5;

    // calling the function
    sum: integer = nSum(n);

    print "Sum : %d\n", sum;

    return 0;
}
```


Run:
```Bash
python main.py --in tests/tests/implementation_status/good119.bminor --out output.s
//python main.py --in tests/tests/implementation_status/good120.bminor --out output.s
```

Assembly-Code: [here](./output.s).


## Complex example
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

    print "Tak = %d\n", tak;

    return 0;
}
```

/*```C
tak: function integer(x: integer, y: integer, z: integer) = {

    while (x > y) 
    {
        oldx: integer = x;
        oldy: integer = y;
        
        x = tak(x - 1, y, z);
        y = tak(y - 1, z, oldx);
        
        if (x <= y) {
            break;
        }
        
        z = tak(z - 1, oldx, oldy);
    }
    
    return y;
}

main: function integer() = {

    x: integer = 18;
    y: integer = 12;
    z: integer = 6;
    
    tak: integer = tak(x, y, z);

    print "Tak = %d\n", tak;

    return 0;
}
```*/

Run:
```Bash
python main.py --in tests/tests/complex/simple_tak.bminor --out output.s
//python main.py --in tests/tests/complex/tak.bminor --out output.s
```

Assembly-Code: [here](./output.s).

# Authors 
Ismail Al Shuaybi, Leonhard Lehr

