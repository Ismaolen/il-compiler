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

.globl print7
print7:
    # Prolog für Stack Frame Setup
    push rbp
    mov rbp, rsp
    sub rsp, 32

    movzx BYTE PTR [rbp-1], rdi  # Move data from rdi to toPrint
    # Print str_value: %c
    lea rdi, [str_1_0]
    movzx rsi, BYTE PTR [rbp-1]  # Load data from toPrint into rsi
    mov rax, 0		# Keine Vektorregister verwendet
    call printf

    mov rsp, rbp
    pop rbp
    ret

.globl print6
print6:
    # Prolog für Stack Frame Setup
    push rbp
    mov rbp, rsp
    sub rsp, 32

    movzx BYTE PTR [rbp-1], rdi  # Move data from rdi to toPrint
    # Print str_value: %c
    lea rdi, [str_2_0]
    movzx rsi, BYTE PTR [rbp-1]  # Load data from toPrint into rsi
    mov rax, 0		# Keine Vektorregister verwendet
    call printf

    # Assign char: o to continue6
    mov BYTE PTR [rbp-2], 111 	# Assign char: o to continue6

    # Assign values to function parameters:
    # Assign function parameter: 0 [rbp-2] to rdi
    mov rdi, [rbp-2]
    call print7
    mov rsp, rbp
    pop rbp
    ret

.globl print5
print5:
    # Prolog für Stack Frame Setup
    push rbp
    mov rbp, rsp
    sub rsp, 32

    movzx BYTE PTR [rbp-1], rdi  # Move data from rdi to toPrint
    # Print str_value: %c
    lea rdi, [str_3_0]
    movzx rsi, BYTE PTR [rbp-1]  # Load data from toPrint into rsi
    mov rax, 0		# Keine Vektorregister verwendet
    call printf

    # Assign char: w to continue5
    mov BYTE PTR [rbp-2], 119 	# Assign char: w to continue5

    # Assign values to function parameters:
    # Assign function parameter: 0 [rbp-2] to rdi
    mov rdi, [rbp-2]
    call print6
    mov rsp, rbp
    pop rbp
    ret

.globl print4
print4:
    # Prolog für Stack Frame Setup
    push rbp
    mov rbp, rsp
    sub rsp, 32

    movzx BYTE PTR [rbp-1], rdi  # Move data from rdi to toPrint
    # Print str_value: %c
    lea rdi, [str_4_0]
    movzx rsi, BYTE PTR [rbp-1]  # Load data from toPrint into rsi
    mov rax, 0		# Keine Vektorregister verwendet
    call printf

    # Assign char: T to continue4
    mov BYTE PTR [rbp-2], 84 	# Assign char: T to continue4

    # Assign values to function parameters:
    # Assign function parameter: 0 [rbp-2] to rdi
    mov rdi, [rbp-2]
    call print5
    mov rsp, rbp
    pop rbp
    ret

.globl print3
print3:
    # Prolog für Stack Frame Setup
    push rbp
    mov rbp, rsp
    sub rsp, 32

    movzx BYTE PTR [rbp-1], rdi  # Move data from rdi to toPrint
    # Print str_value: %c
    lea rdi, [str_5_0]
    movzx rsi, BYTE PTR [rbp-1]  # Load data from toPrint into rsi
    mov rax, 0		# Keine Vektorregister verwendet
    call printf

    # Assign char: r to continue3
    mov BYTE PTR [rbp-2], 114 	# Assign char: r to continue3

    # Assign values to function parameters:
    # Assign function parameter: 0 [rbp-2] to rdi
    mov rdi, [rbp-2]
    call print4
    mov rsp, rbp
    pop rbp
    ret

.globl print2
print2:
    # Prolog für Stack Frame Setup
    push rbp
    mov rbp, rsp
    sub rsp, 32

    movzx BYTE PTR [rbp-1], rdi  # Move data from rdi to toPrint
    # Print str_value: %c
    lea rdi, [str_6_0]
    movzx rsi, BYTE PTR [rbp-1]  # Load data from toPrint into rsi
    mov rax, 0		# Keine Vektorregister verwendet
    call printf

    # Assign char: u to continue2
    mov BYTE PTR [rbp-2], 117 	# Assign char: u to continue2

    # Assign values to function parameters:
    # Assign function parameter: 0 [rbp-2] to rdi
    mov rdi, [rbp-2]
    call print3
    mov rsp, rbp
    pop rbp
    ret

.globl print1
print1:
    # Prolog für Stack Frame Setup
    push rbp
    mov rbp, rsp
    sub rsp, 32

    movzx BYTE PTR [rbp-1], rdi  # Move data from rdi to toPrint
    # Print str_value: %c
    lea rdi, [str_7_0]
    movzx rsi, BYTE PTR [rbp-1]  # Load data from toPrint into rsi
    mov rax, 0		# Keine Vektorregister verwendet
    call printf

    # Assign char: o to continue
    mov BYTE PTR [rbp-2], 111 	# Assign char: o to continue

    # Assign values to function parameters:
    # Assign function parameter: 0 [rbp-2] to rdi
    mov rdi, [rbp-2]
    call print2
    mov rsp, rbp
    pop rbp
    ret

.globl main
main:
    # Prolog für Stack Frame Setup
    push rbp
    mov rbp, rsp
    sub rsp, 64

    # Assign char: F to beginning
    mov BYTE PTR [rbp-1], 70 	# Assign char: F to beginning

    # Assign values to function parameters:
    # Assign function parameter: 0 [rbp-1] to rdi
    mov rdi, [rbp-1]
    call print1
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
	str_1_0: .string "%c"
	str_2_0: .string "%c"
	str_3_0: .string "%c"
	str_4_0: .string "%c"
	str_5_0: .string "%c"
	str_6_0: .string "%c"
	str_7_0: .string "%c"
