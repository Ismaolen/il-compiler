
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

    # Print str_value: \n--------------------------------------------------------\n
    lea rsi, [str_1_0]
    call print_string

    # Print str_value: Test 1: Grundlegende Inkrementierung\n
    lea rsi, [str_2_0]
    call print_string


# While-Loop Statement
while_start_0:
	# RelationalOperation(operator='<')
	# left=Value(variable='x1')
	# left=Value(int_value=50)
	mov rax, [x1]
	mov rbx, 50
	cmp rax, rbx
	jl while_body_0
	jmp while_end_0

while_body_0:
    # Print str_value: \tGehe aus While raus erst wenn x1==50 ist aktuelle x1-wert:\t
    lea rsi, [str_3_0]
    call print_string

    # Print variable_value: x1
    mov rsi, [x1]
    call print_integer

    # Print str_value: \n
    lea rsi, [str_3_2]
    call print_string

    mov rax, [x1]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [x1], rax
	jmp while_start_0

while_end_0:
    # Print str_value: \n--------------------------------------------------------\n
    lea rsi, [str_4_0]
    call print_string

    # Print str_value: \n--------------------------------------------------------\n
    lea rsi, [str_5_0]
    call print_string

    # Print str_value: \nTest 2: Überprüfung von Randbedingungen\n
    lea rsi, [str_6_0]
    call print_string


# While-Loop Statement
while_start_1:
	# RelationalOperation(operator='<')
	# left=Value(variable='x2')
	# left=Value(int_value=50)
	mov rax, [x2]
	mov rbx, 50
	cmp rax, rbx
	jl while_body_1
	jmp while_end_1

while_body_1:
    # Print str_value: \tDiese Zeile sollte nicht ausgegeben werden, da x2 bereits 50 ist.\n
    lea rsi, [str_7_0]
    call print_string

	jmp while_start_1

while_end_1:
    # Print str_value: \n--------------------------------------------------------\n
    lea rsi, [str_8_0]
    call print_string

    # Print str_value: \n--------------------------------------------------------\n
    lea rsi, [str_9_0]
    call print_string

    # Print str_value: \nTest 3: Dekrementierung\n
    lea rsi, [str_10_0]
    call print_string


# While-Loop Statement
while_start_2:
	# RelationalOperation(operator='>')
	# left=Value(variable='x3')
	# left=Value(int_value=50)
	mov rax, [x3]
	mov rbx, 50
	cmp rax, rbx
	jg while_body_2
	jmp while_end_2

while_body_2:
    # Print str_value: \tZähle runter bis 50, aktueller Wert von x3:\t
    lea rsi, [str_11_0]
    call print_string

    # Print variable_value: x3
    mov rsi, [x3]
    call print_integer

    # Print str_value: \n
    lea rsi, [str_11_2]
    call print_string

    mov rax, [x3]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    sub rax, rcx
    mov [x3], rax
	jmp while_start_2

while_end_2:
    # Print str_value: \n--------------------------------------------------------\n
    lea rsi, [str_12_0]
    call print_string

    # Print str_value: \n--------------------------------------------------------\n
    lea rsi, [str_13_0]
    call print_string

    # Print str_value: \nTest 4: Komplexe Bedingungen\n
    lea rsi, [str_14_0]
    call print_string


# While-Loop Statement
while_start_3:
	# RelationalOperation(operator='<')
	# left=Value(variable='x4')
	# left=Value(int_value=50)
	mov rax, [x4]
	mov rbx, 50
	cmp rax, rbx
	jg while_end_3

	# RelationalOperation(operator='>')
	# left=Value(variable='y4')
	# left=Value(int_value=0)
	mov rax, [y4]
	mov rbx, 0
	cmp rax, rbx
	jg while_body_3
	jmp while_end_3

