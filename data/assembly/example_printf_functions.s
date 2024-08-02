.intel_syntax noprefix
.section .data
y: .long 80         # Deklaration und Initialisierung der Variable y
x: .long 25         # Deklaration und Initialisierung der Variable x
f: .long 0          # Deklaration der Variable f
u: .long 10         # Deklaration der Variable u
t: .long 0          # Deklaration der Variable t

buffer: .asciz "Ergebnis: %d\n"  # Format-String für printf

.section .text
.globl _start
.extern printf
.extern exit

_start:
    call berechnung_x_y_y
    call speichere_ergebnis
    call ausgabe
    call beende_programm

berechnung_x_y_y:
    # Berechnung: x + y + y
    push rbp              # Sicherung des Base-Pointers
    mov rbp, rsp          # Setzen des Base-Pointers

    mov eax, [x]          # eax = x (25)
    add eax, [y]          # eax = x + y (105)
    add eax, [y]          # eax = x + y + y (185)

    pop rbp               # Wiederherstellung des Base-Pointers
    ret

speichere_ergebnis:
    push rbp              # Sicherung des Base-Pointers
    mov rbp, rsp          # Setzen des Base-Pointers
    # Speichern des Ergebnisses in t
    mov [t], eax          # t = 185
    pop rbp               # Wiederherstellung des Base-Pointers
    ret

ausgabe:
    push rbp              # Sicherung des Base-Pointers
    mov rbp, rsp          # Setzen des Base-Pointers

    # Aufruf von printf zur Ausgabe des Ergebnisses
    mov esi, eax          # Wert, der gedruckt werden soll (185)
    lea rdi, [buffer]     # Adresse des Format-Strings
    xor eax, eax          # Anzahl der Gleitkomma-Argumente auf 0 setzen
    call printf           # printf("Ergebnis: %d\n", 185)

    pop rbp               # Wiederherstellung des Base-Pointers
    ret

beende_programm:
    push rbp              # Sicherung des Base-Pointers
    mov rbp, rsp          # Setzen des Base-Pointers

    # Setze das Ergebnis in edi, welches als Exit-Code verwendet wird
    mov eax, [t]          # Lade den Rückgabewert in eax
    mov edi, eax          # Kopiere eax nach edi für den Exit-Code
    call exit             # Beende das Programm mit dem Rückgabewert

    pop rbp               # Wiederherstellung des Base-Pointers
    ret
