.intel_syntax noprefix

.section .text
.globl _start
.extern printf
.extern exit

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
    lea rsi, [hello_world_str]		# Lade die Adresse des Strings in RSI
    lea rdi, [str_buffer]
    xor eax, eax
    call printf
    lea rdi, [str_7_2]
    xor eax, eax
    call printf
    pop rbp               # Wiederherstellung des Base-Pointers
    ret

print_function_8:
    push rbp              # Sicherung des Base-Pointers
    lea rdi, [str_8_0]
    xor eax, eax
    call printf
    lea rsi, [character]		# Lade die Adresse des Strings in RSI
    lea rdi, [str_buffer]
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
    movzx esi, byte ptr [boolean_value1]		# Lade die Adresse des Strings in RSI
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
    movzx esi, byte ptr [boolean_value2]		# Lade die Adresse des Strings in RSI
    lea rdi, [buffer]
    xor eax, eax
    call printf
    lea rdi, [str_10_2]
    xor eax, eax
    call printf
    pop rbp               # Wiederherstellung des Base-Pointers
    ret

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

print_function_11:
    push rbp              # Sicherung des Base-Pointers
    lea rdi, [str_11_0]
    xor eax, eax
    call printf
    mov esi, [result1]
    lea rdi, [buffer]
    xor eax, eax
    call printf
    lea rdi, [str_11_2]
    xor eax, eax
    call printf
    pop rbp               # Wiederherstellung des Base-Pointers
    ret

print_function_12:
    push rbp              # Sicherung des Base-Pointers
    lea rdi, [str_12_0]
    xor eax, eax
    call printf
    mov esi, [result2]
    lea rdi, [buffer]
    xor eax, eax
    call printf
    lea rdi, [str_12_2]
    xor eax, eax
    call printf
    pop rbp               # Wiederherstellung des Base-Pointers
    ret

print_function_13:
    push rbp              # Sicherung des Base-Pointers
    lea rdi, [str_13_0]
    xor eax, eax
    call printf
    mov esi, [result3]
    lea rdi, [buffer]
    xor eax, eax
    call printf
    lea rdi, [str_13_2]
    xor eax, eax
    call printf
    pop rbp               # Wiederherstellung des Base-Pointers
    ret

print_function_14:
    push rbp              # Sicherung des Base-Pointers
    lea rdi, [str_14_0]
    xor eax, eax
    call printf
    mov esi, [result1]
    lea rdi, [buffer]
    xor eax, eax
    call printf
    lea rdi, [str_14_2]
    xor eax, eax
    call printf
    pop rbp               # Wiederherstellung des Base-Pointers
    ret

print_function_15:
    push rbp              # Sicherung des Base-Pointers
    lea rdi, [str_15_0]
    xor eax, eax
    call printf
    mov esi, [result2]
    lea rdi, [buffer]
    xor eax, eax
    call printf
    lea rdi, [str_15_2]
    xor eax, eax
    call printf
    pop rbp               # Wiederherstellung des Base-Pointers
    ret

print_function_16:
    push rbp              # Sicherung des Base-Pointers
    lea rdi, [str_16_0]
    xor eax, eax
    call printf
    mov esi, [result3]
    lea rdi, [buffer]
    xor eax, eax
    call printf
    lea rdi, [str_16_2]
    xor eax, eax
    call printf
    pop rbp               # Wiederherstellung des Base-Pointers
    ret

result4_calc:
    mov eax, [y]
    push rax
    mov eax, [f]
    mov ecx, eax
    pop rax
    add eax, ecx
    mov [result4], eax
    ret

print_function_17:
    push rbp              # Sicherung des Base-Pointers
    lea rdi, [str_17_0]
    xor eax, eax
    call printf
    mov esi, [result4]
    lea rdi, [buffer]
    xor eax, eax
    call printf
    lea rdi, [str_17_2]
    xor eax, eax
    call printf
    pop rbp               # Wiederherstellung des Base-Pointers
    ret

single_value_assignment_1:
    mov eax, 10
    mov [result4], eax
    ret

print_function_18:
    push rbp              # Sicherung des Base-Pointers
    lea rdi, [str_18_0]
    xor eax, eax
    call printf
    mov esi, [result4]
    lea rdi, [buffer]
    xor eax, eax
    call printf
    lea rdi, [str_18_2]
    xor eax, eax
    call printf
    pop rbp               # Wiederherstellung des Base-Pointers
    ret

