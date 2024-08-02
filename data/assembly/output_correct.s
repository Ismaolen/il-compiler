.intel_syntax noprefix

.section .text
.globl _start   # must be declared for linker (gcc)
.extern printf
.extern exit

result1_calc:
    mov eax, [y]
    # mov rax, rax     # Überträgt den Wert von eax nach rax
    push rax         # Nutzt das 64-Bit Register rax
    mov eax, [x]
    pop rcx          # Holt den Wert zurück in rcx (64-Bit-Version von ecx)
    add eax, ecx     # Fügt den Wert von ecx zu eax hinzu
    mov [result1], eax
    ret

result2_calc:
    mov eax, [f]
    mov ebx, [x]
    imul eax, ebx       #; eax = f * x
    mov ebx, [y]
    cdq                 #; vorbereiten von eax zur Division (64-bit sign extend)
    idiv ebx            #; eax = (f * x) / y
    add eax, 1          #; eax = (f * x) / y + 1
    mov [result2], eax
    ret

result2_calc2:
    mov eax, [f]
    mov ebx, eax
    mov eax, [x]
    imul eax, ebx
    mov ebx, eax
    mov eax, [y]
    cdq
    idiv ebx
    mov rax, rax     # Bereitet rax vor für push
    push rax
    mov eax, 1
    pop rcx          # Holt den Wert zurück in rcx
    add eax, ecx     # Addiert ecx zu eax
    mov [result2], eax
    ret



result3_calc:
    mov eax, [y]
    mov ebx, [x]
    imul eax, ebx       #; eax = y * x
    mov ebx, [f]
    cdq                 #; vorbereiten von eax zur Division (64-bit sign extend)
    idiv ebx            #; eax = (y * x) / f
    mov ebx, 1
    cdq                 #; vorbereiten von ebx zur Division
    idiv eax            #; eax = 1 / ((y * x) / f)
    mov eax, [y]
    add eax, edx        #; eax = y + 1 / ((y * x) / f), das Ergebnis von idiv steht in edx
    mov [result3], eax
    ret












result3_calc1:
    mov eax, [y]
    mov rax, rax     # Überträgt den Wert von eax nach rax
    push rax         # Nutzt das 64-Bit Register rax
    mov eax, 1
    mov ebx, eax
    mov eax, [y]
    mov ebx, eax
    mov eax, [x]
    imul eax, ebx
    mov ebx, eax
    mov eax, [f]
    cdq
    idiv ebx
    cdq
    idiv ebx
    pop rcx          #; Holt den Wert zurück in rcx
    add eax, ecx     #; Addiert ecx zu eax
    mov [result3], eax
    ret

print_function_1:
    push rbp              # Sicherung des Base-Pointers
    # mov rbp, rsp          # Setzen des Base-Pointers
    lea rdi, [str_1]
    xor eax, eax
    call printf
    mov esi, [result1]
    lea rdi, [buffer]
    xor eax, eax
    call printf
    mov esi, [result2]
    lea rdi, [buffer]
    xor eax, eax
    call printf
    mov esi, [result3]
    lea rdi, [buffer]
    xor eax, eax
    call printf
    pop rbp               # Wiederherstellung des Base-Pointers
    ret

exit_program:
    # push rbp              # Sicherung des Base-Pointers
    # mov rbp, rsp          # Setzen des Base-Pointers


    mov eax, 10
    mov edi, eax          # Kopiere eax nach edi für den Exit-Code
    call exit

    # pop rbp               # Wiederherstellung des Base-Pointers
    # ret



_start:
    call result1_calc
    call result2_calc
    call result3_calc
    call print_function_1
    call exit_program

.section .data
    x: .long 40
    y: .long 40
    f: .long 60
    str_1: .asciz "Value of results is:\t\n"
    result1: .long 0
    result2: .long 0
    result3: .long 0
    buffer: .asciz "Ergebnis: %d\n"