while_body_3:
    # Print str_value: \tx4 < 50 und y4 > 0, aktuelle Werte x4:\t
    lea rsi, [str_15_0]
    call print_string

    # Print variable_value: x4
    mov rsi, [x4]
    call print_integer

    # Print str_value:  y4:\t
    lea rsi, [str_15_2]
    call print_string

    # Print variable_value: y4
    mov rsi, [y4]
    call print_integer

    # Print str_value: \n
    lea rsi, [str_15_4]
    call print_string

    mov rax, [x4]
    push rax
    mov rax, 5
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [x4], rax
    mov rax, [y4]
    push rax
    mov rax, 10
    mov rcx, rax
    pop rax
    sub rax, rcx
    mov [y4], rax
	jmp while_start_3

while_end_3:
    # Print str_value: \n--------------------------------------------------------\n
    lea rsi, [str_16_0]
    call print_string

    # Print str_value: \n--------------------------------------------------------\n
    lea rsi, [str_17_0]
    call print_string

    # Print str_value: \nTest 5: Durchlaufen eines Arrays\n
    lea rsi, [str_18_0]
    call print_string


# While-Loop Statement
while_start_4:
	# RelationalOperation(operator='<')
	# left=Value(variable='index5')
	# left=Value(int_value=5)
	mov rax, [index5]
	mov rbx, 5
	cmp rax, rbx
	jl while_body_4
	jmp while_end_4

while_body_4:
    # Print str_value: \tElement bei Index 
    lea rsi, [str_19_0]
    call print_string

    # Print variable_value: index5
    mov rsi, [index5]
    call print_integer

    # Print str_value:  ist 
    lea rsi, [str_19_2]
    call print_string

    mov rdx, [index5]
    mov rcx, [a_1_to_5 + rdx * 8]
    mov rsi, [rcx]
    call print_integer

    # Print str_value: \n
    lea rsi, [str_19_4]
    call print_string

    mov rax, [index5]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [index5], rax
	jmp while_start_4

while_end_4:
    # Print str_value: \n--------------------------------------------------------\n
    lea rsi, [str_20_0]
    call print_string

    # Print str_value: \n--------------------------------------------------------\n
    lea rsi, [str_21_0]
    call print_string

    # Print str_value: \nTest 6: Summe der Elemente in einem Array\n
    lea rsi, [str_22_0]
    call print_string


# While-Loop Statement
while_start_5:
	# RelationalOperation(operator='<')
	# left=Value(variable='index6')
	# left=Value(int_value=5)
	mov rax, [index6]
	mov rbx, 5
	cmp rax, rbx
	jl while_body_5
	jmp while_end_5

while_body_5:
    mov rax, [sum6]
    push rax
    mov rdx, [index6]
    mov r11, [a_1_to_6 + rdx * 8]
    mov rax, [r11]
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [sum6], rax
    mov rax, [index6]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [index6], rax
	jmp while_start_5

while_end_5:
    # Print str_value: \tSumme der Elemente: 
    lea rsi, [str_23_0]
    call print_string

    # Print variable_value: sum6
    mov rsi, [sum6]
    call print_integer

    # Print str_value: \n
    lea rsi, [str_23_2]
    call print_string

    # Print str_value: \n--------------------------------------------------------\n
    lea rsi, [str_24_0]
    call print_string

    # Print str_value: \n--------------------------------------------------------\n
    lea rsi, [str_25_0]
    call print_string

    # Print str_value: \nTest 7: Kombinierte Bedingungen\n
    lea rsi, [str_26_0]
    call print_string


# While-Loop Statement
while_start_6:
	# RelationalOperation(operator='<')
	# left=Value(variable='x7')
	# left=Value(int_value=50)
	mov rax, [x7]
	mov rbx, 50
	cmp rax, rbx
	jg while_end_6

	# RelationalOperation(operator='<')
	# left=Value(array='a_1_to_7', array_index=index7)
	# left=Value(int_value=40)
	mov rdx, [index7]
	    mov rcx, [a_1_to_7 + rdx * 8]
	    mov rax, [rcx]

	mov rbx, 40
	cmp rax, rbx
	jl while_body_6
	jmp while_end_6

while_body_6:
    # Print str_value: \tx7: 
    lea rsi, [str_27_0]
    call print_string

    # Print variable_value: x7
    mov rsi, [x7]
    call print_integer

    # Print str_value: , Element: 
    lea rsi, [str_27_2]
    call print_string

    mov rdx, [index7]
    mov rcx, [a_1_to_7 + rdx * 8]
    mov rsi, [rcx]
    call print_integer

    # Print str_value: \n
    lea rsi, [str_27_4]
    call print_string

    mov rax, [x7]
    push rax
    mov rax, 10
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [x7], rax
    mov rax, [index7]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [index7], rax
	jmp while_start_6

