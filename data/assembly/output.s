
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

    # Print str_value: \n---------------------------------------------------------------------------------------
    lea rsi, [str_1_0]
    call print_string

    # Print str_value: \033[1m\033[34m
    lea rsi, [str_2_0]
    call print_string

    # Print str_value: \n\t\tTest 1: Grundlegende Inkrementierung\n
    lea rsi, [str_2_1]
    call print_string

    # Print str_value: \n\033[0m
    lea rsi, [str_2_2]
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

# If Else Statement
if_start_0:
	# RelationalOperation(operator='<')
	# left=Value(variable='x1')
	# left=Value(int_value=50)
	mov rax, [x1]
	mov rbx, 50
	cmp rax, rbx
	jl if_body_0
	jmp else_start_0

if_body_0:
    # Print str_value: \033[1m\033[32m
    lea rsi, [str_3_0]
    call print_string

    # Print str_value: \tTest erfolgreich: Gehe aus While raus erst wenn x1==50 ist aktuelle x1-wert:\t
    lea rsi, [str_3_1]
    call print_string

    # Print variable_value: x1
    mov rsi, [x1]
    call print_integer

    # Print str_value: \n\033[0m
    lea rsi, [str_3_3]
    call print_string

    jmp else_end_0

else_start_0:
    # Print str_value: \033[1m\033[31m
    lea rsi, [str_4_0]
    call print_string

    # Print str_value: \tTest fehlgeschlagen: Gehe aus While raus erst wenn x1==50 ist aktuelle x1-wert:\t
    lea rsi, [str_4_1]
    call print_string

    # Print variable_value: x1
    mov rsi, [x1]
    call print_integer

    # Print str_value: \n\033[0m
    lea rsi, [str_4_3]
    call print_string


else_end_0:
    mov rax, [x1]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [x1], rax
	jmp while_start_0

while_end_0:
    # Print str_value: \n---------------------------------------------------------------------------------------
    lea rsi, [str_5_0]
    call print_string

    # Print str_value: \033[1m\033[34m
    lea rsi, [str_6_0]
    call print_string

    # Print str_value: \n\t\tTest 2: Überprüfung von Randbedingungen\n
    lea rsi, [str_6_1]
    call print_string

    # Print str_value: \n\033[0m
    lea rsi, [str_6_2]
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
    # Print str_value: \033[1m\033[31m
    lea rsi, [str_7_0]
    call print_string

    # Print str_value: \tTest fehlgeschlagen: Diese Zeile sollte nicht ausgegeben werden, da x2 bereits 50 ist.
    lea rsi, [str_7_1]
    call print_string

    # Print str_value: \n\033[0m
    lea rsi, [str_7_2]
    call print_string

	jmp while_start_1

while_end_1:
    # Print str_value: \033[1m\033[32m
    lea rsi, [str_8_0]
    call print_string

    # Print str_value: \tTest erfolgreich: Keine Ausgabe. Da x2 bereits:
    lea rsi, [str_8_1]
    call print_string

    # Print variable_value: x2
    mov rsi, [x2]
    call print_integer

    # Print str_value:  ist
    lea rsi, [str_8_3]
    call print_string

    # Print str_value: \n\033[0m
    lea rsi, [str_8_4]
    call print_string

    # Print str_value: \n---------------------------------------------------------------------------------------
    lea rsi, [str_9_0]
    call print_string

    # Print str_value: \033[1m\033[34m
    lea rsi, [str_10_0]
    call print_string

    # Print str_value: \n\t\tTest 3: Dekrementierung\n
    lea rsi, [str_10_1]
    call print_string

    # Print str_value: \n\033[0m
    lea rsi, [str_10_2]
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

# If Else Statement
if_start_1:
	# RelationalOperation(operator='>')
	# left=Value(variable='x3')
	# left=Value(int_value=50)
	mov rax, [x3]
	mov rbx, 50
	cmp rax, rbx
	jl else_start_1

	# RelationalOperation(operator='<')
	# left=Value(variable='x3')
	# left=Value(int_value=56)
	mov rax, [x3]
	mov rbx, 56
	cmp rax, rbx
	jl if_body_1
	jmp else_start_1

if_body_1:
    # Print str_value: \033[1m\033[32m
    lea rsi, [str_11_0]
    call print_string

    # Print str_value: \tTest erfolgreich: Zähle runter bis 50, aktueller Wert von x3:\t
    lea rsi, [str_11_1]
    call print_string

    # Print variable_value: x3
    mov rsi, [x3]
    call print_integer

    # Print str_value: \n\033[0m
    lea rsi, [str_11_3]
    call print_string

    jmp else_end_1

else_start_1:
    # Print str_value: \033[1m\033[31m
    lea rsi, [str_12_0]
    call print_string

    # Print str_value: \tTest fehlgeschlagen: Zähle runter bis 50, aktueller Wert von x3:\t
    lea rsi, [str_12_1]
    call print_string

    # Print variable_value: x3
    mov rsi, [x3]
    call print_integer

    # Print str_value: \n\033[0m
    lea rsi, [str_12_3]
    call print_string


else_end_1:
    mov rax, [x3]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    sub rax, rcx
    mov [x3], rax
	jmp while_start_2

while_end_2:
    # Print str_value: \n---------------------------------------------------------------------------------------
    lea rsi, [str_13_0]
    call print_string

    # Print str_value: \033[1m\033[34m
    lea rsi, [str_14_0]
    call print_string

    # Print str_value: \n\t\tTest 4: Komplexe Bedingungen\n
    lea rsi, [str_14_1]
    call print_string

    # Print str_value: \n\033[0m
    lea rsi, [str_14_2]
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

# If Else Statement
if_start_2:
	# RelationalOperation(operator='==')
	# left=Value(variable='y4')
	# left=Value(variable='expected_y4')
	mov rax, [y4]
	mov rbx, [expected_y4]
	cmp rax, rbx
	jne else_start_2

	# RelationalOperation(operator='<')
	# left=Value(variable='x4')
	# left=Value(int_value=50)
	mov rax, [x4]
	mov rbx, 50
	cmp rax, rbx
	jl if_body_2
	jmp else_start_2

if_body_2:
    # Print str_value: \033[1m\033[32m
    lea rsi, [str_15_0]
    call print_string

    # Print str_value: \tTest erfolgreich: x4 < 50 und y4 > 0, aktuelle Werte x4:\t
    lea rsi, [str_15_1]
    call print_string

    # Print variable_value: x4
    mov rsi, [x4]
    call print_integer

    # Print str_value:  y4:\t
    lea rsi, [str_15_3]
    call print_string

    # Print variable_value: y4
    mov rsi, [y4]
    call print_integer

    # Print str_value: \n\033[0m
    lea rsi, [str_15_5]
    call print_string

    jmp else_end_2

else_start_2:
    # Print str_value: \033[1m\033[31m
    lea rsi, [str_16_0]
    call print_string

    # Print str_value: \tTest fehlgeschlagen: Unerwartete Werte x4:\t
    lea rsi, [str_16_1]
    call print_string

    # Print variable_value: x4
    mov rsi, [x4]
    call print_integer

    # Print str_value:  y4:\t
    lea rsi, [str_16_3]
    call print_string

    # Print variable_value: y4
    mov rsi, [y4]
    call print_integer

    # Print str_value: \n\033[0m
    lea rsi, [str_16_5]
    call print_string


else_end_2:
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
    mov rax, [expected_y4]
    push rax
    mov rax, 10
    mov rcx, rax
    pop rax
    sub rax, rcx
    mov [expected_y4], rax
	jmp while_start_3

while_end_3:

# If Else Statement
if_start_3:
	# RelationalOperation(operator='>=')
	# left=Value(variable='x4')
	# left=Value(int_value=50)
	mov rax, [x4]
	mov rbx, 50
	cmp rax, rbx
	jge if_body_3

OR_TRUE_1_3:
	# RelationalOperation(operator='<=')
	# left=Value(variable='y4')
	# left=Value(int_value=0)
	mov rax, [y4]
	mov rbx, 0
	cmp rax, rbx
	jle if_body_3
	jmp else_start_3

if_body_3:
    # Print str_value: \033[1m\033[32m
    lea rsi, [str_17_0]
    call print_string

    # Print str_value: \tTest erfolgreich: Schleife korrekt beendet bei x4:\t
    lea rsi, [str_17_1]
    call print_string

    # Print variable_value: x4
    mov rsi, [x4]
    call print_integer

    # Print str_value:  y4:\t
    lea rsi, [str_17_3]
    call print_string

    # Print variable_value: y4
    mov rsi, [y4]
    call print_integer

    # Print str_value: \n\033[0m
    lea rsi, [str_17_5]
    call print_string

    jmp else_end_3

else_start_3:
    # Print str_value: \033[1m\033[31m
    lea rsi, [str_18_0]
    call print_string

    # Print str_value: \tTest fehlgeschlagen: Schleife falsch beendet bei x4:\t
    lea rsi, [str_18_1]
    call print_string

    # Print variable_value: x4
    mov rsi, [x4]
    call print_integer

    # Print str_value:  y4:\t
    lea rsi, [str_18_3]
    call print_string

    # Print variable_value: y4
    mov rsi, [y4]
    call print_integer

    # Print str_value: \n\033[0m
    lea rsi, [str_18_5]
    call print_string


else_end_3:
    # Print str_value: \n---------------------------------------------------------------------------------------
    lea rsi, [str_19_0]
    call print_string

    # Print str_value: \033[1m\033[34m
    lea rsi, [str_20_0]
    call print_string

    # Print str_value: \n\t\tTest 5: Durchlaufen eines Arrays\n
    lea rsi, [str_20_1]
    call print_string

    # Print str_value: \n\033[0m
    lea rsi, [str_20_2]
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

# If Else Statement
if_start_4:
	# RelationalOperation(operator='==')
	# left=Value(array='a_1_to_5', array_index=index5)
	# right=ArithmeticOperation(left=Value(variable='index5'), operator='+', right=Value(int_value=1))
	# left=Value(variable='index5')
	mov rax, [index5]
	push rax  # Save left result on stack
	# right=Value(int_value=1)
	mov rax, 1
	mov rbx, rax  # Move right result into rbx
	pop rax  # Restore left result into rax
	# (operator='+')
	add rax, rbx  # Add right to left
	mov rdx, [index5]
	 mov rcx, [a_1_to_5 + rdx * 8]
	 mov rbx, [rcx]

	cmp rbx, rax
	je if_body_4
	jmp else_start_4

if_body_4:
    # Print str_value: \033[1m\033[32m
    lea rsi, [str_21_0]
    call print_string

    # Print str_value: \tTest erfolgreich: Element bei Index 
    lea rsi, [str_21_1]
    call print_string

    # Print variable_value: index5
    mov rsi, [index5]
    call print_integer

    # Print str_value:  ist 
    lea rsi, [str_21_3]
    call print_string

    mov rdx, [index5]
    mov rcx, [a_1_to_5 + rdx * 8]
    mov rsi, [rcx]
    call print_integer

    # Print str_value: \n\033[0m
    lea rsi, [str_21_5]
    call print_string

    jmp else_end_4

