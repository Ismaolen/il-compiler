# IL-Compiler Reference

(Modified after the compilerbook(Introduction to Compilers and Language Design Second Edition) by Prof. Douglas Thain, Chapter APPENDIX B. THE B-MINOR LANGUAGE: pages 222-226)

This compiler is set to achive compilation of a subset of the B-Minor language.
For easier reference in this file our subset of B-Minor will be called B-Minor-Minor.

# Tokens

In B-Minor-Minor, whitespace is any combination of the following characters:
tabs, spaces, linefeed, and carriage return. The placement of whitespace is
not significant in B-Minor-Minor. Both C-style and C++-style comments are valid
in B-Minor-Minor:

```c
/* A C-style comment */

a = 5; // A C++ style comment
```

Identifiers (i.e. variable and function names) may contain letters, numbers,
and underscores. Identifiers must begin with a letter or an underscore.
These are examples of valid identifiers:

```c
i x mystr BigLongName
```

The following strings are B-Minor-Minor keywords and may not be used as
identifiers:

```c
boolean 
true 
false 
integer  
char
string
array
if
else
print
while
```

# Types
## Atomic
B-Minor-Minor has four atomic types: integers, booleans and characters.
A variable is declared as a name followed by a colon, then a type and an
optional initializer. For example:

- x: integer;
- y: integer = 123;
- b: boolean = false;
- c: char = 'q';

An integer is always a signed 64 bit value. boolean can take the literal
values true or false and a character can be a standardised ASCII-Character.

## Compound 
B-Minor-Minor also has two compound types containing one or more values of a single atomic type: strings and arrays.
A variable of these types is declared as a name followed by a colon, then a type and an
optional initializer. For example:

- s: string = "";
- hello: string = "hello bminor";
- a: array [5] integer;
- b: array [5] integer = {1,2,3,4,5};
- months: array [3] string = {"January","February","March"};
- values: array [2] boolean = {true,false};

Strings contain a series of single characters combined into one single string. Arrays always contain one or multiple single values combined into a group.

# Expressions

B-Minor-Minor has some of the arithmetic operators found in C, with the same
meaning and level of precedence:
- `[]` : array subscript
- `+` and `-` : addition and subtraction
- `*` and `\` : multiplication and division
- `%` : modulo operator
- `==` `!=` : comparison for equality and non-equality
- `>` `<` : comparison for greater and smaller than
- `!` : not operator
- `=` : assignment

B-Minor-Minor is strictly typed. This means that you may only assign a value to a variable if the types match exactly. You cannot
perform many of the fast-and-loose conversions found in C. For example,
arithmetic operators can only apply to integers. Comparisons can
be performed on arguments of any type, but only if they match. Logical
operations can only be performed on booleans.

# Statements

## If
B-Minor-Minor has the ability to perform if statements. These statements operate like if statements in c.

E.g.:
```c
result: integer;

if( x == y )
{
    result = 100;
} 
else
{
    result = 1;
}

```

## While
B-Minor-Minor has the ability to perform while loops. This loop operates like a while-loop in c.

E.g.:
```c
i: integer = 100;

while(i < 110)
{
    i = i + 1;
}

```


## Print
The print statement is a little unusual because it is a statement and
not a function call. print takes a list of expressions separated by commas,
and prints each out to the console.

Usage of `print`:

```C
hello_str: string = "Hello World";
print "Variable string has following value: ", hello_str, "\n";
```
Output: 
```Bash
Variable string has following value: Hello World
```

`Print` does not need parenthesis to work. To combine multiple strings for an output, use `,` in between either string variables or hard coded strings living in two `" "`. To finalize a print statement we use the `;` as always.
Note that each element in the list following a print statement is an
expression of any type. The print mechanism will automatically infer
the type and print out the proper representation.

# Functions and Main

## Functions
Functions are declared in the same way as variables, except giving a type
of function followed by the return type, arguments, and code:
```C
timesTwo: function integer ( x: integer ) = {
    return x*2;
}
```

The return type of a function must be one of the four atomic types,
or void to indicate no type. Function arguments may be of any type.
integer, boolean, and char arguments are passed by value, while
string and array arguments are passed by reference. As in C, arrays
passed by reference have an indeterminate size, and so the length is typically passed as an extra argument:

```C
printarray: function void
( a: array [] integer, size: integer ) = {
    i: integer;
    for( i = 0; i < size; i + 1) {
        print a[i], "\n";
    }
}
```

## Main 
Due to the fact, that this language does not support function calls, a `main` function is not supported either. The `.bminor` file itself serves as the main function. Because of that no call parameters can be passed to a bminor program.