while_end_6:
    # Print str_value: \n--------------------------------------------------------\n
    lea rsi, [str_28_0]
    call print_string

    # Print str_value: \n--------------------------------------------------------\n
    lea rsi, [str_29_0]
    call print_string

    # Print str_value: \nTest 7: Kombinierte Bedingungen\n
    lea rsi, [str_30_0]
    call print_string


# While-Loop Statement
while_start_7:
	# RelationalOperation(operator='<')
	# left=Value(variable='x8')
	# left=Value(int_value=5)
	mov rax, [x8]
	mov rbx, 5
	cmp rax, rbx
	jl while_body_7
	jmp while_end_7

while_body_7:
    mov rdx, [x8]
    mov r11, [a_1_to_8 + rdx * 8]
    mov rax, [r11]
    push rax
    mov rax, 100
    mov rcx, rax
    pop rax
    add rax, rcx
    mov rdx, [x8]
    mov r11, [a_1_to_8 + rdx * 8]
    mov [r11], rax
    # Print str_value: \tAktualisiertes Element bei Index 
    lea rsi, [str_31_0]
    call print_string

    # Print variable_value: x8
    mov rsi, [x8]
    call print_integer

    # Print str_value:  ist 
    lea rsi, [str_31_2]
    call print_string

    mov rdx, [x8]
    mov rcx, [a_1_to_8 + rdx * 8]
    mov rsi, [rcx]
    call print_integer

    # Print str_value: \n
    lea rsi, [str_31_4]
    call print_string

    mov rax, [x8]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [x8], rax
	jmp while_start_7

while_end_7:
    mov rax, [x8]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    sub rax, rcx
    mov [x8], rax
    mov rdx, [x8]
    mov r11, [a_1_to_8 + rdx * 8]
    mov rax, [r11]
    push rax
    mov rax, 100
    mov rcx, rax
    pop rax
    add rax, rcx
    mov r11, [a_1_to_8 + 0 * 8]
    mov [r11], rax
    # Print str_value: \tAktualisiertes Element bei Index 
    lea rsi, [str_32_0]
    call print_string

    # Print variable_value: x8
    mov rsi, [x8]
    call print_integer

    # Print str_value:  ist 
    lea rsi, [str_32_2]
    call print_string

    mov rax, [a_1_to_8 + 0 * 8]
    mov rsi, [rax]
    call print_integer

    # Print str_value: \n
    lea rsi, [str_32_4]
    call print_string

    # Print str_value: \n--------------------------------------------------------\n
    lea rsi, [str_33_0]
    call print_string

    # Print str_value: \n--------------------------------------------------------\n
    lea rsi, [str_34_0]
    call print_string

    # Print str_value: \nTest 9: Einfaches If-Else-Statement\n
    lea rsi, [str_35_0]
    call print_string


# If Else Statement
if_start_0:
	# RelationalOperation(operator='>')
	# left=Value(variable='x9')
	# left=Value(int_value=5)
	mov rax, [x9]
	mov rbx, 5
	cmp rax, rbx
	jg if_body_0
	jmp else_start_0

if_body_0:
    # Print str_value: \tx9 ist größer als 5.\n
    lea rsi, [str_36_0]
    call print_string

    jmp else_end_0

else_start_0:
    # Print str_value: \tx9 ist nicht größer als 5.\n
    lea rsi, [str_37_0]
    call print_string


else_end_0:
    # Print str_value: \n--------------------------------------------------------\n
    lea rsi, [str_38_0]
    call print_string

    # Print str_value: \n--------------------------------------------------------\n
    lea rsi, [str_39_0]
    call print_string

    # Print str_value: \nTest 11: Verschachtelte If-Else mit Array-Iteration\n
    lea rsi, [str_40_0]
    call print_string