else_start_4:
    mov rax, [index5]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [correct_index5], rax
    # Print str_value: \033[1m\033[31m
    lea rsi, [str_22_0]
    call print_string

    # Print str_value: \tTest fehlgeschlagen: Element bei Index 
    lea rsi, [str_22_1]
    call print_string

    # Print variable_value: index5
    mov rsi, [index5]
    call print_integer

    # Print str_value:  sollte 
    lea rsi, [str_22_3]
    call print_string

    # Print variable_value: correct_index5
    mov rsi, [correct_index5]
    call print_integer

    # Print str_value:  sein, ist aber 
    lea rsi, [str_22_5]
    call print_string

    mov rdx, [index5]
    mov rcx, [a_1_to_5 + rdx * 8]
    mov rsi, [rcx]
    call print_integer

    # Print str_value: \n\033[0m
    lea rsi, [str_22_7]
    call print_string


else_end_4:
    mov rax, [index5]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [index5], rax
	jmp while_start_4

while_end_4:
    # Print str_value: \n---------------------------------------------------------------------------------------
    lea rsi, [str_23_0]
    call print_string

    # Print str_value: \033[1m\033[34m
    lea rsi, [str_24_0]
    call print_string

    # Print str_value: \n\t\tTest 6: Summe der Elemente in einem Array\n
    lea rsi, [str_24_1]
    call print_string

    # Print str_value: \n\033[0m
    lea rsi, [str_24_2]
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

# If Else Statement
if_start_5:
	# RelationalOperation(operator='==')
	# left=Value(variable='sum6')
	# left=Value(variable='expected_sum6')
	mov rax, [sum6]
	mov rbx, [expected_sum6]
	cmp rax, rbx
	je if_body_5
	jmp else_start_5

if_body_5:
    # Print str_value: \033[1m\033[32m
    lea rsi, [str_25_0]
    call print_string

    # Print str_value: \tTest erfolgreich: Summe der Elemente: 
    lea rsi, [str_25_1]
    call print_string

    # Print variable_value: sum6
    mov rsi, [sum6]
    call print_integer

    # Print str_value: \n\033[0m
    lea rsi, [str_25_3]
    call print_string

    jmp else_end_5

else_start_5:
    # Print str_value: \033[1m\033[31m
    lea rsi, [str_26_0]
    call print_string

    # Print str_value: \tTest fehlgeschlagen: Summe der Elemente sollte 
    lea rsi, [str_26_1]
    call print_string

    # Print variable_value: expected_sum6
    mov rsi, [expected_sum6]
    call print_integer

    # Print str_value:  sein, ist aber 
    lea rsi, [str_26_3]
    call print_string

    # Print variable_value: sum6
    mov rsi, [sum6]
    call print_integer

    # Print str_value: \n\033[0m
    lea rsi, [str_26_5]
    call print_string


else_end_5:
    # Print str_value: \n---------------------------------------------------------------------------------------
    lea rsi, [str_27_0]
    call print_string

    # Print str_value: \033[1m\033[34m
    lea rsi, [str_28_0]
    call print_string

    # Print str_value: \n\t\tTest 7: Kombinierte Bedingungen\n
    lea rsi, [str_28_1]
    call print_string

    # Print str_value: \033[0m
    lea rsi, [str_28_2]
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
    lea rsi, [str_29_0]
    call print_string

    # Print variable_value: x7
    mov rsi, [x7]
    call print_integer

    # Print str_value: , Element: 
    lea rsi, [str_29_2]
    call print_string

    mov rdx, [index7]
    mov rcx, [a_1_to_7 + rdx * 8]
    mov rsi, [rcx]
    call print_integer

    # Print str_value: \n
    lea rsi, [str_29_4]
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

# If Else Statement
if_start_6:
	# RelationalOperation(operator='==')
	# left=Value(variable='x7')
	# left=Value(variable='expected_x7')
	mov rax, [x7]
	mov rbx, [expected_x7]
	cmp rax, rbx
	jne else_start_6

	# RelationalOperation(operator='==')
	# left=Value(variable='index7')
	# left=Value(variable='expected_index7')
	mov rax, [index7]
	mov rbx, [expected_index7]
	cmp rax, rbx
	je if_body_6
	jmp else_start_6

if_body_6:
    # Print str_value: \033[1m\033[32m
    lea rsi, [str_30_0]
    call print_string

    # Print str_value: \tTest erfolgreich: x7 und index7 erreichten die erwarteten Werte: x7=
    lea rsi, [str_30_1]
    call print_string

    # Print variable_value: x7
    mov rsi, [x7]
    call print_integer

    # Print str_value: , index7=
    lea rsi, [str_30_3]
    call print_string

    # Print variable_value: index7
    mov rsi, [index7]
    call print_integer

    # Print str_value: \n\033[0m
    lea rsi, [str_30_5]
    call print_string

    jmp else_end_6

else_start_6:
    # Print str_value: \033[1m\033[31m
    lea rsi, [str_31_0]
    call print_string

    # Print str_value: \tTest fehlgeschlagen: Erwartete Werte x7=
    lea rsi, [str_31_1]
    call print_string

    # Print variable_value: expected_x7
    mov rsi, [expected_x7]
    call print_integer

    # Print str_value: , index7=
    lea rsi, [str_31_3]
    call print_string

    # Print variable_value: expected_index7
    mov rsi, [expected_index7]
    call print_integer

    # Print str_value: , erreicht waren: x7=
    lea rsi, [str_31_5]
    call print_string

    # Print variable_value: x7
    mov rsi, [x7]
    call print_integer

    # Print str_value: , index7=
    lea rsi, [str_31_7]
    call print_string

    # Print variable_value: index7
    mov rsi, [index7]
    call print_integer

    # Print str_value: \n\033[0m
    lea rsi, [str_31_9]
    call print_string


else_end_6:
    # Print str_value: \n---------------------------------------------------------------------------------------
    lea rsi, [str_32_0]
    call print_string

    # Print str_value: \033[1m\033[34m
    lea rsi, [str_33_0]
    call print_string

    # Print str_value: \n\t\tTest 7: Kombinierte Bedingungen\n
    lea rsi, [str_33_1]
    call print_string

    # Print str_value: \n\033[0m
    lea rsi, [str_33_2]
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
    lea rsi, [str_34_0]
    call print_string

    # Print variable_value: x8
    mov rsi, [x8]
    call print_integer

    # Print str_value:  ist 
    lea rsi, [str_34_2]
    call print_string

    mov rdx, [x8]
    mov rcx, [a_1_to_8 + rdx * 8]
    mov rsi, [rcx]
    call print_integer

    # Print str_value: \n
    lea rsi, [str_34_4]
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

# If Else Statement
if_start_7:
	# RelationalOperation(operator='==')
	# left=Value(array='a_1_to_8', array_index=x8)
	# left=Value(variable='expected_last_element')
	mov rdx, [x8]
	 mov rcx, [a_1_to_8 + rdx * 8]
	 mov rax, [rcx]

	mov rbx, [expected_last_element]
	cmp rax, rbx
	je if_body_7
	jmp else_start_7

if_body_7:
    # Print str_value: \033[1m\033[32m
    lea rsi, [str_35_0]
    call print_string

    # Print str_value: \tZwischentest erfolgreich: Letztes Element erreichte erwarteten Wert: 
    lea rsi, [str_35_1]
    call print_string

    mov rdx, [x8]
    mov rcx, [a_1_to_8 + rdx * 8]
    mov rsi, [rcx]
    call print_integer

    # Print str_value: \n\033[0m
    lea rsi, [str_35_3]
    call print_string

    jmp else_end_7

else_start_7:
    # Print str_value: \033[1m\033[31m
    lea rsi, [str_36_0]
    call print_string

    # Print str_value: \tZwischentest fehlgeschlagen: Erwarteter Wert: 
    lea rsi, [str_36_1]
    call print_string

    # Print variable_value: expected_last_element
    mov rsi, [expected_last_element]
    call print_integer

    # Print str_value: , erreichter Wert: 
    lea rsi, [str_36_3]
    call print_string

    mov rdx, [x8]
    mov rcx, [a_1_to_8 + rdx * 8]
    mov rsi, [rcx]
    call print_integer

    # Print str_value: \n\033[0m
    lea rsi, [str_36_5]
    call print_string


else_end_7:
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
    # Print str_value: \tAktualisiertes Element bei Index 0 ist 
    lea rsi, [str_37_0]
    call print_string

    mov rax, [a_1_to_8 + 0 * 8]
    mov rsi, [rax]
    call print_integer

    # Print str_value: \n
    lea rsi, [str_37_2]
    call print_string


# If Else Statement
if_start_8:
	# Value(variable='Value(variable='expected_first_element_after_update')')
	mov rax, [expected_first_element_after_update]
	test rax, rax
	jnz if_body_8
	jmp else_start_8

if_body_8:
    # Print str_value: \033[1m\033[32m
    lea rsi, [str_38_0]
    call print_string

    # Print str_value: \tTest erfolgreich: Erstes Element nach Update erreichte erwarteten Wert: 
    lea rsi, [str_38_1]
    call print_string

    mov rax, [a_1_to_8 + 0 * 8]
    mov rsi, [rax]
    call print_integer

    # Print str_value: \n\033[0m
    lea rsi, [str_38_3]
    call print_string

    jmp else_end_8

else_start_8:
    # Print str_value: \033[1m\033[31m
    lea rsi, [str_39_0]
    call print_string

    # Print str_value: \tTest fehlgeschlagen: Erwarteter Wert: 
    lea rsi, [str_39_1]
    call print_string

    # Print variable_value: expected_first_element_after_update
    mov rsi, [expected_first_element_after_update]
    call print_integer

    # Print str_value: , erreichter Wert: 
    lea rsi, [str_39_3]
    call print_string

    mov rax, [a_1_to_8 + 0 * 8]
    mov rsi, [rax]
    call print_integer

    # Print str_value: \n\033[0m
    lea rsi, [str_39_5]
    call print_string


else_end_8:
    # Print str_value: \n---------------------------------------------------------------------------------------
    lea rsi, [str_40_0]
    call print_string

    # Print str_value: \033[1m\033[34m
    lea rsi, [str_41_0]
    call print_string

    # Print str_value: \n\t\tTest 9: Einfaches If-Else-Statement\n
    lea rsi, [str_41_1]
    call print_string

    # Print str_value: \n\033[0m
    lea rsi, [str_41_2]
    call print_string


# If Else Statement
if_start_9:
	# RelationalOperation(operator='>')
	# left=Value(variable='x9')
	# left=Value(int_value=5)
	mov rax, [x9]
	mov rbx, 5
	cmp rax, rbx
	jg if_body_9
	jmp else_start_9

if_body_9:
    # Print str_value: \033[1m\033[32m
    lea rsi, [str_42_0]
    call print_string

    # Print str_value: \tTest erfolgreich: x9 ist größer als 5.
    lea rsi, [str_42_1]
    call print_string

    # Print str_value: \n\033[0m
    lea rsi, [str_42_2]
    call print_string

    jmp else_end_9

else_start_9:
    # Print str_value: \033[1m\033[31m
    lea rsi, [str_43_0]
    call print_string

    # Print str_value: \tTest fehlgeschlagen: x9 ist nicht größer als 5.
    lea rsi, [str_43_1]
    call print_string

    # Print str_value: \n\033[0m
    lea rsi, [str_43_2]
    call print_string


