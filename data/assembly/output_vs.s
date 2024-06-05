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
    lea rdi, [str_1_0]
    xor eax, eax
    call printf
    mov esi, [a_1_to_5 + 1 * 4]
    lea rdi, [buffer]
    xor eax, eax
    call printf
    lea rdi, [str_1_2]
    xor eax, eax
    call printf
    pop rbp               # Wiederherstellung des Base-Pointers
    ret

print_function_2:
    push rbp              # Sicherung des Base-Pointers
    lea rdi, [str_2_0]
    xor eax, eax
    call printf
    mov esi, [a_1_to_5 + 4 * 4]
    lea rdi, [buffer]
    xor eax, eax
    call printf
    lea rdi, [str_2_2]
    xor eax, eax
    call printf
    pop rbp               # Wiederherstellung des Base-Pointers
    ret

print_function_3:
    push rbp              # Sicherung des Base-Pointers
    lea rdi, [str_3_0]
    xor eax, eax
    call printf
    mov esi, [months + 1 * 4]
    lea rdi, [str_buffer]
    xor eax, eax
    call printf
    lea rdi, [str_3_2]
    xor eax, eax
    call printf
    pop rbp               # Wiederherstellung des Base-Pointers
    ret

print_function_4:
    push rbp              # Sicherung des Base-Pointers
    lea rdi, [str_4_0]
    xor eax, eax
    call printf
    mov esi, [months + 2 * 4]
    lea rdi, [str_buffer]
    xor eax, eax
    call printf
    lea rdi, [str_4_2]
    xor eax, eax
    call printf
    pop rbp               # Wiederherstellung des Base-Pointers
    ret

print_function_5:
    push rbp              # Sicherung des Base-Pointers
    lea rdi, [str_5_0]
    xor eax, eax
    call printf
    mov esi, [a_1_to_5 + 0 * 4]
    lea rdi, [buffer]
    xor eax, eax
    call printf
    lea rdi, [str_5_2]
    xor eax, eax
    call printf
    pop rbp               # Wiederherstellung des Base-Pointers
    ret

print_function_6:
    push rbp              # Sicherung des Base-Pointers
    lea rdi, [str_6_0]
    xor eax, eax
    call printf
    movzx esi, byte ptr [boolean_array + 2]		# Korrektes Laden des Bytes mit Zero-Extension
    lea rdi, [buffer]
    xor eax, eax
    call printf
    lea rdi, [str_6_2]
    xor eax, eax
    call printf
    pop rbp               # Wiederherstellung des Base-Pointers
    ret

print_function_7:
    push rbp              # Sicherung des Base-Pointers
    lea rdi, [str_7_0]
    xor eax, eax
    call printf
    lea rsi, [character] 		# Lade die Adresse des Strings in RSI
    lea rdi, [str_buffer]
    xor eax, eax
    call printf
    pop rbp               # Wiederherstellung des Base-Pointers
    ret

print_function_8:
    push rbp              # Sicherung des Base-Pointers
    lea rdi, [str_8_0]
    xor eax, eax
    call printf
    mov esi, [result1]
    lea rdi, [buffer]
    xor eax, eax
    call printf
    lea rdi, [str_8_2]
    xor eax, eax
    call printf
    pop rbp               # Wiederherstellung des Base-Pointers
    ret

print_function_9:
    push rbp              # Sicherung des Base-Pointers
    lea rdi, [str_9_0]
    xor eax, eax
    call printf
    mov esi, [result2]
    lea rdi, [buffer]
    xor eax, eax
    call printf
    lea rdi, [str_9_2]
    xor eax, eax
    call printf
    pop rbp               # Wiederherstellung des Base-Pointers
    ret

print_function_10:
    push rbp              # Sicherung des Base-Pointers
    lea rdi, [str_10_0]
    xor eax, eax
    call printf
    mov esi, [result3]
    lea rdi, [buffer]
    xor eax, eax
    call printf
    lea rdi, [str_10_2]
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
	call print_function_4
	call print_function_5
	call print_function_6
	call print_function_7
	call print_function_8
	call print_function_9
	call print_function_10
	call exit_program

.section .data
	buffer: .asciz "%d"
	str_buffer: .asciz "%s"
# .integer_array
	a_1_to_5: .long 1, 2, 3, 4, 5
	months_0: .asciz "January"
	months_1: .asciz "February"
	months_2: .asciz "March"
	# .string_array
	months: .long months_0, months_1, months_2
	# .boolean_array
	boolean_array: .byte 1, 0, 0, 1
	character: .asciz "string"
	x: .long 40
	y: .long 40
	f: .long 60
	result1: .long 0
	result2: .long 0
	result3: .long 0
	str_1_0: .asciz "Array a_1_to_5 at index 1:\t"
	str_1_2: .asciz "\n"
	str_2_0: .asciz "Array a_1_to_5 at index 4:\t"
	str_2_2: .asciz "\n"
	str_3_0: .asciz "Array months at index 1:\t"
	str_3_2: .asciz "\n"
	str_4_0: .asciz "Array months at index 2:\t"
	str_4_2: .asciz "\n"
	str_5_0: .asciz "Array a_1_to_5 at index 0:\t"
	str_5_2: .asciz "\n"
	str_6_0: .asciz "Array boolean_array at index 3:\t"
	str_6_2: .asciz "\n"
	str_7_0: .asciz "Variable character have following value:\t"
	str_8_0: .asciz "\nResult 1 value:\t"
	str_8_2: .asciz "\n"
	str_9_0: .asciz "\nResult 2 value:\t"
	str_9_2: .asciz "\n"
	str_10_0: .asciz "\nResult 3 value:\t"
	str_10_2: .asciz "\n"