# Simple If Statement
if_start_1:
	# RelationalOperation(operator='==')
	# left=ArithmeticOperation(left=ArithmeticOperation(left=Value(int_value=22), operator='%', right=Value(int_value=20)), operator='-', right=ArithmeticOperation(left=Value(int_value=1), operator='+', right=Value(int_value=1)))
	# left=ArithmeticOperation(left=Value(int_value=22), operator='%', right=Value(int_value=20))
	# left=Value(int_value=22)
	mov rax, 22
	push rax  # Save left result on stack
	# right=Value(int_value=20)
	mov rax, 20
	mov rbx, rax  # Move right result into rbx
	pop rax  # Restore left result into rax
	# (operator='%')
	cqo  # Sign-extend rax into rdx:rax for division
	idiv rbx  # Divide rax by rbx
	mov rax, rdx  # Move remainder from rdx to rax
	push rax  # Save left result on stack
	# right=ArithmeticOperation(left=Value(int_value=1), operator='+', right=Value(int_value=1))
	# left=Value(int_value=1)
	mov rax, 1
	push rax  # Save left result on stack
	# right=Value(int_value=1)
	mov rax, 1
	mov rbx, rax  # Move right result into rbx
	pop rax  # Restore left result into rax
	# (operator='+')
	add rax, rbx  # Add right to left
	mov rbx, rax  # Move right result into rbx
	pop rax  # Restore left result into rax
	# (operator='-')
	sub rax, rbx  # Subtract right from left
	# right=Value(int_value=0)
	mov rbx, 0
	cmp rax, rbx
	je if_body_1
	jmp if_end_1

if_body_1:
    # Print str_value: \tElement 
    lea rsi, [str_41_0]
    call print_string

    # Print variable_value: x11
    mov rsi, [x11]
    call print_integer

    # Print str_value:  ist durch 20 teilbar.\n
    lea rsi, [str_41_2]
    call print_string


if_end_1:

# While-Loop Statement
while_start_8:
	# RelationalOperation(operator='<')
	# left=Value(variable='x11')
	# left=Value(int_value=5)
	mov rax, [x11]
	mov rbx, 5
	cmp rax, rbx
	jl while_body_8
	jmp while_end_8

while_body_8:

# If Else Statement
if_start_2:
	# RelationalOperation(operator='==')
	# left=ArithmeticOperation(left=Value(array='a_1_to_11', array_index=x11), operator='%', right=Value(int_value=20))
	# left=Value(array='a_1_to_11', array_index=x11)
	mov rdx, [x11]
	mov rcx, [a_1_to_11 + rdx * 8]
	mov rax, [rcx]
	push rax  # Save left result on stack
	# right=Value(int_value=20)
	mov rax, 20
	mov rbx, rax  # Move right result into rbx
	pop rax  # Restore left result into rax
	# (operator='%')
	cqo  # Sign-extend rax into rdx:rax for division
	idiv rbx  # Divide rax by rbx
	mov rax, rdx  # Move remainder from rdx to rax
	# right=Value(int_value=0)
	mov rbx, 0
	cmp rax, rbx
	je if_body_2
	jmp else_start_2

if_body_2:
    # Print str_value: \tElement 
    lea rsi, [str_42_0]
    call print_string

    # Print variable_value: x11
    mov rsi, [x11]
    call print_integer

    # Print str_value:  ist durch 20 teilbar.\n
    lea rsi, [str_42_2]
    call print_string

    jmp else_end_2

else_start_2:
    # Print str_value: \tElement 
    lea rsi, [str_43_0]
    call print_string

    # Print variable_value: x11
    mov rsi, [x11]
    call print_integer

    # Print str_value:  ist nicht durch 20 teilbar.\n
    lea rsi, [str_43_2]
    call print_string


else_end_2:
    mov rax, [x11]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [x11], rax
	jmp while_start_8

while_end_8:
    # Print str_value: \n--------------------------------------------------------\n
    lea rsi, [str_44_0]
    call print_string

    # Print str_value: \n--------------------------------------------------------\n
    lea rsi, [str_45_0]
    call print_string

    # Print str_value: \nTest 12: Komplexe Bedingungen und Array-Updates\n
    lea rsi, [str_46_0]
    call print_string