else_end_9:
    # Print str_value: \n---------------------------------------------------------------------------------------
    lea rsi, [str_44_0]
    call print_string

    # Print str_value: \033[1m\033[34m
    lea rsi, [str_45_0]
    call print_string

    # Print str_value: \n\t\tTest 11: Verschachtelte If-Else mit Array-Iteration\n
    lea rsi, [str_45_1]
    call print_string

    # Print str_value: \n\033[0m
    lea rsi, [str_45_2]
    call print_string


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
if_start_10:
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
	je if_body_10
	jmp else_start_10

if_body_10:

# If Else Statement
if_start_11:
	# Value(variable='Value(array='expected_divisibility', array_index=x11)')
	mov rdx, [x11]
	 movzx rax, byte ptr [expected_divisibility + rdx]
	
	test rax, rax
	jnz if_body_11
	jmp else_start_11

if_body_11:
    # Print str_value: \033[1m\033[32m
    lea rsi, [str_46_0]
    call print_string

    # Print str_value: \tTest erfolgreich: Element 
    lea rsi, [str_46_1]
    call print_string

    mov rdx, [x11]
    mov rcx, [a_1_to_11 + rdx * 8]
    mov rsi, [rcx]
    call print_integer

    # Print str_value:  mit Index 
    lea rsi, [str_46_3]
    call print_string

    # Print variable_value: x11
    mov rsi, [x11]
    call print_integer

    # Print str_value:  ist durch 20 teilbar.\n\033[0m
    lea rsi, [str_46_5]
    call print_string

    jmp else_end_11

else_start_11:
    # Print str_value: \033[1m\033[31m
    lea rsi, [str_47_0]
    call print_string

    # Print str_value: \Test fehlgeschlagen: Element 
    lea rsi, [str_47_1]
    call print_string

    mov rdx, [x11]
    mov rcx, [a_1_to_11 + rdx * 8]
    mov rsi, [rcx]
    call print_integer

    # Print str_value:  mit Index 
    lea rsi, [str_47_3]
    call print_string

    # Print variable_value: x11
    mov rsi, [x11]
    call print_integer

    # Print str_value:  sollte nicht durch 20 teilbar sein.\n\033[0m
    lea rsi, [str_47_5]
    call print_string


else_end_11:
    jmp else_end_10

else_start_10:

# If Else Statement
if_start_12:
	# UnaryOperation(operator='!', operand=Value(array='expected_divisibility', array_index=x11))
	mov rdx, [x11]
	 movzx rax, byte ptr [expected_divisibility + rdx]
	
	test rax, rax
	jz if_body_12
	jmp else_start_12

if_body_12:
    # Print str_value: \033[1m\033[32m
    lea rsi, [str_48_0]
    call print_string

    # Print str_value: \tTest erfolgreich: Element 
    lea rsi, [str_48_1]
    call print_string

    mov rdx, [x11]
    mov rcx, [a_1_to_11 + rdx * 8]
    mov rsi, [rcx]
    call print_integer

    # Print str_value:  mit Index 
    lea rsi, [str_48_3]
    call print_string

    # Print variable_value: x11
    mov rsi, [x11]
    call print_integer

    # Print str_value:  ist nicht durch 20 teilbar.\n\033[0m
    lea rsi, [str_48_5]
    call print_string

    jmp else_end_12

else_start_12:
    # Print str_value: \033[1m\033[31m
    lea rsi, [str_49_0]
    call print_string

    # Print str_value: \Test fehlgeschlagen: Element 
    lea rsi, [str_49_1]
    call print_string

    mov rdx, [x11]
    mov rcx, [a_1_to_11 + rdx * 8]
    mov rsi, [rcx]
    call print_integer

    # Print str_value:  mit Index 
    lea rsi, [str_49_3]
    call print_string

    # Print variable_value: x11
    mov rsi, [x11]
    call print_integer

    # Print str_value:  sollte durch 20 teilbar sein.\n\033[0m
    lea rsi, [str_49_5]
    call print_string


else_end_12:

else_end_10:
    mov rax, [x11]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [x11], rax
	jmp while_start_8

while_end_8:
    # Print str_value: \n---------------------------------------------------------------------------------------
    lea rsi, [str_50_0]
    call print_string

    # Print str_value: \033[1m\033[34m
    lea rsi, [str_51_0]
    call print_string

    # Print str_value: \n\t\tTest 12: Komplexe Bedingungen und Array-Updates\n
    lea rsi, [str_51_1]
    call print_string

    # Print str_value: \n\033[0m
    lea rsi, [str_51_2]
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
if_start_13:
	# RelationalOperation(operator='>')
	# left=Value(array='a_1_to_12', array_index=z12)
	# left=Value(int_value=30)
	mov rdx, [z12]
	 mov rcx, [a_1_to_12 + rdx * 8]
	 mov rax, [rcx]

	mov rbx, 30
	cmp rax, rbx
	jg if_body_13
	jmp else_start_13

if_body_13:
    # Print str_value: \tElement 
    lea rsi, [str_52_0]
    call print_string

    # Print variable_value: z12
    mov rsi, [z12]
    call print_integer

    # Print str_value:  ist größer als 30 und wird um 10 verringert.\n
    lea rsi, [str_52_2]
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
    jmp else_end_13

else_start_13:
    # Print str_value: \tElement 
    lea rsi, [str_53_0]
    call print_string

    # Print variable_value: z12
    mov rsi, [z12]
    call print_integer

    # Print str_value:  ist nicht größer als 30 und wird um 10 erhöht.\n
    lea rsi, [str_53_2]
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

else_end_13:
    mov rax, [z12]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [z12], rax
	jmp while_start_9

while_end_9:

# If Else Statement
if_start_14:
	# Value(variable='Value(variable='expected_0')')
	mov rax, [expected_0]
	test rax, rax
	jz  else_start_14

	# Value(variable='Value(variable='expected_1')')
	mov rax, [expected_1]
	test rax, rax
	jz  else_start_14

	# Value(variable='Value(variable='expected_2')')
	mov rax, [expected_2]
	test rax, rax
	jz  else_start_14

	# Value(variable='Value(variable='expected_3')')
	mov rax, [expected_3]
	test rax, rax
	jz  else_start_14

	# Value(variable='Value(variable='expected_4')')
	mov rax, [expected_4]
	test rax, rax
	jnz if_body_14
	jmp else_start_14

if_body_14:
    # Print str_value: \033[1m\033[32m
    lea rsi, [str_54_0]
    call print_string

    # Print str_value: \tTest erfolgreich: Alle Updates korrekt durchgeführt.\n\033[0m
    lea rsi, [str_54_1]
    call print_string

    jmp else_end_14

else_start_14:
    # Print str_value: \033[1m\033[31m
    lea rsi, [str_55_0]
    call print_string

    # Print str_value: \tTest fehlgeschlagen: Fehler bei der Durchführung der Updates.\n\033[0m
    lea rsi, [str_55_1]
    call print_string


else_end_14:
    # Print str_value: \n---------------------------------------------------------------------------------------
    lea rsi, [str_56_0]
    call print_string

    # Print str_value: \033[1m\033[34m
    lea rsi, [str_57_0]
    call print_string

    # Print str_value: \n\t\tTest 13: Summe der ersten n natürlichen Zahlen\n
    lea rsi, [str_57_1]
    call print_string

    # Print str_value: \n\033[0m
    lea rsi, [str_57_2]
    call print_string


#Berechnung des Ausdrucks
expected_sum_calc:
    mov rax, [n]
    push rax
    mov rax, [n]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov rbx, rax
    pop rax
    imul rax, rbx
    push rax
    mov rax, 2
    mov rbx, rax
    pop rax
    cqo
    idiv rbx
    mov [expected_sum], rax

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
    # Print str_value: \tDie Summe der ersten 
    lea rsi, [str_58_0]
    call print_string

    # Print variable_value: n
    mov rsi, [n]
    call print_integer

    # Print str_value:  natürlichen Zahlen ist: 
    lea rsi, [str_58_2]
    call print_string

    # Print variable_value: sum
    mov rsi, [sum]
    call print_integer

    # Print str_value: \n
    lea rsi, [str_58_4]
    call print_string


# If Else Statement
if_start_15:
	# RelationalOperation(operator='==')
	# left=Value(variable='sum')
	# left=Value(variable='expected_sum')
	mov rax, [sum]
	mov rbx, [expected_sum]
	cmp rax, rbx
	je if_body_15
	jmp else_start_15

if_body_15:
    # Print str_value: \033[1m\033[32m
    lea rsi, [str_59_0]
    call print_string

    # Print str_value: \tTest erfolgreich: Die berechnete Summe ist korrekt.\n\033[0m
    lea rsi, [str_59_1]
    call print_string

    jmp else_end_15

else_start_15:
    # Print str_value: \033[1m\033[31m
    lea rsi, [str_60_0]
    call print_string

    # Print str_value: \tTest fehlgeschlagen: Erwartete Summe war 
    lea rsi, [str_60_1]
    call print_string

    # Print variable_value: expected_sum
    mov rsi, [expected_sum]
    call print_integer

    # Print str_value: , erreicht wurde 
    lea rsi, [str_60_3]
    call print_string

    # Print variable_value: sum
    mov rsi, [sum]
    call print_integer

    # Print str_value: \n\033[0m
    lea rsi, [str_60_5]
    call print_string


else_end_15:
    # Print str_value: \n---------------------------------------------------------------------------------------
    lea rsi, [str_61_0]
    call print_string

    # Print str_value: \033[1m\033[34m
    lea rsi, [str_62_0]
    call print_string

    # Print str_value: \n\t\tTest 14: Klassischer Euklidischer Algorithmus (iterativ)\n
    lea rsi, [str_62_1]
    call print_string

    # Print str_value: \n\033[0m
    lea rsi, [str_62_2]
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
if_start_16:
	# RelationalOperation(operator='>')
	# left=Value(variable='a_classic_iterative')
	# left=Value(variable='b_classic_iterative')
	mov rax, [a_classic_iterative]
	mov rbx, [b_classic_iterative]
	cmp rax, rbx
	jg if_body_16
	jmp else_start_16

if_body_16:
    mov rax, [a_classic_iterative]
    push rax
    mov rax, [b_classic_iterative]
    mov rcx, rax
    pop rax
    sub rax, rcx
    mov [a_classic_iterative], rax
    jmp else_end_16

else_start_16:
    mov rax, [b_classic_iterative]
    push rax
    mov rax, [a_classic_iterative]
    mov rcx, rax
    pop rax
    sub rax, rcx
    mov [b_classic_iterative], rax

else_end_16:
	jmp while_start_11

while_end_11:
    # Print str_value: \tGCD (klassisch, iterativ) von 18 und 48 ist: 
    lea rsi, [str_63_0]
    call print_string

    # Print variable_value: a_classic_iterative
    mov rsi, [a_classic_iterative]
    call print_integer

    # Print str_value: \n
    lea rsi, [str_63_2]
    call print_string


# If Else Statement
if_start_17:
	# RelationalOperation(operator='==')
	# left=Value(variable='a_classic_iterative')
	# left=Value(variable='expected_gcd')
	mov rax, [a_classic_iterative]
	mov rbx, [expected_gcd]
	cmp rax, rbx
	je if_body_17
	jmp else_start_17

