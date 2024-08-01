



def add_print_functions(self, type, buffer):
    self.assembly_code.append(f'\nprint_{type}:\n')
    self.assembly_code.append('    push rbp\n')
    self.assembly_code.append('    push rdi\n')
    self.assembly_code.append('    push rax\n')
    self.assembly_code.append(f'    lea rdi, [{buffer}]\n')
    self.assembly_code.append('    mov rax, 0\t# Keine Vektorregister verwendet\n')
    self.assembly_code.append('    call printf\n')
    self.assembly_code.append('    pop rax\n')
    self.assembly_code.append('    pop rdi\n')
    self.assembly_code.append('    pop rbp\n')
    self.assembly_code.append('    ret\n')

def add_pushs(self):
    self.assembly_code.append('    push rbp\n')
    self.assembly_code.append('    mov rbp, rsp\n')
    self.assembly_code.append('    sub rsp, 16   # Stack auf 16-Byte-Grenze ausrichten\n')
    self.assembly_code.append('    push rbx\n')
    self.assembly_code.append('    push r11\n')
    self.assembly_code.append('    push r12\n')
    self.assembly_code.append('    push r13\n')
    self.assembly_code.append('    push r14\n')
    self.assembly_code.append('    push r15\n')
    self.assembly_code.append('    push rax\n')
    self.assembly_code.append('    push rcx\n')
    self.assembly_code.append('    push rdi\n\n')

def add_pops(self):
    self.assembly_code.append('\n\nepilog:\n')
    self.assembly_code.append('    pop rdi\n')
    self.assembly_code.append('    pop rcx\n')
    self.assembly_code.append('    pop rax\n')
    self.assembly_code.append('    pop r15\n')
    self.assembly_code.append('    pop r14\n')
    self.assembly_code.append('    pop r13\n')
    self.assembly_code.append('    pop r12\n')
    self.assembly_code.append('    pop r11\n')
    self.assembly_code.append('    pop rbx\n')
    self.assembly_code.append('    mov rsp, rbp\n')
    self.assembly_code.append('    pop rbp\n\n')

def exit_program(self):
    # self.handel_function_calls('exit_program')
    self.assembly_code.append('\nexit_program:\n')
    self.assembly_code.append('    mov rax, 0\n')
    self.assembly_code.append('    mov rdi, rax          # Kopiere eax nach edi für den Exit-Codes\n')
    self.assembly_code.append('    call exit\n')