# While-Loop Statement
while_start_9:
	# RelationalOperation(operator='<')
	# left=Value(variable='z12')
	# left=Value(int_value=5)
	mov rax, [z12]
	mov rbx, 5
	cmp rax, rbx
	jl while_body_9
	jmp while_end_9

while_body_9:

# If Else Statement
if_start_3:
	# RelationalOperation(operator='>')
	# left=Value(array='a_1_to_12', array_index=z12)
	# left=Value(int_value=30)
	mov rdx, [z12]
	mov rcx, [a_1_to_12 + rdx * 8]
	mov rax, [rcx]

	mov rbx, 30
	cmp rax, rbx
	jg if_body_3
	jmp else_start_3

if_body_3:
    # Print str_value: \tElement 
    lea rsi, [str_47_0]
    call print_string

    # Print variable_value: z12
    mov rsi, [z12]
    call print_integer

    # Print str_value:  ist größer als 30 und wird um 10 verringert.\n
    lea rsi, [str_47_2]
    call print_string

    mov rdx, [z12]
    mov r11, [a_1_to_12 + rdx * 8]
    mov rax, [r11]
    push rax
    mov rax, 10
    mov rcx, rax
    pop rax
    sub rax, rcx
    mov rdx, [z12]
    mov r11, [a_1_to_12 + rdx * 8]
    mov [r11], rax
    jmp else_end_3

else_start_3:
    # Print str_value: \tElement 
    lea rsi, [str_48_0]
    call print_string

    # Print variable_value: z12
    mov rsi, [z12]
    call print_integer

    # Print str_value:  ist nicht größer als 30 und wird um 10 erhöht.\n
    lea rsi, [str_48_2]
    call print_string

    mov rdx, [z12]
    mov r11, [a_1_to_12 + rdx * 8]
    mov rax, [r11]
    push rax
    mov rax, 10
    mov rcx, rax
    pop rax
    add rax, rcx
    mov rdx, [z12]
    mov r11, [a_1_to_12 + rdx * 8]
    mov [r11], rax

else_end_3:
    mov rax, [z12]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [z12], rax
	jmp while_start_9

while_end_9:
    # Print str_value: \n--------------------------------------------------------\n
    lea rsi, [str_49_0]
    call print_string

    # Print str_value: \n--------------------------------------------------------\n
    lea rsi, [str_50_0]
    call print_string

    # Print str_value: \nTest 13: Summe der ersten n natürlichen Zahlen\n
    lea rsi, [str_51_0]
    call print_string


# While-Loop Statement
while_start_10:
	# RelationalOperation(operator='<=')
	# left=Value(variable='counter')
	# left=Value(variable='n')
	mov rax, [counter]
	mov rbx, [n]
	cmp rax, rbx
	jle while_body_10
	jmp while_end_10

while_body_10:
    mov rax, [sum]
    push rax
    mov rax, [counter]
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [sum], rax
    mov rax, [counter]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [counter], rax
	jmp while_start_10

while_end_10:
    # Print str_value: Die Summe der ersten 
    lea rsi, [str_52_0]
    call print_string

    # Print variable_value: n
    mov rsi, [n]
    call print_integer

    # Print str_value:  natürlichen Zahlen ist: 
    lea rsi, [str_52_2]
    call print_string

    # Print variable_value: sum
    mov rsi, [sum]
    call print_integer

    # Print str_value: \n
    lea rsi, [str_52_4]
    call print_string

    # Print str_value: \n--------------------------------------------------------\n
    lea rsi, [str_53_0]
    call print_string

    # Print str_value: \n--------------------------------------------------------\n
    lea rsi, [str_54_0]
    call print_string

    # Print str_value: \nTest 14: Klassischer Euklidischer Algorithmus (iterativ)\n
    lea rsi, [str_55_0]
    call print_string


# While-Loop Statement
while_start_11:
	# RelationalOperation(operator='!=')
	# left=Value(variable='a_classic_iterative')
	# left=Value(variable='b_classic_iterative')
	mov rax, [a_classic_iterative]
	mov rbx, [b_classic_iterative]
	cmp rax, rbx
	jne while_body_11
	jmp while_end_11