if_body_17:
    # Print str_value: \033[1m\033[32m
    lea rsi, [str_64_0]
    call print_string

    # Print str_value: \tTest erfolgreich: Der GCD ist korrekt und beträgt 
    lea rsi, [str_64_1]
    call print_string

    # Print variable_value: a_classic_iterative
    mov rsi, [a_classic_iterative]
    call print_integer

    # Print str_value: \n\033[0m
    lea rsi, [str_64_3]
    call print_string

    jmp else_end_17

else_start_17:
    # Print str_value: \033[1m\033[31m
    lea rsi, [str_65_0]
    call print_string

    # Print str_value: \tTest fehlgeschlagen: Erwarteter GCD war 
    lea rsi, [str_65_1]
    call print_string

    # Print variable_value: expected_gcd
    mov rsi, [expected_gcd]
    call print_integer

    # Print str_value: , erreicht wurde 
    lea rsi, [str_65_3]
    call print_string

    # Print variable_value: a_classic_iterative
    mov rsi, [a_classic_iterative]
    call print_integer

    # Print str_value: \n\033[0m
    lea rsi, [str_65_5]
    call print_string


else_end_17:
    # Print str_value: \n---------------------------------------------------------------------------------------
    lea rsi, [str_66_0]
    call print_string

    # Print str_value: \033[1m\033[34m
    lea rsi, [str_67_0]
    call print_string

    # Print str_value: \n\t\tTest 15: Extended Euklidischer Algorithmus (iterativ)\n
    lea rsi, [str_67_1]
    call print_string

    # Print str_value: \n\033[0m
    lea rsi, [str_67_2]
    call print_string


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
    # Print str_value: \tGCD (extended, iterativ) von 18 und 48 ist: 
    lea rsi, [str_68_0]
    call print_string

    # Print variable_value: a_extended_iterative
    mov rsi, [a_extended_iterative]
    call print_integer

    # Print str_value: \n
    lea rsi, [str_68_2]
    call print_string


# If Else Statement
if_start_18:
	# RelationalOperation(operator='==')
	# left=Value(variable='a_extended_iterative')
	# left=Value(variable='expected_gcd_extended')
	mov rax, [a_extended_iterative]
	mov rbx, [expected_gcd_extended]
	cmp rax, rbx
	je if_body_18
	jmp else_start_18

if_body_18:
    # Print str_value: \033[1m\033[32m
    lea rsi, [str_69_0]
    call print_string

    # Print str_value: \tTest erfolgreich: Der GCD ist korrekt und beträgt 
    lea rsi, [str_69_1]
    call print_string

    # Print variable_value: a_extended_iterative
    mov rsi, [a_extended_iterative]
    call print_integer

    # Print str_value: \n\033[0m
    lea rsi, [str_69_3]
    call print_string

    jmp else_end_18

else_start_18:
    # Print str_value: \033[1m\033[31m
    lea rsi, [str_70_0]
    call print_string

    # Print str_value: \tTest fehlgeschlagen: Erwarteter GCD war 
    lea rsi, [str_70_1]
    call print_string

    # Print variable_value: expected_gcd_extended
    mov rsi, [expected_gcd_extended]
    call print_integer

    # Print str_value: , erreicht wurde 
    lea rsi, [str_70_3]
    call print_string

    # Print variable_value: a_extended_iterative
    mov rsi, [a_extended_iterative]
    call print_integer

    # Print str_value: \n\033[0m
    lea rsi, [str_70_5]
    call print_string


else_end_18:
    # Print str_value: \n---------------------------------------------------------------------------------------
    lea rsi, [str_71_0]
    call print_string

    # Print str_value: \033[1m\033[34m
    lea rsi, [str_72_0]
    call print_string

    # Print str_value: \n\t\tTest 18: Einfacher Primzahltest mit while Schleife\n
    lea rsi, [str_72_1]
    call print_string

    # Print str_value: \n\033[0m
    lea rsi, [str_72_2]
    call print_string


# While-Loop Statement
while_start_13:
	# RelationalOperation(operator='<=')
	# left=ArithmeticOperation(left=Value(variable='i_test1'), operator='*', right=Value(variable='i_test1'))
	# left=Value(variable='i_test1')
	mov rax, [i_test1]
	push rax  # Save left result on stack
	# right=Value(variable='i_test1')
	mov rax, [i_test1]
	mov rbx, rax  # Move right result into rbx
	pop rax  # Restore left result into rax
	# (operator='*')
	imul rax, rbx  # Multiply left by right
	# right=Value(variable='n_test1')
	mov rbx, [n_test1]
	cmp rax, rbx
	jle while_body_13
	jmp while_end_13

while_body_13:

# Simple If Statement
if_start_19:
	# RelationalOperation(operator='==')
	# left=ArithmeticOperation(left=Value(variable='n_test1'), operator='%', right=Value(variable='i_test1'))
	# left=Value(variable='n_test1')
	mov rax, [n_test1]
	push rax  # Save left result on stack
	# right=Value(variable='i_test1')
	mov rax, [i_test1]
	mov rbx, rax  # Move right result into rbx
	pop rax  # Restore left result into rax
	# (operator='%')
	cqo  # Sign-extend rax into rdx:rax for division
	idiv rbx  # Divide rax by rbx
	mov rax, rdx  # Move remainder from rdx to rax
	# right=Value(int_value=0)
	mov rbx, 0
	cmp rax, rbx
	je if_body_19
	jmp if_end_19

if_body_19:
    mov rax, 0
    mov [is_prime], rax
	# break_statement
	jmp while_end_13

if_end_19:
    mov rax, [i_test1]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [i_test1], rax
	jmp while_start_13

while_end_13:

# If Else Statement
if_start_20:
	# RelationalOperation(operator='==')
	# left=Value(variable='is_prime')
	# left=Value(int_value=1)
	mov rax, [is_prime]
	mov rbx, 1
	cmp rax, rbx
	je if_body_20
	jmp else_start_20

if_body_20:
    # Print str_value: \033[1m\033[32m
    lea rsi, [str_73_0]
    call print_string

    # Print str_value: \tTest erfolgreich: Die Zahl 
    lea rsi, [str_73_1]
    call print_string

    # Print variable_value: n_test1
    mov rsi, [n_test1]
    call print_integer

    # Print str_value:  ist eine Primzahl.\n\033[0m
    lea rsi, [str_73_3]
    call print_string

    jmp else_end_20

else_start_20:
    # Print str_value: \033[1m\033[31m
    lea rsi, [str_74_0]
    call print_string

    # Print str_value: \tTest fehlgeschlagen: Die Zahl 
    lea rsi, [str_74_1]
    call print_string

    # Print variable_value: n_test1
    mov rsi, [n_test1]
    call print_integer

    # Print str_value:  ist keine Primzahl.\n\033[0m
    lea rsi, [str_74_3]
    call print_string


else_end_20:
    # Print str_value: \n---------------------------------------------------------------------------------------
    lea rsi, [str_75_0]
    call print_string

    # Print str_value: \033[1m\033[34m
    lea rsi, [str_76_0]
    call print_string

    # Print str_value: \n\t\tSieb des Eratosthenes in B-Minor\n
    lea rsi, [str_76_1]
    call print_string

    # Print str_value: \n\033[0m
    lea rsi, [str_76_2]
    call print_string


# While-Loop Statement
while_start_14:
	# RelationalOperation(operator='<')
	# left=Value(variable='index')
	# left=Value(int_value=100)
	mov rax, [index]
	mov rbx, 100
	cmp rax, rbx
	jl while_body_14
	jmp while_end_14

while_body_14:
    # Array_Single_Value_Assignment
    # Array_name= feld, Array_type=.integer_space_array, Variable_index= index, Value= {'variable': 'index'}
    mov rdx, [index]
    lea r11, [feld + rdx * 8]
    mov rax, [index]
    mov [r11], rax

    mov rax, [index]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [index], rax
	jmp while_start_14

while_end_14:

# While-Loop Statement
while_start_15:
	# RelationalOperation(operator='<')
	# left=Value(variable='primzahl')
	# left=Value(int_value=10)
	mov rax, [primzahl]
	mov rbx, 10
	cmp rax, rbx
	jl while_body_15
	jmp while_end_15

while_body_15:
    mov rax, 2
    push rax
    mov rax, [primzahl]
    mov rbx, rax
    pop rax
    imul rax, rbx
    mov [vielfaches], rax

# While-Loop Statement
while_start_16:
	# RelationalOperation(operator='<')
	# left=Value(variable='vielfaches')
	# left=Value(int_value=100)
	mov rax, [vielfaches]
	mov rbx, 100
	cmp rax, rbx
	jl while_body_16
	jmp while_end_16

while_body_16:
    # Array_Single_Value_Assignment
    # Array_name= feld, Array_type=.integer_space_array, Variable_index= vielfaches, Value= {'int_value': '0'}
    mov rdx, [vielfaches]
    lea r11, [feld + rdx * 8]
    mov rax, 0
    mov [r11], rax

    mov rax, [vielfaches]
    push rax
    mov rax, [primzahl]
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [vielfaches], rax
	jmp while_start_16

while_end_16:
    mov rax, [primzahl]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [primzahl], rax

# While-Loop Statement
while_start_17:
    mov rdx, [primzahl]
    lea rcx, [feld + rdx * 8]	 # ; Lade die Adresse des Index-Elements in rcx
    mov rax, [rcx]
	# RelationalOperation(operator='<')
	# left=Value(variable='primzahl')
	# left=Value(int_value=100)
	mov rax, [primzahl]
	mov rbx, 100
	cmp rax, rbx
	jg while_end_17

	# RelationalOperation(operator='==')
	# left=Value(array='feld', array_index=primzahl)
	# left=Value(int_value=0)
	
	mov rbx, 0
	cmp rax, rbx
	je while_body_17
	jmp while_end_17

while_body_17:
    mov rax, [primzahl]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [primzahl], rax
	jmp while_start_17

while_end_17:
	jmp while_start_15

while_end_15:
    # Print str_value: \tPrimzahlen von 2 bis 99:\n\t
    lea rsi, [str_77_0]
    call print_string

    mov rax, 2
    mov [index], rax

# While-Loop Statement
while_start_18:
	# RelationalOperation(operator='<')
	# left=Value(variable='index')
	# left=Value(int_value=100)
	mov rax, [index]
	mov rbx, 100
	cmp rax, rbx
	jl while_body_18
	jmp while_end_18

while_body_18:

# Simple If Statement
if_start_21:
    mov rdx, [index]
    lea rcx, [feld + rdx * 8]	 # ; Lade die Adresse des Index-Elements in rcx
    mov rax, [rcx]
	# RelationalOperation(operator='!=')
	# left=Value(array='feld', array_index=index)
	# left=Value(int_value=0)
	
	mov rbx, 0
	cmp rax, rbx
	jne if_body_21
	jmp if_end_21

if_body_21:
    mov rdx, [index]
    mov rcx, [feld + rdx * 8]
    lea rsi, [rcx]
    call print_integer

    # Print str_value:  
    lea rsi, [str_78_1]
    call print_string


if_end_21:
    mov rax, [index]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [index], rax
	jmp while_start_18