print_function_19:
    push rbp              # Sicherung des Base-Pointers
    lea rdi, [str_19_0]
    xor eax, eax
    call printf
    mov esi, [result5]
    lea rdi, [buffer]
    xor eax, eax
    call printf
    lea rdi, [str_19_2]
    xor eax, eax
    call printf
    pop rbp               # Wiederherstellung des Base-Pointers
    ret

single_value_assignment_2:
    lea rsi, [str_assign_19]
    lea rdi, [hello_world_str]
    call strcpy
    ret

print_function_20:
    push rbp              # Sicherung des Base-Pointers
    lea rdi, [str_20_0]
    xor eax, eax
    call printf
    lea rsi, [hello_world_str]		# Lade die Adresse des Strings in RSI
    lea rdi, [str_buffer]
    xor eax, eax
    call printf
    lea rdi, [str_20_2]
    xor eax, eax
    call printf
    pop rbp               # Wiederherstellung des Base-Pointers
    ret

single_value_assignment_3:
    mov eax, 'B'
    mov [character], eax
    ret

print_function_21:
    push rbp              # Sicherung des Base-Pointers
    lea rdi, [str_21_0]
    xor eax, eax
    call printf
    lea rsi, [character]		# Lade die Adresse des Strings in RSI
    lea rdi, [str_buffer]
    xor eax, eax
    call printf
    lea rdi, [str_21_2]
    xor eax, eax
    call printf
    pop rbp               # Wiederherstellung des Base-Pointers
    ret

single_value_assignment_4:
    mov eax, 0
    mov [boolean_value1], eax
    ret

print_function_22:
    push rbp              # Sicherung des Base-Pointers
    lea rdi, [str_22_0]
    xor eax, eax
    call printf
    movzx esi, byte ptr [boolean_value1]		# Lade die Adresse des Strings in RSI
    lea rdi, [buffer]
    xor eax, eax
    call printf
    lea rdi, [str_22_2]
    xor eax, eax
    call printf
    pop rbp               # Wiederherstellung des Base-Pointers
    ret

result1_arithmetic_assignment_1:
    mov eax, [y]
    push rax
    mov eax, [x]
    mov ecx, eax
    pop rax
    add eax, ecx
    push rax
    mov eax, [x]
    mov ecx, eax
    pop rax
    add eax, ecx
    push rax
    mov eax, [y]
    mov ecx, eax
    pop rax
    add eax, ecx
    push rax
    mov eax, [x]
    push rax
    mov eax, [y]
    mov ebx, eax
    pop rax
    cdq
    idiv ebx
    push rax
    mov eax, 4
    mov ebx, eax
    pop rax
    imul eax, ebx
    mov ecx, eax
    pop rax
    add eax, ecx
    mov [result1], eax
    ret

print_function_23:
    push rbp              # Sicherung des Base-Pointers
    lea rdi, [str_23_0]
    xor eax, eax
    call printf
    mov esi, [result1]
    lea rdi, [buffer]
    xor eax, eax
    call printf
    lea rdi, [str_23_2]
    xor eax, eax
    call printf
    pop rbp               # Wiederherstellung des Base-Pointers
    ret

result1_arithmetic_assignment_2:
    mov eax, [y]
    push rax
    mov eax, [x]
    mov ecx, eax
    pop rax
    add eax, ecx
    push rax
    mov eax, [x]
    mov ecx, eax
    pop rax
    add eax, ecx
    push rax
    mov eax, [y]
    mov ecx, eax
    pop rax
    add eax, ecx
    push rax
    mov eax, [x]
    push rax
    mov eax, [y]
    mov ebx, eax
    pop rax
    cdq
    idiv ebx
    mov ecx, eax
    pop rax
    add eax, ecx
    push rax
    mov eax, 4
    mov ecx, eax
    pop rax
    sub eax, ecx
    mov [result1], eax
    ret

print_function_24:
    push rbp              # Sicherung des Base-Pointers
    lea rdi, [str_24_0]
    xor eax, eax
    call printf
    mov esi, [result1]
    lea rdi, [buffer]
    xor eax, eax
    call printf
    lea rdi, [str_24_2]
    xor eax, eax
    call printf
    pop rbp               # Wiederherstellung des Base-Pointers
    ret

if_statement_1:
    mov eax, [y]
    cmp eax, [x]
    jne else_1
    jmp end_if_1

else_1:
    ret