while_body_11:

# If Else Statement
if_start_4:
	# RelationalOperation(operator='>')
	# left=Value(variable='a_classic_iterative')
	# left=Value(variable='b_classic_iterative')
	mov rax, [a_classic_iterative]
	mov rbx, [b_classic_iterative]
	cmp rax, rbx
	jg if_body_4
	jmp else_start_4

if_body_4:
    mov rax, [a_classic_iterative]
    push rax
    mov rax, [b_classic_iterative]
    mov rcx, rax
    pop rax
    sub rax, rcx
    mov [a_classic_iterative], rax
    jmp else_end_4

else_start_4:
    mov rax, [b_classic_iterative]
    push rax
    mov rax, [a_classic_iterative]
    mov rcx, rax
    pop rax
    sub rax, rcx
    mov [b_classic_iterative], rax

else_end_4:
	jmp while_start_11

while_end_11:
    # Print str_value: \tGCD (klassisch, iterativ) von 18 und 48 ist: 
    lea rsi, [str_56_0]
    call print_string

    # Print variable_value: a_classic_iterative
    mov rsi, [a_classic_iterative]
    call print_integer

    # Print str_value: \n
    lea rsi, [str_56_2]
    call print_string

    # Print str_value: \n--------------------------------------------------------\n
    lea rsi, [str_57_0]
    call print_string

    # Print str_value: \n--------------------------------------------------------\n
    lea rsi, [str_58_0]
    call print_string

    # Print str_value: \nTest 15: Extended Euklidischer Algorithmus (iterativ)\n
    lea rsi, [str_59_0]
    call print_string

    mov r12, [b_extended_iterative]
    mov [temp], r12

# While-Loop Statement
while_start_12:
	# RelationalOperation(operator='!=')
	# left=Value(variable='b_extended_iterative')
	# left=Value(int_value=0)
	mov rax, [b_extended_iterative]
	mov rbx, 0
	cmp rax, rbx
	jne while_body_12
	jmp while_end_12

while_body_12:
    mov rax, [b_extended_iterative]
    mov [temp], rax
    mov rax, [a_extended_iterative]
    push rax
    mov rax, [b_extended_iterative]
    mov rbx, rax
    pop rax
    cqo
    idiv rbx
    mov rax, rdx
    mov [b_extended_iterative], rax
    mov rax, [temp]
    mov [a_extended_iterative], rax
	jmp while_start_12