while_end_18:
    # Print str_value: \n\033[0m
    lea rsi, [str_79_0]
    call print_string

    # Print str_value: \n---------------------------------------------------------------------------------------\n
    lea rsi, [str_80_0]
    call print_string

    # Print str_value: \t\t\033[1m\033[34m
    lea rsi, [str_81_0]
    call print_string

    # Print str_value: Sieb des Eratosthenes - Erweiterte Version\n
    lea rsi, [str_81_1]
    call print_string

    # Print str_value: \033[0m\n
    lea rsi, [str_81_2]
    call print_string


# While-Loop Statement
while_start_19:
	# RelationalOperation(operator='<')
	# left=Value(variable='index_eratosthenes')
	# left=Value(variable='grenze_eratosthenes')
	mov rax, [index_eratosthenes]
	mov rbx, [grenze_eratosthenes]
	cmp rax, rbx
	jl while_body_19
	jmp while_end_19

while_body_19:
    # Array_Single_Value_Assignment
    # Array_name= feld_eratosthenes, Array_type=.integer_space_array, Variable_index= index_eratosthenes, Value= {'variable': 'index_eratosthenes'}
    mov rdx, [index_eratosthenes]
    lea r11, [feld_eratosthenes + rdx * 8]
    mov rax, [index_eratosthenes]
    mov [r11], rax

    mov rax, [index_eratosthenes]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [index_eratosthenes], rax
	jmp while_start_19

while_end_19:

# While-Loop Statement
while_start_20:
	# RelationalOperation(operator='<=')
	# left=Value(variable='primzahl_eratosthenes')
	# left=Value(variable='sqrt_grenze_eratosthenes')
	mov rax, [primzahl_eratosthenes]
	mov rbx, [sqrt_grenze_eratosthenes]
	cmp rax, rbx
	jle while_body_20
	jmp while_end_20

while_body_20:
    mov rax, 2
    push rax
    mov rax, [primzahl_eratosthenes]
    mov rbx, rax
    pop rax
    imul rax, rbx
    mov [vielfaches_eratosthenes], rax

# While-Loop Statement
while_start_21:
	# RelationalOperation(operator='<')
	# left=Value(variable='vielfaches_eratosthenes')
	# left=Value(variable='grenze_eratosthenes')
	mov rax, [vielfaches_eratosthenes]
	mov rbx, [grenze_eratosthenes]
	cmp rax, rbx
	jl while_body_21
	jmp while_end_21

while_body_21:
    # Array_Single_Value_Assignment
    # Array_name= feld_eratosthenes, Array_type=.integer_space_array, Variable_index= vielfaches_eratosthenes, Value= {'int_value': '0'}
    mov rdx, [vielfaches_eratosthenes]
    lea r11, [feld_eratosthenes + rdx * 8]
    mov rax, 0
    mov [r11], rax

    mov rax, [vielfaches_eratosthenes]
    push rax
    mov rax, [primzahl_eratosthenes]
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [vielfaches_eratosthenes], rax
	jmp while_start_21

while_end_21:
    mov rax, [primzahl_eratosthenes]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [primzahl_eratosthenes], rax

# While-Loop Statement
while_start_22:
    mov rdx, [primzahl_eratosthenes]
    lea rcx, [feld_eratosthenes + rdx * 8]	 # ; Lade die Adresse des Index-Elements in rcx
    mov rax, [rcx]
	# RelationalOperation(operator='<')
	# left=Value(variable='primzahl_eratosthenes')
	# left=Value(variable='grenze_eratosthenes')
	mov rax, [primzahl_eratosthenes]
	mov rbx, [grenze_eratosthenes]
	cmp rax, rbx
	jg while_end_22

	# RelationalOperation(operator='==')
	# left=Value(array='feld_eratosthenes', array_index=primzahl_eratosthenes)
	# left=Value(int_value=0)
	
	mov rbx, 0
	cmp rax, rbx
	je while_body_22
	jmp while_end_22

while_body_22:
    mov rax, [primzahl_eratosthenes]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [primzahl_eratosthenes], rax
	jmp while_start_22

while_end_22:
	jmp while_start_20

while_end_20:
    # Print str_value: \t\033[1m\033[44m\033[97m
    lea rsi, [str_82_0]
    call print_string

    # Print str_value: \t\t\t\t\t\tPrimzahlen bis 
    lea rsi, [str_82_1]
    call print_string

    # Print variable_value: grenze_eratosthenes
    mov rsi, [grenze_eratosthenes]
    call print_integer

    # Print str_value: \t\t\t\t
    lea rsi, [str_82_3]
    call print_string

    # Print str_value:           
    lea rsi, [str_82_4]
    call print_string

    # Print str_value: \033[0m\n
    lea rsi, [str_82_5]
    call print_string

    # Print str_value: \t\t
    lea rsi, [str_83_0]
    call print_string

    # Print str_value: \033[1m\033[47m\033[34m
    lea rsi, [str_83_1]
    call print_string

    # Print variable: long_line
    lea rsi, [long_line]		# Lade die Adresse des Strings in RSI
    call print_string

    # Print str_value: \033[0m\n
    lea rsi, [str_83_3]
    call print_string

    # Print str_value: \t\t
    lea rsi, [str_84_0]
    call print_string

    # Print str_value: \033[1m\033[44m\033[97m 
    lea rsi, [str_84_1]
    call print_string


# While-Loop Statement
while_start_23:
	# RelationalOperation(operator='<')
	# left=Value(variable='i')
	# left=Value(variable='spalten')
	mov rax, [i]
	mov rbx, [spalten]
	cmp rax, rbx
	jl while_body_23
	jmp while_end_23

while_body_23:

# If Else Statement
if_start_22:
	# RelationalOperation(operator='<')
	# left=Value(variable='i')
	# right=ArithmeticOperation(left=Value(variable='spalten'), operator='-', right=Value(int_value=1))
	# left=Value(variable='spalten')
	mov rax, [spalten]
	push rax  # Save left result on stack
	# right=Value(int_value=1)
	mov rax, 1
	mov rbx, rax  # Move right result into rbx
	pop rax  # Restore left result into rax
	# (operator='-')
	sub rax, rbx  # Subtract right from left
	mov rbx, [i]
	cmp rbx, rax
	jl if_body_22
	jmp else_start_22

if_body_22:
    # Print str_value: \033[1m\033[44m\033[97m
    lea rsi, [str_85_0]
    call print_string

    # Print str_value: Index\tPrimzahl
    lea rsi, [str_85_1]
    call print_string

    # Print str_value: \t
    lea rsi, [str_85_2]
    call print_string

    jmp else_end_22

else_start_22:
    # Print str_value: \033[1m\033[44m\033[97m
    lea rsi, [str_86_0]
    call print_string

    # Print str_value: Index\tPrimzahl
    lea rsi, [str_86_1]
    call print_string


else_end_22:
    mov rax, [i]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [i], rax
	jmp while_start_23

while_end_23:
    # Print str_value:  \033[0m\n
    lea rsi, [str_87_0]
    call print_string

    # Print str_value: \t\t\033[47m\033[30m
    lea rsi, [str_88_0]
    call print_string

    # Print variable: long_line
    lea rsi, [long_line]		# Lade die Adresse des Strings in RSI
    call print_string

    # Print str_value: \033[0m\n
    lea rsi, [str_88_2]
    call print_string


# While-Loop Statement
while_start_24:
	# RelationalOperation(operator='<')
	# left=Value(variable='index_ausgabe')
	# left=Value(variable='grenze_eratosthenes')
	mov rax, [index_ausgabe]
	mov rbx, [grenze_eratosthenes]
	cmp rax, rbx
	jl while_body_24
	jmp while_end_24

while_body_24:

# Simple If Statement
if_start_23:
    mov rdx, [index_ausgabe]
    lea rcx, [feld_eratosthenes + rdx * 8]	 # ; Lade die Adresse des Index-Elements in rcx
    mov rax, [rcx]
	# RelationalOperation(operator='!=')
	# left=Value(array='feld_eratosthenes', array_index=index_ausgabe)
	# left=Value(int_value=0)
	
	mov rbx, 0
	cmp rax, rbx
	jne if_body_23
	jmp if_end_23

if_body_23:

# Simple If Statement
if_start_24:
	# RelationalOperation(operator='==')
	# left=ArithmeticOperation(left=Value(variable='line_count_eratosthenes'), operator='%', right=Value(variable='spalten'))
	# left=Value(variable='line_count_eratosthenes')
	mov rax, [line_count_eratosthenes]
	push rax  # Save left result on stack
	# right=Value(variable='spalten')
	mov rax, [spalten]
	mov rbx, rax  # Move right result into rbx
	pop rax  # Restore left result into rax
	# (operator='%')
	cqo  # Sign-extend rax into rdx:rax for division
	idiv rbx  # Divide rax by rbx
	mov rax, rdx  # Move remainder from rdx to rax
	# right=Value(int_value=0)
	mov rbx, 0
	cmp rax, rbx
	je if_body_24
	jmp if_end_24

if_body_24:
    # Print str_value: \t\t
    lea rsi, [str_89_0]
    call print_string

    # Print str_value: \033[1;5;33;42m
    lea rsi, [str_89_1]
    call print_string

    # Print str_value:    
    lea rsi, [str_89_2]
    call print_string


if_end_24:
    # Print variable_value: index_ausgabe
    mov rsi, [index_ausgabe]
    call print_integer

    # Print str_value: \t  
    lea rsi, [str_90_1]
    call print_string

    mov rdx, [index_ausgabe]
    mov rcx, [feld_eratosthenes + rdx * 8]
    lea rsi, [rcx]
    call print_integer

    # Print str_value: \t
    lea rsi, [str_90_3]
    call print_string


# If Else Statement
if_start_25:
	# RelationalOperation(operator='==')
	# left=ArithmeticOperation(left=ArithmeticOperation(left=Value(variable='line_count_eratosthenes'), operator='+', right=Value(int_value=1)), operator='%', right=Value(variable='spalten'))
	# left=ArithmeticOperation(left=Value(variable='line_count_eratosthenes'), operator='+', right=Value(int_value=1))
	# left=Value(variable='line_count_eratosthenes')
	mov rax, [line_count_eratosthenes]
	push rax  # Save left result on stack
	# right=Value(int_value=1)
	mov rax, 1
	mov rbx, rax  # Move right result into rbx
	pop rax  # Restore left result into rax
	# (operator='+')
	add rax, rbx  # Add right to left
	push rax  # Save left result on stack
	# right=Value(variable='spalten')
	mov rax, [spalten]
	mov rbx, rax  # Move right result into rbx
	pop rax  # Restore left result into rax
	# (operator='%')
	cqo  # Sign-extend rax into rdx:rax for division
	idiv rbx  # Divide rax by rbx
	mov rax, rdx  # Move remainder from rdx to rax
	# right=Value(int_value=0)
	mov rbx, 0
	cmp rax, rbx
	je if_body_25
	jmp else_start_25

if_body_25:
    # Print str_value:  \033[0m
    lea rsi, [str_91_0]
    call print_string

    # Print str_value: \n\t\t\033[47m\033[37m
    lea rsi, [str_92_0]
    call print_string

    # Print variable: long_line
    lea rsi, [long_line]		# Lade die Adresse des Strings in RSI
    call print_string

    # Print str_value: \033[0m\n
    lea rsi, [str_92_2]
    call print_string

    jmp else_end_25

