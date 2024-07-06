
.intel_syntax noprefix
.section .text
.globl _start
.extern printf
.extern exit

print_integer:    push rbp
    push rdi
    push rax
    lea rdi, [buffer]
    mov rax, 0	# Keine Vektorregister verwendet
    call printf
    pop rax
    pop rdi
    pop rbp
    ret

print_boolean:    push rbp
    push rdi
    push rax
    lea rdi, [buffer]
    mov rax, 0	# Keine Vektorregister verwendet
    call printf
    pop rax
    pop rdi
    pop rbp
    ret

print_string:    push rbp
    push rdi
    push rax
    lea rdi, [str_buffer]
    mov rax, 0	# Keine Vektorregister verwendet
    call printf
    pop rax
    pop rdi
    pop rbp
    ret
_start:    push rbp
    mov rbp, rsp
    sub rsp, 16   # Stack auf 16-Byte-Grenze ausrichten
    push rbx
    push r11
    push r12
    push r13
    push r14
    push r15
    push rax
    push rcx
    push rdi


# If Else Statement
if_start_0:
	# RelationalOperation(operator='==')
	# left=Value(variable='x')
	# left=Value(int_value=5)
	mov rax, [x]
	mov rbx, 5
	cmp rax, rbx
	je if_body_0
	jmp else_start_0

if_body_0:

# If Else Statement
if_start_1:
	# RelationalOperation(operator='==')
	# left=Value(variable='y')
	# left=Value(int_value=5)
	mov rax, [y]
	mov rbx, 5
	cmp rax, rbx
	je if_body_1
	jmp else_start_1

if_body_1:
    # Print str_value: x ist 5 und y ist 5.\n
    lea rsi, [str_1_0]
    call print_string

    jmp else_end_1

else_start_1:
    # Print str_value: x ist 5, aber y ist nicht 5.\n
    lea rsi, [str_2_0]
    call print_string


else_end_1:
    jmp else_end_0

else_start_0:

# If Else Statement
if_start_2:
	# Value(variable='boolean_value')
	movzx rax, byte ptr [boolean_value]
	test rax, rax
	jnz if_body_2

OR_TRUE_1_2:
	# RelationalOperation(operator='>')
	# left=Value(array='a_1_to_5', array_index=1)
	# left=Value(int_value=3)
	mov rcx, [a_1_to_5 + 1 * 8]
     mov rax, [rcx]

	mov rbx, 3
	cmp rax, rbx
	jg if_body_2
	jmp else_start_2

if_body_2:
    # Print str_value: x ist nicht 5, aber andere Bedingungen sind erfüllt.\n
    lea rsi, [str_3_0]
    call print_string

    jmp else_end_2

else_start_2:
    # Print str_value: Keine der Bedingungen ist erfüllt.\n
    lea rsi, [str_4_0]
    call print_string


else_end_2:

else_end_0:
    # Print str_value: \n
    lea rsi, [str_5_0]
    call print_string

    mov rax, [a_1_to_5 + 0 * 8]
    mov rsi, [rax]
    call print_integer

    # Print str_value: \n
    lea rsi, [str_5_2]
    call print_string

    # Print str_value: \n
    lea rsi, [str_6_0]
    call print_string

    mov rax, [a_1_to_5 + 1 * 8]
    mov rsi, [rax]
    call print_integer

    # Print str_value: \n
    lea rsi, [str_6_2]
    call print_string

    # Print str_value: \n
    lea rsi, [str_7_0]
    call print_string

    mov rax, [a_1_to_5 + 2 * 8]
    mov rsi, [rax]
    call print_integer

    # Print str_value: \n
    lea rsi, [str_7_2]
    call print_string


# Simple If Statement
if_start_3:
	# RelationalOperation(operator='==')
	# left=Value(array='a_1_to_5', array_index=z)
	# left=Value(int_value=1)
	mov rdx, [z]
 mov rcx, [a_1_to_5 + rdx * 8]
 mov rax, [rcx]

	mov rbx, 1
	cmp rax, rbx
	je if_body_3
	jmp if_end_3

if_body_3:
    # Print str_value: z ist:\t
    lea rsi, [str_8_0]
    call print_string

    # Print variable_value: z
    mov rsi, [z]
    call print_integer

    # Print str_value: \n
    lea rsi, [str_8_2]
    call print_string


if_end_3:


epilog:
    pop rdi
    pop rcx
    pop rax
    pop r15
    pop r14
    pop r13
    pop r12
    pop r11
    pop rbx
    mov rsp, rbp
    pop rbp

exit_program:
    mov rax, 0
    mov rdi, rax
    call exit
    ret


.section .data

	buffer: .asciz "%d"
	str_buffer: .asciz "%s"


	# .Asciz Variables
	str_1_0: .asciz "x ist 5 und y ist 5.\n"
	str_2_0: .asciz "x ist 5, aber y ist nicht 5.\n"
	str_3_0: .asciz "x ist nicht 5, aber andere Bedingungen sind erfüllt.\n"
	str_4_0: .asciz "Keine der Bedingungen ist erfüllt.\n"
	str_5_0: .asciz "\n"
	str_5_2: .asciz "\n"
	str_6_0: .asciz "\n"
	str_6_2: .asciz "\n"
	str_7_0: .asciz "\n"
	str_7_2: .asciz "\n"
	str_8_0: .asciz "z ist:\t"
	str_8_2: .asciz "\n"

	# .Quad Variables
	x: .quad 3
	y: .quad 5
	z: .quad 3
	valuea_1_to_5_1: .quad 5
	valuea_1_to_5_3: .quad 3
	valuea_1_to_5_4: .quad 2
	valuea_1_to_5_5: .quad 1
	# .integer_array
	a_1_to_5: .quad valuea_1_to_5_1, z, valuea_1_to_5_3, valuea_1_to_5_4, valuea_1_to_5_5

	# .Byte Variables
	boolean_value: .byte 0
