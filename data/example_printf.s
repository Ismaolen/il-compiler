.intel_syntax noprefix
.section .data
y: .long 80         # Deklaration und Initialisierung der Variable y
x: .long 25          # Deklaration und Initialisierung der Variable x
f: .long 0           # Deklaration der Variable f
u: .long 10          # Deklaration der Variable u
t: .long 0           # Deklaration der Variable t

buffer: .asciz "Ergebnis: %d\n"  # Format-String für printf

.section .text
.globl _start
.extern printf
.extern exit
_start:
    # Berechnung: x + y + y
    mov eax, [x]    # eax = x (25)
    add eax, [y]    # eax = x + y (105)
    add eax, [y]    # eax = x + y + y (185)
    sub eax, [u]    # eax = x + y + y - u (175)

    # Speichern des Ergebnisses in t
    mov [t], eax    # t = 185

    # Aufruf von printf zur Ausgabe des Ergebnisses
    mov esi, eax    # Wert, der gedruckt werden soll (185)
    lea rdi, [buffer]  # Adresse des Format-Strings
    xor eax, eax    # Anzahl der Gleitkomma-Argumente auf 0 setzen
    call printf     # printf("Ergebnis: %d\n", 185)

    # Setze das Ergebnis in edi, welches als Exit-Code verwendet wird
    # Achtung, der exit code darf nur in einem gültigem Bereich legen zwischen 0 und 255,
    # wenn der exit code höher als 255 ist, wird dann nur der rest der Division ausgegeben z.B. 271 mod 256= 15
    # Version 1 um exit aufzurufen und das Programm mit einem bestimmten Rückgabewert aufzurufen.
    mov eax, [t]    # Lade den Rückgabewert in eax
    mov edi, eax    # Kopiere eax nach edi für den Exit-Code
    call exit       # Beende das Programm mit dem Rückgabewert

    # Exit system call
    # Version 2 um exit aufzurufen und das Programm mit einem bestimmten Rückgabewert aufzurufen.
    # mov eax, [t]
    # mov edi, eax
    # mov eax, 60     # syscall number for sys_exit
    # syscall         # Systemaufruf zum Beenden des Programms
