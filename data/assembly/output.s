.intel_syntax noprefix

.section .text
.globl _start
.extern printf
.extern exit

result1_calc:
    mov eax, [y]
    push rax
    mov eax, [x]
    mov ecx, eax
    pop rax
    add eax, ecx
    mov [result1], eax
    ret

result2_calc:
    mov eax, [f]
    push rax
    mov eax, [x]
    mov ebx, eax
    pop rax
    imul eax, ebx
    push rax
    mov eax, [y]
    mov ebx, eax
    pop rax
    cdq
    idiv ebx
    push rax
    mov eax, 1
    mov ecx, eax
    pop rax
    add eax, ecx
    mov [result2], eax
    ret

result3_calc:
    mov eax, [y]
    push rax
    mov eax, 1
    push rax
    mov eax, [y]
    push rax
    mov eax, [x]
    mov ebx, eax
    pop rax
    imul eax, ebx
    push rax
    mov eax, [f]
    mov ebx, eax
    pop rax
    cdq
    idiv ebx
    mov ebx, eax
    pop rax
    cdq
    idiv ebx
    mov ecx, eax
    pop rax
    add eax, ecx
    mov [result3], eax
    ret

print_function_1:
    push rbp              # Sicherung des Base-Pointers
    lea rdi, [str_1]
    xor eax, eax
    call printf
    mov esi, [result1]
    lea rdi, [buffer]
    xor eax, eax
    call printf
    pop rbp               # Wiederherstellung des Base-Pointers
    ret

print_function_2:
    push rbp              # Sicherung des Base-Pointers
    lea rdi, [str_2]
    xor eax, eax
    call printf
    mov esi, [result2]
    lea rdi, [buffer]
    xor eax, eax
    call printf
    pop rbp               # Wiederherstellung des Base-Pointers
    ret

print_function_3:
    push rbp              # Sicherung des Base-Pointers
    lea rdi, [str_3]
    xor eax, eax
    call printf
    mov esi, [result3]
    lea rdi, [buffer]
    xor eax, eax
    call printf
    pop rbp               # Wiederherstellung des Base-Pointers
    ret

exit_program:
    mov eax, 0
    mov edi, eax          # Kopiere eax nach edi für den Exit-Codes
    call exit

_start:
	call result1_calc
	call result2_calc
	call result3_calc
	call print_function_1
	call print_function_2
	call print_function_3
	call exit_program

.section .data
	buffer: .asciz "Ergebnis: %d\n"
x: .long 40
	y: .long 40
	f: .long 60
	result1: .long 0
	result2: .long 0
	result3: .long 0
	str_1: .asciz "\nResult 1 value:\t"
	str_2: .asciz "\nResult 2 value:\t"
	str_3: .asciz "\nResult 3 value:\t"
