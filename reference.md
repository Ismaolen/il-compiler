## IL-Compiler Reference

(Modified after the compilerbook(Introduction to Compilers and Language Design Second Edition) by Prof. Douglas Thain, Chapter APPENDIX B. THE B-MINOR LANGUAGE: pages 222-226)

This compiler is set to achive compilation of a subset of the B-Minor language.
For easier reference in this file our subset of B-Minor will be called B-Minor-Minor.

## Tokens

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
```

## Types

### Atomic
B-Minor-Minor has four atomic types: integers, booleans and characters.
A variable is declared as a name followed by a colon, then a type and an
optional initializer. For example:

- x: integer;
- y: integer = 123;
- b: boolean = false;
- c: char = 'q';

An integer is always a signed 64 bit value. boolean can take the literal
values true or false and a character can be a standardised ASCII-Character.

### Compound 
B-Minor-Minor also has two compound types containing one or more values of a single atomic type: strings and arrays.
A variable of these types is declared as a name followed by a colon, then a type and an
optional initializer. For example:

- s: string = "";
- hello: string = "hello bminor";
- a: array [5] integer;
- b: array [5] integer = {1,2,3,4,5};
- months: array [12] string = {"January","February","March"};
- values: array [2] boolean = {true,false};

Strings contain a series of single characters combined into one single string. Arrays always contain one or multiple single values combined into a group.

## Expressions
B-Minor-Minor has some of the arithmetic operators found in C, with the same
meaning and level of precedence:
- `+` and `-` : addition and subtraction
- `*` and `\` : multiplication and division
- `==` `!=` : comparison for equality and non-equality
- `>` `<` : comparison for greater and smaller than
- `=` assignment

B-Minor-Minor is strictly typed. This means that you may only assign a value to a variable if the types match exactly. You cannot
perform many of the fast-and-loose conversions found in C. For example,
arithmetic operators can only apply to integers. Comparisons can
be performed on arguments of any type, but only if they match. Logical
operations can only be performed on booleans.
