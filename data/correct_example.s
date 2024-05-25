# to run: gcc -no-pie -g data/output.s -o executer/myprogram.out -nostartfiles -lc; ./executer/myprogram.out; echo $?;
.intel_syntax noprefix
.section .data
y: .long 80        # Deklaration und Initialisierung der Variable y
x: .long 25         # Deklaration und Initialisierung der Variable x
f: .long 0          # Deklaration der Variable f
t: .long 0          # Deklaration der Variable t

.section .text
.globl _start
_start:
    # Lade die Werte von x und y in Register
    mov eax, [x]    # eax = x
    add eax, [y]    # eax = x + y
    add eax, [y]    # eax = x + y + y // Letze Addition wird nicht durchgeführt.


    # Speichere das Ergebnis in der Variable t
    mov [t], eax

    # Setze das Ergebnis in edi, welches als Exit-Code verwendet wird
    mov edi, eax # Achtung, der exit code darf nur in einem gültigem Bereich legen zwischen 0 und 255,
                 # wenn der exit code höher als 255 ist, wird dann nur der rest der Division ausgegeben z.B. 271 mod 256= 15

    # Exit system call
    mov eax, 60     # syscall number for sys_exit
    syscall         # Systemaufruf zum Beenden des Programms