end_if_1:
    push rbp
    call print_function_14
    call print_function_15
    call print_function_16
    call result4_calc
    call print_function_17
    call single_value_assignment_1
    call print_function_18
    call print_function_19
    call single_value_assignment_2
    call print_function_20
    call single_value_assignment_3
    call print_function_21
    call single_value_assignment_4
    call print_function_22
    call result1_arithmetic_assignment_1
    call print_function_23
    call result1_arithmetic_assignment_2
    call print_function_24
    pop rbp
    ret

exit_program:
    mov eax, 0
    mov edi, eax          # Kopiere eax nach edi für den Exit-Codes
    call exit

_start:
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
	call result1_calc
	call result2_calc
	call result3_calc
	call print_function_11
	call print_function_12
	call print_function_13
	call if_statement_1
	call exit_program

.section .data
	buffer: .asciz "%d"
	str_buffer: .asciz "%s"
# .integer_array
	a_1_to_5: .long 1, 2, 3, 4, 5
	str_1_0: .asciz "Array a_1_to_5 at index 1:\t"
	str_1_2: .asciz "\n"
	str_2_0: .asciz "Array a_1_to_5 at index 4:\t"
	str_2_2: .asciz "\n"
	months_0: .asciz "January"
	months_1: .asciz "February"
	months_2: .asciz "March"
	# .string_array
	months: .long months_0, months_1, months_2
	str_3_0: .asciz "Array months at index 1:\t"
	str_3_2: .asciz "\n"
	str_4_0: .asciz "Array months at index 2:\t"
	str_4_2: .asciz "\n"
	str_5_0: .asciz "Array a_1_to_5 at index 0:\t"
	str_5_2: .asciz "\n"
	# .boolean_array
	boolean_array: .byte 1, 0, 0, 1
	str_6_0: .asciz "Array boolean_array at index 3:\t"
	str_6_2: .asciz "\n"
	hello_world_str: .asciz "Hello World"
	str_7_0: .asciz "Variable string have following value:\t"
	str_7_2: .asciz "\n"
	character: .asciz "A"		# Character gefolgt von einem Null-Byte, korrekt als null-terminierter String
	str_8_0: .asciz "\nVariable character have following value:\t"
	str_8_2: .asciz "\n"
	boolean_value1: .byte 1
	str_9_0: .asciz "\nVariable boolean_value have following value:\t"
	str_9_2: .asciz "\n"
	boolean_value2: .byte 0
	str_10_0: .asciz "\nVariable boolean_value have following value:\t"
	str_10_2: .asciz "\n"
	x: .long 40
	y: .long 40
	f: .long 60
	result1: .long 0
	result2: .long 0
	result3: .long 0
	str_11_0: .asciz "\nResult 1 value:\t"
	str_11_2: .asciz "\n"
	str_12_0: .asciz "\nResult 2 value:\t"
	str_12_2: .asciz "\n"
	str_13_0: .asciz "\nResult 3 value:\t"
	str_13_2: .asciz "\n"
	str_14_0: .asciz "Value of Result 1 in if statement is:\t\t\t"
	str_14_2: .asciz "\n"
	str_15_0: .asciz "Value of Result 2 in if statement is:\t\t\t"
	str_15_2: .asciz "\n"
	str_16_0: .asciz "Value of Result 3 in if statement is:\t\t\t"
	str_16_2: .asciz "\n"
	result4: .long 0
	str_17_0: .asciz "Value of Result_4 declared in if statement is:\t"
	str_17_2: .asciz "\n"
	str_18_0: .asciz "value of Result_4 set in the if statement is:\t"
	str_18_2: .asciz "\n"
	result5: .long 60
	str_19_0: .asciz "Value of Result_5 declared in if statement is:\t"
	str_19_2: .asciz "\n"
	str_assign_19: .asciz "Hello World in if-statement"
	str_20_0: .asciz "Value of hello_world_str set in if statement is:\t"
	str_20_2: .asciz "\n"
	str_21_0: .asciz "Value of character set in if statement is:\t"
	str_21_2: .asciz "\n"
	str_22_0: .asciz "Value of boolean_value1 set in if statement is:\t"
	str_22_2: .asciz "\n"
	str_23_0: .asciz "Value of result1 set in if statement is:\t"
	str_23_2: .asciz "\n"
	str_24_0: .asciz "Value of result1 set in if statement is:\t"
	str_24_2: .asciz "\n"