else_start_25:
    # Print str_value:   \t  
    lea rsi, [str_93_0]
    call print_string


else_end_25:
    mov rax, [prim_count_eratosthenes]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [prim_count_eratosthenes], rax
    mov rax, [line_count_eratosthenes]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [line_count_eratosthenes], rax

if_end_23:
    mov rax, [index_ausgabe]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [index_ausgabe], rax
	jmp while_start_24

while_end_24:

# Simple If Statement
if_start_26:
	# RelationalOperation(operator='!=')
	# left=ArithmeticOperation(left=Value(variable='line_count_eratosthenes'), operator='%', right=Value(variable='spalten'))
	# left=Value(variable='line_count_eratosthenes')
	mov rax, [line_count_eratosthenes]
	push rax  # Save left result on stack
	# right=Value(variable='spalten')
	mov rax, [spalten]
	mov rbx, rax  # Move right result into rbx
	pop rax  # Restore left result into rax
	# (operator='%')
	cqo  # Sign-extend rax into rdx:rax for division
	idiv rbx  # Divide rax by rbx
	mov rax, rdx  # Move remainder from rdx to rax
	# right=Value(int_value=0)
	mov rbx, 0
	cmp rax, rbx
	jne if_body_26
	jmp if_end_26

if_body_26:

# While-Loop Statement
while_start_25:
	# RelationalOperation(operator='!=')
	# left=ArithmeticOperation(left=Value(variable='line_count_eratosthenes'), operator='%', right=Value(variable='spalten'))
	# left=Value(variable='line_count_eratosthenes')
	mov rax, [line_count_eratosthenes]
	push rax  # Save left result on stack
	# right=Value(variable='spalten')
	mov rax, [spalten]
	mov rbx, rax  # Move right result into rbx
	pop rax  # Restore left result into rax
	# (operator='%')
	cqo  # Sign-extend rax into rdx:rax for division
	idiv rbx  # Divide rax by rbx
	mov rax, rdx  # Move remainder from rdx to rax
	# right=Value(int_value=0)
	mov rbx, 0
	cmp rax, rbx
	jne while_body_25
	jmp while_end_25

while_body_25:
    # Print str_value: \033[47m\033[30m \t\t 
    lea rsi, [str_94_0]
    call print_string

    mov rax, [line_count_eratosthenes]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [line_count_eratosthenes], rax
	jmp while_start_25

while_end_25:
    # Print str_value: \033[47m\033[30m\n---------------------------------------------------------------\033[0m\n
    lea rsi, [str_95_0]
    call print_string


if_end_26:
    # Print str_value: \t\033[1m\033[44m\033[37m
    lea rsi, [str_96_0]
    call print_string

    # Print str_value: \t\t\t\t\t
    lea rsi, [str_96_1]
    call print_string

    # Print str_value: Anzahl der gefundenen Primzahlen: 
    lea rsi, [str_96_2]
    call print_string

    # Print variable_value: prim_count_eratosthenes
    mov rsi, [prim_count_eratosthenes]
    call print_integer

    # Print str_value: \t\t\t\t
    lea rsi, [str_96_4]
    call print_string

    # Print str_value:   
    lea rsi, [str_96_5]
    call print_string

    # Print str_value: \033[0m\n
    lea rsi, [str_96_6]
    call print_string

    # Print str_value: \n\nAnzahl der gefundenen Primzahlen: 
    lea rsi, [str_97_0]
    call print_string

    # Print variable_value: prim_count_eratosthenes
    mov rsi, [prim_count_eratosthenes]
    call print_integer

    # Print str_value: \n
    lea rsi, [str_97_2]
    call print_string

    # Print str_value: Primzahlzwillinge:\n
    lea rsi, [str_98_0]
    call print_string


# While-Loop Statement
while_start_26:
	# RelationalOperation(operator='<')
	# left=Value(variable='index_zwillinge')
	# right=ArithmeticOperation(left=Value(variable='grenze_eratosthenes'), operator='-', right=Value(int_value=2))
	# left=Value(variable='grenze_eratosthenes')
	mov rax, [grenze_eratosthenes]
	push rax  # Save left result on stack
	# right=Value(int_value=2)
	mov rax, 2
	mov rbx, rax  # Move right result into rbx
	pop rax  # Restore left result into rax
	# (operator='-')
	sub rax, rbx  # Subtract right from left
	mov rbx, [index_zwillinge]
	cmp rbx, rax
	jl while_body_26
	jmp while_end_26

while_body_26:

# Simple If Statement
if_start_27:
    mov rdx, [index_zwillinge]
    lea rcx, [feld_eratosthenes + rdx * 8]	 # ; Lade die Adresse des Index-Elements in rcx
    mov rax, [rcx]
    mov rdx, [index_zwillinge_plus_2]
    lea rcx, [feld_eratosthenes + rdx * 8]	 # ; Lade die Adresse des Index-Elements in rcx
    mov rax, [rcx]
	# RelationalOperation(operator='!=')
	# left=Value(array='feld_eratosthenes', array_index=index_zwillinge)
	# left=Value(int_value=0)
	
	mov rbx, 0
	cmp rax, rbx
	je if_end_27

	# RelationalOperation(operator='!=')
	# left=Value(array='feld_eratosthenes', array_index=index_zwillinge_plus_2)
	# left=Value(int_value=0)
	
	mov rbx, 0
	cmp rax, rbx
	jne if_body_27
	jmp if_end_27

if_body_27:
    mov rdx, [index_zwillinge]
    mov rcx, [feld_eratosthenes + rdx * 8]
    lea rsi, [rcx]
    call print_integer

    # Print str_value: -
    lea rsi, [str_99_1]
    call print_string

    mov rdx, [index_zwillinge_plus_2]
    mov rcx, [feld_eratosthenes + rdx * 8]
    lea rsi, [rcx]
    call print_integer

    # Print str_value:  
    lea rsi, [str_99_3]
    call print_string

    mov rax, [twin_count_eratosthenes]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [twin_count_eratosthenes], rax

if_end_27:
    mov rax, [index_zwillinge]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [index_zwillinge], rax
    mov rax, [index_zwillinge]
    push rax
    mov rax, 2
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [index_zwillinge_plus_2], rax
	jmp while_start_26

while_end_26:
    # Print str_value: \nAnzahl der Primzahlzwillinge: 
    lea rsi, [str_100_0]
    call print_string

    # Print variable_value: twin_count_eratosthenes
    mov rsi, [twin_count_eratosthenes]
    call print_integer

    # Print str_value: \n
    lea rsi, [str_100_2]
    call print_string

    # Print str_value: \n---------------------------------------------------------------------------------------\n
    lea rsi, [str_101_0]
    call print_string

    # Print str_value: \t\t\033[1m\033[34m
    lea rsi, [str_102_0]
    call print_string

    # Print str_value: Selection-Sort-Algorithmus\n
    lea rsi, [str_102_1]
    call print_string

    # Print str_value: \033[0m\n
    lea rsi, [str_102_2]
    call print_string


# While-Loop Statement
while_start_27:
	# RelationalOperation(operator='<')
	# left=Value(variable='index_i')
	# right=ArithmeticOperation(left=Value(variable='array_size'), operator='-', right=Value(int_value=1))
	# left=Value(variable='array_size')
	mov rax, [array_size]
	push rax  # Save left result on stack
	# right=Value(int_value=1)
	mov rax, 1
	mov rbx, rax  # Move right result into rbx
	pop rax  # Restore left result into rax
	# (operator='-')
	sub rax, rbx  # Subtract right from left
	mov rbx, [index_i]
	cmp rbx, rax
	jl while_body_27
	jmp while_end_27

while_body_27:
    mov r12, [index_i]
    mov [min_index], r12

#Berechnung des Ausdrucks
index_j_calc:
    mov rax, [index_i]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [index_j], rax

# While-Loop Statement
while_start_28:
	# RelationalOperation(operator='<')
	# left=Value(variable='index_j')
	# left=Value(variable='array_size')
	mov rax, [index_j]
	mov rbx, [array_size]
	cmp rax, rbx
	jl while_body_28
	jmp while_end_28

while_body_28:

# Simple If Statement
if_start_28:
	# RelationalOperation(operator='<')
	# left=Value(array='unsorted_array', array_index=index_j)
	# left=Value(array='unsorted_array', array_index=min_index)
	mov rdx, [index_j]
	 mov rcx, [unsorted_array + rdx * 8]
	 mov rax, [rcx]

	mov rdx, [min_index]
	 mov rcx, [unsorted_array + rdx * 8]
	 mov rbx, [rcx]

	cmp rax, rbx
	jl if_body_28
	jmp if_end_28

if_body_28:
    mov rax, [index_j]
    mov [min_index], rax

if_end_28:
    mov rax, [index_j]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [index_j], rax
	jmp while_start_28

while_end_28:

# Simple If Statement
if_start_29:
	# RelationalOperation(operator='!=')
	# left=Value(variable='min_index')
	# left=Value(variable='index_i')
	mov rax, [min_index]
	mov rbx, [index_i]
	cmp rax, rbx
	jne if_body_29
	jmp if_end_29

if_body_29:

#Berechnung des Ausdrucks
temp_value_calc:
    mov rdx, [index_i]
    mov r11, [unsorted_array + rdx * 8]
    mov rax, [r11]
    mov [temp_value], rax
    mov rdx, [min_index]
    mov r11, [unsorted_array + rdx * 8]
    mov rax, [r11]
    mov rdx, [index_i]
    mov r11, [unsorted_array + rdx * 8]
    mov [r11], rax
    # Array_Single_Value_Assignment
    # Array_name= unsorted_array, Array_type=.integer_array, Variable_index= min_index, Value= {'variable': 'temp_value'}
    mov rdx, [min_index]
    mov r11, [unsorted_array + rdx * 8]
    mov rax, [temp_value]
    mov [r11], rax


if_end_29:
    mov rax, [index_i]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [index_i], rax
	jmp while_start_27

while_end_27:
    mov rax, 0
    mov [index_i], rax
    # Print str_value: \t
    lea rsi, [str_103_0]
    call print_string


# While-Loop Statement
while_start_29:
	# RelationalOperation(operator='<')
	# left=Value(variable='index_i')
	# left=Value(variable='array_size')
	mov rax, [index_i]
	mov rbx, [array_size]
	cmp rax, rbx
	jl while_body_29
	jmp while_end_29

while_body_29:
    mov rdx, [index_i]
    mov rcx, [unsorted_array + rdx * 8]
    mov rsi, [rcx]
    call print_integer

    # Print str_value:  
    lea rsi, [str_104_1]
    call print_string

    mov rax, [index_i]
    push rax
    mov rax, 1
    mov rcx, rax
    pop rax
    add rax, rcx
    mov [index_i], rax
	jmp while_start_29

