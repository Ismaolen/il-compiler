.intel_syntax noprefix
.section .data
message: .asciz "Hello, World\n"  # Definiert die Nachricht mit einem neuen Zeilenende
fmt: .asciz "%s\n"                # Definiert das Format für printf

.section .text
.global _start
.extern printf
.extern exit

_start:
    push rbp                       # Sichert den Basiszeiger
    sub rsp, 8                     # RSP um 8 subtrahieren, um die 16-Byte-Alignment sicherzustellen

    # Parameter für printf vorbereiten
    lea rdi, [rip + fmt]           # Erster Parameter: Format-String
    lea rsi, [rip + message]       # Zweiter Parameter: Nachrichten-String
    xor rax, rax                   # RAX auf 0 setzen, da printf variadisch ist

    call printf                    # Aufruf von printf

    add rsp, 8                     # Fügt 8 zu RSP hinzu, um den ursprünglichen Stack-Status wiederherzustellen
    pop rbp                        # Stellt den Basiszeiger wieder her

    # Beendet das Programm korrekt
    mov rax, 60                    # syscall number for exit
    xor rdi, rdi                   # Exit code 0
    mov rdi, 160
    syscall                        # perform the exit syscall
