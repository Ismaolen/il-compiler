.extern printf
.extern exit

.intel_syntax noprefix
.section .text

print_integer:
    push rbp
    push rdi
    push rax
    lea rdi, [buffer]
    mov rax, 0	# Keine Vektorregister verwendet
    call printf
    pop rax
    pop rdi
    pop rbp
    ret

print_boolean:
    push rbp
    push rdi
    push rax
    lea rdi, [buffer]
    mov rax, 0	# Keine Vektorregister verwendet
    call printf
    pop rax
    pop rdi
    pop rbp
    ret

print_string:
    push rbp
    push rdi
    push rax
    lea rdi, [str_buffer]
    mov rax, 0	# Keine Vektorregister verwendet
    call printf
    pop rax
    pop rdi
    pop rbp
    ret

.globl print_specific_num
print_specific_num:
    # Prolog für Stack Frame Setup
    push rbp
    mov rbp, rsp
    sub rsp, 32

    # Assign integer: 1 to x: [rbp-8]
    mov DWORD PTR [rbp-8], 1

    # Assign integer: 5 to y: [rbp-16]
    mov DWORD PTR [rbp-16], 5

    #Berechnung des Ausdrucks
    mov rax, [rbp-16]
    push rax
    mov rax, [rbp-8]
    mov rcx, rax
    pop rax
    add rax, rcx
    mov QWORD PTR [rbp-24], rax  # Move data from rax to z
    # Assign char: f to fy
    mov BYTE PTR [rbp-25], 102 	# Assign char: f to fy

    movzx rax, BYTE PTR [rbp-25]  # Lädt ein Byte
    mov BYTE PTR [rbp-26], al     # Speichert ein Byte
    # Print str_value: Variable char: fy = %c\n
    lea rdi, [str_1_0]
    movzx rsi, BYTE PTR [rbp-25]  # Load data from fy into rsi
    mov rax, 0		# Keine Vektorregister verwendet
    call printf

    # Print str_value: Variable char: fd = %c\n
    lea rdi, [str_2_0]
    movzx rsi, BYTE PTR [rbp-26]  # Load data from fd into rsi
    mov rax, 0		# Keine Vektorregister verwendet
    call printf

    mov rdi, [rbp-24]
    mov rdi, [rbp-24]
    mov rsp, rbp
    pop rbp
    ret

.globl print_specific_num1
print_specific_num1:
    # Prolog für Stack Frame Setup
    push rbp
    mov rbp, rsp
    sub rsp, 32

    mov QWORD PTR [rbp-8], rdi  # Move data from rdi to z
    # Print str_value: Variable char: z = %d\n
    lea rdi, [str_3_0]
    mov rsi, QWORD PTR [rbp-8]  # Load data from z into rsi
    mov rax, 0		# Keine Vektorregister verwendet
    call printf

    mov rsp, rbp
    pop rbp
    ret

.globl print_specific_num2
print_specific_num2:
    # Prolog für Stack Frame Setup
    push rbp
    mov rbp, rsp
    sub rsp, 32

    mov QWORD PTR [rbp-8], rdi  # Move data from rdi to x
    mov QWORD PTR [rbp-16], rsi  # Move data from rsi to y
    #Berechnung des Ausdrucks
    mov rax, [rbp-16]
    push rax
    mov rax, [rbp-8]
    mov rbx, rax
    pop rax
    imul rax, rbx
    mov QWORD PTR [rbp-24], rax  # Move data from rax to zz
    mov rdi, [rbp-24]
    mov rdi, [rbp-24]
    mov rsp, rbp
    pop rbp
    ret

.globl main
main:
    # Prolog für Stack Frame Setup
    push rbp
    mov rbp, rsp
    sub rsp, 64

    # Assign integer: 2 to x: [rbp-8]
    mov DWORD PTR [rbp-8], 2

    # Assign integer: 9 to y: [rbp-16]
    mov DWORD PTR [rbp-16], 9

    # Assign values to function parameters:
    # Assign function parameter: 0 [rbp-8] to rdi
    mov rdi, [rbp-8]
    # Assign function parameter: 1 [rbp-16] to rsi
    mov rsi, [rbp-16]
    call print_specific_num2

    # Assign values from function parameter:
    mov QWORD PTR [rbp-24], rdi  # Move data from rdi to zz
    # Print str_value: zz = x + y = %d\n
    lea rdi, [str_4_0]
    mov rsi, QWORD PTR [rbp-24]  # Load data from zz into rsi
    mov rax, 0		# Keine Vektorregister verwendet
    call printf

    # Assign values to function parameters:
    # Assign function parameter: 0 [rbp-24] to rdi
    mov rdi, [rbp-24]
    call print_specific_num1
    call print_specific_num
    mov rdi, 0
    mov rsp, rbp
    pop rbp
    ret

.globl _start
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

	# main function
	call main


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
	str_1_0: .string "Variable char: fy = %c\n"
	str_2_0: .string "Variable char: fd = %c\n"
	str_3_0: .string "Variable char: z = %d\n"
	str_4_0: .string "zz = x + y = %d\n"
