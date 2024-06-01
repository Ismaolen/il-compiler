.intel_syntax noprefix
.section .data
y: .long 50         # Deklaration und Initialisierung der Variable y
x: .long 5         # Deklaration und Initialisierung der Variable x
f: .long 10         # Deklaration und Initialisierung der Variable f
g: .long 0         # Deklaration und Initialisierung der Variable g
t: .long 11         # Deklaration und Initialisierung der Variable t
buffer: .asciz "Ergebnis: %d\n"  # Format-String für printf

.section .text
.globl _start
.extern printf
.extern exit
_start:
    mov eax, [11]    # eax = 11
    mov [t], eax    # Speichern des Ergebnisses in t
    mov esi, eax    # Wert, der gedruckt werden soll
    lea rdi, [buffer]  # Adresse des Format-Strings
    xor eax, eax    # Anzahl der Gleitkomma-Argumente auf 0 setzen
    call printf     # printf("Ergebnis: %d\n", eax)
   mov eax, [t]    # Lade den Rückgabewert in eax
    mov edi, eax    # Kopiere eax nach edi für den Exit-Code
    call exit       # Beende das Programm mit dem Rückgabewert
