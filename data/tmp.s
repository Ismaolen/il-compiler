.intel_syntax noprefix
.section .data
y: .long 80         # Deklaration und Initialisierung der Variable y
x: .long 25          # Deklaration und Initialisierung der Variable x
f: .long 0           # Deklaration der Variable f
u: .long 10          # Deklaration der Variable u
t: .long 0           # Deklaration der Variable t

buffer: .asciz "Ergebnis: %d\n"  # Definiert die Nachricht mit einem neuen Zeilenende

.section .text
.global _start
.extern printf
.extern exit

_start:

    push rbp
    sub rsp, 16                     # RSP um 8 subtrahieren, um die 16-Byte-Alignment sicherzustellen

    # Berechnung: x + y + y
    mov rax, qword ptr [x]    # eax = x (25)
    # add rax, qword ptr [y]    # eax = x + y (105)
    # add rax, qword ptr [y]    # eax = x + y + y (185)

    # Speichern des Ergebnisses in t
    mov qword ptr [t], rax    # t = 185

    # Parameter für printf vorbereiten
    lea rdi, [rip + buffer]           # Erster Parameter: Format-String
    mov rsi, qword ptr [t]
    xor rax, rax                   # RAX auf 0 setzen, da printf variadisch ist

    call printf                    # Aufruf von printf

    add rsp, 16                     # Fügt 8 zu RSP hinzu, um den ursprünglichen Stack-Status wiederherzustellen
    pop rbp                        # Stellt den Basiszeiger wieder her

    # Beendet das Programm korrekt
    mov rax, 60                    # syscall number for exit
    # mov rdi, 80
    xor rdi, rdi                   # Exit code 0
    syscall                        # perform the exit syscall
