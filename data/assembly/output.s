.extern clock
.extern puts
.extern putchar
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

