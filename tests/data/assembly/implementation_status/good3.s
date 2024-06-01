.intel_syntax noprefix
.section .data
y: .long 50         # Deklaration und Initialisierung der Variable y
x: .long 5         # Deklaration und Initialisierung der Variable x
f: .long 10         # Deklaration und Initialisierung der Variable f
buffer: .asciz "Ergebnis: %d\n"  # Format-String für printf

.section .text
.globl _start
.extern printf
.extern exit
_start:
    call exit       # Beende das Programm mit dem Rückgabewert