while_end_12:
    # Print str_value: GCD (extended, iterativ) von 18 und 48 ist: 
    lea rsi, [str_60_0]
    call print_string

    # Print variable_value: a_extended_iterative
    mov rsi, [a_extended_iterative]
    call print_integer

    # Print str_value: \n
    lea rsi, [str_60_2]
    call print_string

    # Print str_value: \n--------------------------------------------------------\n
    lea rsi, [str_61_0]
    call print_string

    # Print str_value: \n--------------------------------------------------------\n
    lea rsi, [str_62_0]
    call print_string

    # Print str_value: \nTest 9: Einfaches If-Else-Statement\n
    lea rsi, [str_63_0]
    call print_string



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
	str_1_0: .asciz "\n--------------------------------------------------------\n"
	str_2_0: .asciz "Test 1: Grundlegende Inkrementierung\n"
	str_3_0: .asciz "\tGehe aus While raus erst wenn x1==50 ist aktuelle x1-wert:\t"
	str_3_2: .asciz "\n"
	str_4_0: .asciz "\n--------------------------------------------------------\n"
	str_5_0: .asciz "\n--------------------------------------------------------\n"
	str_6_0: .asciz "\nTest 2: Überprüfung von Randbedingungen\n"
	str_7_0: .asciz "\tDiese Zeile sollte nicht ausgegeben werden, da x2 bereits 50 ist.\n"
	str_8_0: .asciz "\n--------------------------------------------------------\n"
	str_9_0: .asciz "\n--------------------------------------------------------\n"
	str_10_0: .asciz "\nTest 3: Dekrementierung\n"
	str_11_0: .asciz "\tZähle runter bis 50, aktueller Wert von x3:\t"
	str_11_2: .asciz "\n"
	str_12_0: .asciz "\n--------------------------------------------------------\n"
	str_13_0: .asciz "\n--------------------------------------------------------\n"
	str_14_0: .asciz "\nTest 4: Komplexe Bedingungen\n"
	str_15_0: .asciz "\tx4 < 50 und y4 > 0, aktuelle Werte x4:\t"
	str_15_2: .asciz " y4:\t"
	str_15_4: .asciz "\n"
	str_16_0: .asciz "\n--------------------------------------------------------\n"
	str_17_0: .asciz "\n--------------------------------------------------------\n"
	str_18_0: .asciz "\nTest 5: Durchlaufen eines Arrays\n"
	str_19_0: .asciz "\tElement bei Index "
	str_19_2: .asciz " ist "
	str_19_4: .asciz "\n"
	str_20_0: .asciz "\n--------------------------------------------------------\n"
	str_21_0: .asciz "\n--------------------------------------------------------\n"
	str_22_0: .asciz "\nTest 6: Summe der Elemente in einem Array\n"
	str_23_0: .asciz "\tSumme der Elemente: "
	str_23_2: .asciz "\n"
	str_24_0: .asciz "\n--------------------------------------------------------\n"
	str_25_0: .asciz "\n--------------------------------------------------------\n"
	str_26_0: .asciz "\nTest 7: Kombinierte Bedingungen\n"
	str_27_0: .asciz "\tx7: "
	str_27_2: .asciz ", Element: "
	str_27_4: .asciz "\n"
	str_28_0: .asciz "\n--------------------------------------------------------\n"
	str_29_0: .asciz "\n--------------------------------------------------------\n"
	str_30_0: .asciz "\nTest 7: Kombinierte Bedingungen\n"
	str_31_0: .asciz "\tAktualisiertes Element bei Index "
	str_31_2: .asciz " ist "
	str_31_4: .asciz "\n"
	str_32_0: .asciz "\tAktualisiertes Element bei Index "
	str_32_2: .asciz " ist "
	str_32_4: .asciz "\n"
	str_33_0: .asciz "\n--------------------------------------------------------\n"
	str_34_0: .asciz "\n--------------------------------------------------------\n"
	str_35_0: .asciz "\nTest 9: Einfaches If-Else-Statement\n"
	str_36_0: .asciz "\tx9 ist größer als 5.\n"
	str_37_0: .asciz "\tx9 ist nicht größer als 5.\n"
	str_38_0: .asciz "\n--------------------------------------------------------\n"
	str_39_0: .asciz "\n--------------------------------------------------------\n"
	str_40_0: .asciz "\nTest 11: Verschachtelte If-Else mit Array-Iteration\n"
	str_41_0: .asciz "\tElement "
	str_41_2: .asciz " ist durch 20 teilbar.\n"
	str_42_0: .asciz "\tElement "
	str_42_2: .asciz " ist durch 20 teilbar.\n"
	str_43_0: .asciz "\tElement "
	str_43_2: .asciz " ist nicht durch 20 teilbar.\n"
	str_44_0: .asciz "\n--------------------------------------------------------\n"
	str_45_0: .asciz "\n--------------------------------------------------------\n"
	str_46_0: .asciz "\nTest 12: Komplexe Bedingungen und Array-Updates\n"
	str_47_0: .asciz "\tElement "
	str_47_2: .asciz " ist größer als 30 und wird um 10 verringert.\n"
	str_48_0: .asciz "\tElement "
	str_48_2: .asciz " ist nicht größer als 30 und wird um 10 erhöht.\n"
	str_49_0: .asciz "\n--------------------------------------------------------\n"
	str_50_0: .asciz "\n--------------------------------------------------------\n"
	str_51_0: .asciz "\nTest 13: Summe der ersten n natürlichen Zahlen\n"
	str_52_0: .asciz "Die Summe der ersten "
	str_52_2: .asciz " natürlichen Zahlen ist: "
	str_52_4: .asciz "\n"
	str_53_0: .asciz "\n--------------------------------------------------------\n"
	str_54_0: .asciz "\n--------------------------------------------------------\n"
	str_55_0: .asciz "\nTest 14: Klassischer Euklidischer Algorithmus (iterativ)\n"
	str_56_0: .asciz "\tGCD (klassisch, iterativ) von 18 und 48 ist: "
	str_56_2: .asciz "\n"
	str_57_0: .asciz "\n--------------------------------------------------------\n"
	str_58_0: .asciz "\n--------------------------------------------------------\n"
	str_59_0: .asciz "\nTest 15: Extended Euklidischer Algorithmus (iterativ)\n"
	str_60_0: .asciz "GCD (extended, iterativ) von 18 und 48 ist: "
	str_60_2: .asciz "\n"
	str_61_0: .asciz "\n--------------------------------------------------------\n"
	str_62_0: .asciz "\n--------------------------------------------------------\n"
	str_63_0: .asciz "\nTest 9: Einfaches If-Else-Statement\n"

	# .Quad Variables
	x1: .quad 0
	x2: .quad 50
	x3: .quad 55
	x4: .quad 0
	y4: .quad 100
	valuea_1_to_5_1: .quad 1
	valuea_1_to_5_2: .quad 2
	valuea_1_to_5_3: .quad 3
	valuea_1_to_5_4: .quad 4
	valuea_1_to_5_5: .quad 5
	# .integer_array
	a_1_to_5: .quad valuea_1_to_5_1, valuea_1_to_5_2, valuea_1_to_5_3, valuea_1_to_5_4, valuea_1_to_5_5
	index5: .quad 0
	valuea_1_to_6_1: .quad 10
	valuea_1_to_6_2: .quad 20
	valuea_1_to_6_3: .quad 30
	valuea_1_to_6_4: .quad 40
	valuea_1_to_6_5: .quad 50
	# .integer_array
	a_1_to_6: .quad valuea_1_to_6_1, valuea_1_to_6_2, valuea_1_to_6_3, valuea_1_to_6_4, valuea_1_to_6_5
	index6: .quad 0
	sum6: .quad 0
	valuea_1_to_7_1: .quad 5
	valuea_1_to_7_2: .quad 15
	valuea_1_to_7_3: .quad 25
	valuea_1_to_7_4: .quad 35
	valuea_1_to_7_5: .quad 45
	# .integer_array
	a_1_to_7: .quad valuea_1_to_7_1, valuea_1_to_7_2, valuea_1_to_7_3, valuea_1_to_7_4, valuea_1_to_7_5
	x7: .quad 5
	index7: .quad 0
	valuea_1_to_8_1: .quad 100
	valuea_1_to_8_2: .quad 200
	valuea_1_to_8_3: .quad 300
	valuea_1_to_8_4: .quad 400
	valuea_1_to_8_5: .quad 500
	# .integer_array
	a_1_to_8: .quad valuea_1_to_8_1, valuea_1_to_8_2, valuea_1_to_8_3, valuea_1_to_8_4, valuea_1_to_8_5
	x8: .quad 0
	x9: .quad 10
	valuea_1_to_11_1: .quad 10
	valuea_1_to_11_2: .quad 20
	valuea_1_to_11_3: .quad 30
	valuea_1_to_11_4: .quad 40
	valuea_1_to_11_5: .quad 50
	# .integer_array
	a_1_to_11: .quad valuea_1_to_11_1, valuea_1_to_11_2, valuea_1_to_11_3, valuea_1_to_11_4, valuea_1_to_11_5
	x11: .quad 0
	valuea_1_to_12_1: .quad 15
	valuea_1_to_12_2: .quad 25
	valuea_1_to_12_3: .quad 35
	valuea_1_to_12_4: .quad 45
	valuea_1_to_12_5: .quad 55
	# .integer_array
	a_1_to_12: .quad valuea_1_to_12_1, valuea_1_to_12_2, valuea_1_to_12_3, valuea_1_to_12_4, valuea_1_to_12_5
	z12: .quad 0
	n: .quad 10
	sum: .quad 0
	counter: .quad 1
	a_classic_iterative: .quad 18
	b_classic_iterative: .quad 48
	a_extended_iterative: .quad 18
	b_extended_iterative: .quad 48
	temp: .quad 0
