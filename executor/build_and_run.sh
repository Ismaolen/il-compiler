#!/bin/bash

# Assemble and link the assembly code into an executable file using GCC
# -no-pie: Disable position independent executable to handle the 'main' function like a regular function
# -g: Includes debug information in the executable, helpful for debugging
# -o: Specifies the output file name
# -nostartfiles: Do not use standard system startup files when linking. Useful for custom initialization scenarios. https://stackoverflow.com/questions/43050089/when-is-the-gcc-flag-nostartfiles-used#:~:text=You'd%20use%20%2Dnostartfiles%20(,software%20like%20kernels%20or%20firmwares.
# -lc: Link against the standard C library (needed for certain functionalities like system calls) https://gcc.gnu.org/onlinedocs/gcc/Link-Options.html
rm executor/myprogram.out;
gcc -no-pie -g  data/assembly/output.s -o executor/myprogram.out -nostartfiles -lc
# Execute the generated program
./executor/myprogram.out
# Show Exit-Code
echo $?


# GCC is chosen over NASM because it offers broader functionality including automatic linking,
# support for integrating standard libraries, and handling more complex build processes.
# GCC simplifies workflows by combining compilation, assembly, and linking into a single tool, which is particularly beneficial
# for projects that involve both assembly and higher-level programming elements. NASM, while ideal for
# straightforward assembly tasks, requires separate linking using tools like LD, which adds complexity
# when dealing with multifaceted projects.

# https://askubuntu.com/questions/1064619/how-can-i-compile-run-assembly-in-ubuntu-18-04
# Assemble the assembly code into an object file
#nasm -f elf64 -o executor/myprogram.o data/output.asm # assemble the program

# link the object file nasm produced into an executable file
#ld -s -o executor/myprogram executor/myprogram.o

# Run the executable

# ./executor/myprogram