while_end_29:
    # Print str_value: \n
    lea rsi, [str_105_0]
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
	str_1_0: .asciz "\n---------------------------------------------------------------------------------------"
	str_2_0: .asciz "\033[1m\033[34m"
	str_2_1: .asciz "\n\t\tTest 1: Grundlegende Inkrementierung\n"
	str_2_2: .asciz "\n\033[0m"
	str_3_0: .asciz "\033[1m\033[32m"
	str_3_1: .asciz "\tTest erfolgreich: Gehe aus While raus erst wenn x1==50 ist aktuelle x1-wert:\t"
	str_3_3: .asciz "\n\033[0m"
	str_4_0: .asciz "\033[1m\033[31m"
	str_4_1: .asciz "\tTest fehlgeschlagen: Gehe aus While raus erst wenn x1==50 ist aktuelle x1-wert:\t"
	str_4_3: .asciz "\n\033[0m"
	str_5_0: .asciz "\n---------------------------------------------------------------------------------------"
	str_6_0: .asciz "\033[1m\033[34m"
	str_6_1: .asciz "\n\t\tTest 2: Überprüfung von Randbedingungen\n"
	str_6_2: .asciz "\n\033[0m"
	str_7_0: .asciz "\033[1m\033[31m"
	str_7_1: .asciz "\tTest fehlgeschlagen: Diese Zeile sollte nicht ausgegeben werden, da x2 bereits 50 ist."
	str_7_2: .asciz "\n\033[0m"
	str_8_0: .asciz "\033[1m\033[32m"
	str_8_1: .asciz "\tTest erfolgreich: Keine Ausgabe. Da x2 bereits:"
	str_8_3: .asciz " ist"
	str_8_4: .asciz "\n\033[0m"
	str_9_0: .asciz "\n---------------------------------------------------------------------------------------"
	str_10_0: .asciz "\033[1m\033[34m"
	str_10_1: .asciz "\n\t\tTest 3: Dekrementierung\n"
	str_10_2: .asciz "\n\033[0m"
	str_11_0: .asciz "\033[1m\033[32m"
	str_11_1: .asciz "\tTest erfolgreich: Zähle runter bis 50, aktueller Wert von x3:\t"
	str_11_3: .asciz "\n\033[0m"
	str_12_0: .asciz "\033[1m\033[31m"
	str_12_1: .asciz "\tTest fehlgeschlagen: Zähle runter bis 50, aktueller Wert von x3:\t"
	str_12_3: .asciz "\n\033[0m"
	str_13_0: .asciz "\n---------------------------------------------------------------------------------------"
	str_14_0: .asciz "\033[1m\033[34m"
	str_14_1: .asciz "\n\t\tTest 4: Komplexe Bedingungen\n"
	str_14_2: .asciz "\n\033[0m"
	str_15_0: .asciz "\033[1m\033[32m"
	str_15_1: .asciz "\tTest erfolgreich: x4 < 50 und y4 > 0, aktuelle Werte x4:\t"
	str_15_3: .asciz " y4:\t"
	str_15_5: .asciz "\n\033[0m"
	str_16_0: .asciz "\033[1m\033[31m"
	str_16_1: .asciz "\tTest fehlgeschlagen: Unerwartete Werte x4:\t"
	str_16_3: .asciz " y4:\t"
	str_16_5: .asciz "\n\033[0m"
	str_17_0: .asciz "\033[1m\033[32m"
	str_17_1: .asciz "\tTest erfolgreich: Schleife korrekt beendet bei x4:\t"
	str_17_3: .asciz " y4:\t"
	str_17_5: .asciz "\n\033[0m"
	str_18_0: .asciz "\033[1m\033[31m"
	str_18_1: .asciz "\tTest fehlgeschlagen: Schleife falsch beendet bei x4:\t"
	str_18_3: .asciz " y4:\t"
	str_18_5: .asciz "\n\033[0m"
	str_19_0: .asciz "\n---------------------------------------------------------------------------------------"
	str_20_0: .asciz "\033[1m\033[34m"
	str_20_1: .asciz "\n\t\tTest 5: Durchlaufen eines Arrays\n"
	str_20_2: .asciz "\n\033[0m"
	str_21_0: .asciz "\033[1m\033[32m"
	str_21_1: .asciz "\tTest erfolgreich: Element bei Index "
	str_21_3: .asciz " ist "
	str_21_5: .asciz "\n\033[0m"
	str_22_0: .asciz "\033[1m\033[31m"
	str_22_1: .asciz "\tTest fehlgeschlagen: Element bei Index "
	str_22_3: .asciz " sollte "
	str_22_5: .asciz " sein, ist aber "
	str_22_7: .asciz "\n\033[0m"
	str_23_0: .asciz "\n---------------------------------------------------------------------------------------"
	str_24_0: .asciz "\033[1m\033[34m"
	str_24_1: .asciz "\n\t\tTest 6: Summe der Elemente in einem Array\n"
	str_24_2: .asciz "\n\033[0m"
	str_25_0: .asciz "\033[1m\033[32m"
	str_25_1: .asciz "\tTest erfolgreich: Summe der Elemente: "
	str_25_3: .asciz "\n\033[0m"
	str_26_0: .asciz "\033[1m\033[31m"
	str_26_1: .asciz "\tTest fehlgeschlagen: Summe der Elemente sollte "
	str_26_3: .asciz " sein, ist aber "
	str_26_5: .asciz "\n\033[0m"
	str_27_0: .asciz "\n---------------------------------------------------------------------------------------"
	str_28_0: .asciz "\033[1m\033[34m"
	str_28_1: .asciz "\n\t\tTest 7: Kombinierte Bedingungen\n"
	str_28_2: .asciz "\033[0m"
	str_29_0: .asciz "\tx7: "
	str_29_2: .asciz ", Element: "
	str_29_4: .asciz "\n"
	str_30_0: .asciz "\033[1m\033[32m"
	str_30_1: .asciz "\tTest erfolgreich: x7 und index7 erreichten die erwarteten Werte: x7="
	str_30_3: .asciz ", index7="
	str_30_5: .asciz "\n\033[0m"
	str_31_0: .asciz "\033[1m\033[31m"
	str_31_1: .asciz "\tTest fehlgeschlagen: Erwartete Werte x7="
	str_31_3: .asciz ", index7="
	str_31_5: .asciz ", erreicht waren: x7="
	str_31_7: .asciz ", index7="
	str_31_9: .asciz "\n\033[0m"
	str_32_0: .asciz "\n---------------------------------------------------------------------------------------"
	str_33_0: .asciz "\033[1m\033[34m"
	str_33_1: .asciz "\n\t\tTest 7: Kombinierte Bedingungen\n"
	str_33_2: .asciz "\n\033[0m"
	str_34_0: .asciz "\tAktualisiertes Element bei Index "
	str_34_2: .asciz " ist "
	str_34_4: .asciz "\n"
	str_35_0: .asciz "\033[1m\033[32m"
	str_35_1: .asciz "\tZwischentest erfolgreich: Letztes Element erreichte erwarteten Wert: "
	str_35_3: .asciz "\n\033[0m"
	str_36_0: .asciz "\033[1m\033[31m"
	str_36_1: .asciz "\tZwischentest fehlgeschlagen: Erwarteter Wert: "
	str_36_3: .asciz ", erreichter Wert: "
	str_36_5: .asciz "\n\033[0m"
	str_37_0: .asciz "\tAktualisiertes Element bei Index 0 ist "
	str_37_2: .asciz "\n"
	str_38_0: .asciz "\033[1m\033[32m"
	str_38_1: .asciz "\tTest erfolgreich: Erstes Element nach Update erreichte erwarteten Wert: "
	str_38_3: .asciz "\n\033[0m"
	str_39_0: .asciz "\033[1m\033[31m"
	str_39_1: .asciz "\tTest fehlgeschlagen: Erwarteter Wert: "
	str_39_3: .asciz ", erreichter Wert: "
	str_39_5: .asciz "\n\033[0m"
	str_40_0: .asciz "\n---------------------------------------------------------------------------------------"
	str_41_0: .asciz "\033[1m\033[34m"
	str_41_1: .asciz "\n\t\tTest 9: Einfaches If-Else-Statement\n"
	str_41_2: .asciz "\n\033[0m"
	str_42_0: .asciz "\033[1m\033[32m"
	str_42_1: .asciz "\tTest erfolgreich: x9 ist größer als 5."
	str_42_2: .asciz "\n\033[0m"
	str_43_0: .asciz "\033[1m\033[31m"
	str_43_1: .asciz "\tTest fehlgeschlagen: x9 ist nicht größer als 5."
	str_43_2: .asciz "\n\033[0m"
	str_44_0: .asciz "\n---------------------------------------------------------------------------------------"
	str_45_0: .asciz "\033[1m\033[34m"
	str_45_1: .asciz "\n\t\tTest 11: Verschachtelte If-Else mit Array-Iteration\n"
	str_45_2: .asciz "\n\033[0m"
	str_46_0: .asciz "\033[1m\033[32m"
	str_46_1: .asciz "\tTest erfolgreich: Element "
	str_46_3: .asciz " mit Index "
	str_46_5: .asciz " ist durch 20 teilbar.\n\033[0m"
	str_47_0: .asciz "\033[1m\033[31m"
	str_47_1: .asciz "\Test fehlgeschlagen: Element "
	str_47_3: .asciz " mit Index "
	str_47_5: .asciz " sollte nicht durch 20 teilbar sein.\n\033[0m"
	str_48_0: .asciz "\033[1m\033[32m"
	str_48_1: .asciz "\tTest erfolgreich: Element "
	str_48_3: .asciz " mit Index "
	str_48_5: .asciz " ist nicht durch 20 teilbar.\n\033[0m"
	str_49_0: .asciz "\033[1m\033[31m"
	str_49_1: .asciz "\Test fehlgeschlagen: Element "
	str_49_3: .asciz " mit Index "
	str_49_5: .asciz " sollte durch 20 teilbar sein.\n\033[0m"
	str_50_0: .asciz "\n---------------------------------------------------------------------------------------"
	str_51_0: .asciz "\033[1m\033[34m"
	str_51_1: .asciz "\n\t\tTest 12: Komplexe Bedingungen und Array-Updates\n"
	str_51_2: .asciz "\n\033[0m"
	str_52_0: .asciz "\tElement "
	str_52_2: .asciz " ist größer als 30 und wird um 10 verringert.\n"
	str_53_0: .asciz "\tElement "
	str_53_2: .asciz " ist nicht größer als 30 und wird um 10 erhöht.\n"
	str_54_0: .asciz "\033[1m\033[32m"
	str_54_1: .asciz "\tTest erfolgreich: Alle Updates korrekt durchgeführt.\n\033[0m"
	str_55_0: .asciz "\033[1m\033[31m"
	str_55_1: .asciz "\tTest fehlgeschlagen: Fehler bei der Durchführung der Updates.\n\033[0m"
	str_56_0: .asciz "\n---------------------------------------------------------------------------------------"
	str_57_0: .asciz "\033[1m\033[34m"
	str_57_1: .asciz "\n\t\tTest 13: Summe der ersten n natürlichen Zahlen\n"
	str_57_2: .asciz "\n\033[0m"
	str_58_0: .asciz "\tDie Summe der ersten "
	str_58_2: .asciz " natürlichen Zahlen ist: "
	str_58_4: .asciz "\n"
	str_59_0: .asciz "\033[1m\033[32m"
	str_59_1: .asciz "\tTest erfolgreich: Die berechnete Summe ist korrekt.\n\033[0m"
	str_60_0: .asciz "\033[1m\033[31m"
	str_60_1: .asciz "\tTest fehlgeschlagen: Erwartete Summe war "
	str_60_3: .asciz ", erreicht wurde "
	str_60_5: .asciz "\n\033[0m"
	str_61_0: .asciz "\n---------------------------------------------------------------------------------------"
	str_62_0: .asciz "\033[1m\033[34m"
	str_62_1: .asciz "\n\t\tTest 14: Klassischer Euklidischer Algorithmus (iterativ)\n"
	str_62_2: .asciz "\n\033[0m"
	str_63_0: .asciz "\tGCD (klassisch, iterativ) von 18 und 48 ist: "
	str_63_2: .asciz "\n"
	str_64_0: .asciz "\033[1m\033[32m"
	str_64_1: .asciz "\tTest erfolgreich: Der GCD ist korrekt und beträgt "
	str_64_3: .asciz "\n\033[0m"
	str_65_0: .asciz "\033[1m\033[31m"
	str_65_1: .asciz "\tTest fehlgeschlagen: Erwarteter GCD war "
	str_65_3: .asciz ", erreicht wurde "
	str_65_5: .asciz "\n\033[0m"
	str_66_0: .asciz "\n---------------------------------------------------------------------------------------"
	str_67_0: .asciz "\033[1m\033[34m"
	str_67_1: .asciz "\n\t\tTest 15: Extended Euklidischer Algorithmus (iterativ)\n"
	str_67_2: .asciz "\n\033[0m"
	str_68_0: .asciz "\tGCD (extended, iterativ) von 18 und 48 ist: "
	str_68_2: .asciz "\n"
	str_69_0: .asciz "\033[1m\033[32m"
	str_69_1: .asciz "\tTest erfolgreich: Der GCD ist korrekt und beträgt "
	str_69_3: .asciz "\n\033[0m"
	str_70_0: .asciz "\033[1m\033[31m"
	str_70_1: .asciz "\tTest fehlgeschlagen: Erwarteter GCD war "
	str_70_3: .asciz ", erreicht wurde "
	str_70_5: .asciz "\n\033[0m"
	str_71_0: .asciz "\n---------------------------------------------------------------------------------------"
	str_72_0: .asciz "\033[1m\033[34m"
	str_72_1: .asciz "\n\t\tTest 18: Einfacher Primzahltest mit while Schleife\n"
	str_72_2: .asciz "\n\033[0m"
	str_73_0: .asciz "\033[1m\033[32m"
	str_73_1: .asciz "\tTest erfolgreich: Die Zahl "
	str_73_3: .asciz " ist eine Primzahl.\n\033[0m"
	str_74_0: .asciz "\033[1m\033[31m"
	str_74_1: .asciz "\tTest fehlgeschlagen: Die Zahl "
	str_74_3: .asciz " ist keine Primzahl.\n\033[0m"
	str_75_0: .asciz "\n---------------------------------------------------------------------------------------"
	str_76_0: .asciz "\033[1m\033[34m"
	str_76_1: .asciz "\n\t\tSieb des Eratosthenes in B-Minor\n"
	str_76_2: .asciz "\n\033[0m"
	str_77_0: .asciz "\tPrimzahlen von 2 bis 99:\n\t"
	str_78_1: .asciz " "
	str_79_0: .asciz "\n\033[0m"
	str_80_0: .asciz "\n---------------------------------------------------------------------------------------\n"
	str_81_0: .asciz "\t\t\033[1m\033[34m"
	str_81_1: .asciz "Sieb des Eratosthenes - Erweiterte Version\n"
	str_81_2: .asciz "\033[0m\n"
	long_line: .asciz "-----------------------------------------------------------------------------------------"
	str_82_0: .asciz "\t\033[1m\033[44m\033[97m"
	str_82_1: .asciz "\t\t\t\t\t\tPrimzahlen bis "
	str_82_3: .asciz "\t\t\t\t"
	str_82_4: .asciz "          "
	str_82_5: .asciz "\033[0m\n"
	str_83_0: .asciz "\t\t"
	str_83_1: .asciz "\033[1m\033[47m\033[34m"
	str_83_3: .asciz "\033[0m\n"
	str_84_0: .asciz "\t\t"
	str_84_1: .asciz "\033[1m\033[44m\033[97m "
	str_85_0: .asciz "\033[1m\033[44m\033[97m"
	str_85_1: .asciz "Index\tPrimzahl"
	str_85_2: .asciz "\t"
	str_86_0: .asciz "\033[1m\033[44m\033[97m"
	str_86_1: .asciz "Index\tPrimzahl"
	str_87_0: .asciz " \033[0m\n"
	str_88_0: .asciz "\t\t\033[47m\033[30m"
	str_88_2: .asciz "\033[0m\n"
	str_89_0: .asciz "\t\t"
	str_89_1: .asciz "\033[1;5;33;42m"
	str_89_2: .asciz "   "
	str_90_1: .asciz "\t  "
	str_90_3: .asciz "\t"
	str_91_0: .asciz " \033[0m"
	str_92_0: .asciz "\n\t\t\033[47m\033[37m"
	str_92_2: .asciz "\033[0m\n"
	str_93_0: .asciz "  \t  "
	str_94_0: .asciz "\033[47m\033[30m \t\t "
	str_95_0: .asciz "\033[47m\033[30m\n---------------------------------------------------------------\033[0m\n"
	str_96_0: .asciz "\t\033[1m\033[44m\033[37m"
	str_96_1: .asciz "\t\t\t\t\t"
	str_96_2: .asciz "Anzahl der gefundenen Primzahlen: "
	str_96_4: .asciz "\t\t\t\t"
	str_96_5: .asciz "  "
	str_96_6: .asciz "\033[0m\n"
	str_97_0: .asciz "\n\nAnzahl der gefundenen Primzahlen: "
	str_97_2: .asciz "\n"
	str_98_0: .asciz "Primzahlzwillinge:\n"
	str_99_1: .asciz "-"
	str_99_3: .asciz " "
	str_100_0: .asciz "\nAnzahl der Primzahlzwillinge: "
	str_100_2: .asciz "\n"
	str_101_0: .asciz "\n---------------------------------------------------------------------------------------\n"
	str_102_0: .asciz "\t\t\033[1m\033[34m"
	str_102_1: .asciz "Selection-Sort-Algorithmus\n"
	str_102_2: .asciz "\033[0m\n"
	str_103_0: .asciz "\t"
	str_104_1: .asciz " "
	str_105_0: .asciz "\n"

	# .Quad Variables
	x1: .quad 0
	x2: .quad 50
	x3: .quad 55
	x4: .quad 0
	y4: .quad 100
	expected_y4: .quad 100
	valuea_1_to_5_1: .quad 1
	valuea_1_to_5_2: .quad 2
	valuea_1_to_5_3: .quad 3
	valuea_1_to_5_4: .quad 4
	valuea_1_to_5_5: .quad 5
	# .integer_array
	a_1_to_5: .quad valuea_1_to_5_1, valuea_1_to_5_2, valuea_1_to_5_3, valuea_1_to_5_4, valuea_1_to_5_5
	index5: .quad 0
	correct_index5: .quad 0
	valuea_1_to_6_1: .quad 10
	valuea_1_to_6_2: .quad 20
	valuea_1_to_6_3: .quad 30
	valuea_1_to_6_4: .quad 40
	valuea_1_to_6_5: .quad 50
	# .integer_array
	a_1_to_6: .quad valuea_1_to_6_1, valuea_1_to_6_2, valuea_1_to_6_3, valuea_1_to_6_4, valuea_1_to_6_5
	index6: .quad 0
	sum6: .quad 0
	expected_sum6: .quad 150
	valuea_1_to_7_1: .quad 5
	valuea_1_to_7_2: .quad 15
	valuea_1_to_7_3: .quad 25
	valuea_1_to_7_4: .quad 35
	valuea_1_to_7_5: .quad 45
	# .integer_array
	a_1_to_7: .quad valuea_1_to_7_1, valuea_1_to_7_2, valuea_1_to_7_3, valuea_1_to_7_4, valuea_1_to_7_5
	x7: .quad 5
	index7: .quad 0
	expected_index7: .quad 4
	expected_x7: .quad 45
	valuea_1_to_8_1: .quad 100
	valuea_1_to_8_2: .quad 200
	valuea_1_to_8_3: .quad 300
	valuea_1_to_8_4: .quad 400
	valuea_1_to_8_5: .quad 500
	# .integer_array
	a_1_to_8: .quad valuea_1_to_8_1, valuea_1_to_8_2, valuea_1_to_8_3, valuea_1_to_8_4, valuea_1_to_8_5
	x8: .quad 0
	expected_last_element: .quad 600
	expected_first_element_after_update: .quad 700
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
	expected_0: .quad 25
	expected_1: .quad 35
	expected_2: .quad 25
	expected_3: .quad 35
	expected_4: .quad 45
	z12: .quad 0
	n: .quad 10
	sum: .quad 0
	counter: .quad 1
	expected_sum: .quad 0
	a_classic_iterative: .quad 18
	b_classic_iterative: .quad 48
	expected_gcd: .quad 6
	a_extended_iterative: .quad 18
	b_extended_iterative: .quad 48
	expected_gcd_extended: .quad 6
	temp: .quad 0
	n_test1: .quad 29
	is_prime: .quad 1
	i_test1: .quad 2
	index: .quad 0
	primzahl: .quad 2
	vielfaches: .quad 0
	grenze_eratosthenes: .quad 100
	sqrt_grenze_eratosthenes: .quad 5
	index_eratosthenes: .quad 0
	primzahl_eratosthenes: .quad 2
	vielfaches_eratosthenes: .quad 0
	index_ausgabe: .quad 2
	prim_count_eratosthenes: .quad 0
	line_count_eratosthenes: .quad 0
	spalten: .quad 4
	i: .quad 0
	index_zwillinge: .quad 2
	prev_prime_eratosthenes: .quad 0
	twin_count_eratosthenes: .quad 0
	index_zwillinge_plus_2: .quad 0
	valueunsorted_array_1: .quad 29
	valueunsorted_array_2: .quad 10
	valueunsorted_array_3: .quad 14
	valueunsorted_array_4: .quad 37
	valueunsorted_array_5: .quad 13
	valueunsorted_array_6: .quad 23
	valueunsorted_array_7: .quad 40
	valueunsorted_array_8: .quad 28
	valueunsorted_array_9: .quad 30
	valueunsorted_array_10: .quad 15
	# .integer_array
	unsorted_array: .quad valueunsorted_array_1, valueunsorted_array_2, valueunsorted_array_3, valueunsorted_array_4, valueunsorted_array_5, valueunsorted_array_6, valueunsorted_array_7, valueunsorted_array_8, valueunsorted_array_9, valueunsorted_array_10
	array_size: .quad 10
	index_i: .quad 0
	min_index: .quad 0
	index_j: .quad 0
	temp_value: .quad 0

	# .Byte Variables
	# .boolean_array
	expected_divisibility: .byte 0, 1, 0, 1, 0
	# .Space Variables
	# .integer_space_array
	feld: .space 800	# Reserviere Speicherplatz für 100 8-Byte-Elemente
	# .integer_space_array
	feld_eratosthenes: .space 800	# Reserviere Speicherplatz für 100 8-Byte-Elemente
