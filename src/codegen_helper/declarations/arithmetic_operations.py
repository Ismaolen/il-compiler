
def evaluate_expression(self, expr):
    # Verarbeitung des linken Teils des Ausdrucks
    self.evaluate_mul_expr(expr['left'])
    # Verarbeitung der weiteren Teile des Ausdrucks gemäß den Operatoren
    if 'ops' in expr and 'rights' in expr:
        for op, right in zip(expr['ops'], expr['rights']):
            self.assembly_code.append('    push rax\n')  # Sichert rax auf dem Stack
            self.evaluate_mul_expr(right, )
            self.assembly_code.append('    mov rcx, rax\n')  # Speichert das Ergebnis von right in rcx
            self.assembly_code.append('    pop rax\n')  # Stellt den ursprünglichen rax-Wert wieder her
            if op == '+':
                self.assembly_code.append('    add rax, rcx\n')
            elif op == '-':
                self.assembly_code.append('    sub rax, rcx\n')
def evaluate_mul_expr(self, expr):
    # Verarbeitung des linken Primärs
    self.evaluate_primary(expr['left'])
    # Verarbeitung der weiteren Teile des Ausdrucks gemäß den Multiplikationsoperatoren
    if 'ops' in expr and 'rights' in expr:
        for op, right in zip(expr['ops'], expr['rights']):
            self.assembly_code.append('    push rax\n')  # Sichert eax auf dem Stack
            self.evaluate_primary(right)
            self.assembly_code.append('    mov rbx, rax\n')  # Speichert das Ergebnis von right in ebx
            self.assembly_code.append('    pop rax\n')  # Stellt den ursprünglichen eax-Wert wieder her
            if op == '*':
                self.assembly_code.append('    imul rax, rbx\n')
            elif op == '/':
                # xor edx,edx/ divfür vorzeichenlose.
                # cdq/ idiv für vorzeichenbehaftete 32-Bit / 32-Bit => 32-Bit-Division,
                # cdq Convert Doubleword to Quadword
                #   mov eax, 1234
                #   mov ecx, 17
                # EDX = signbit(EAX)  Erweitert eax zu edx:eax für vorzeichenbehaftete 32-Bit / 32-Bit => 32-Bit-Division
                # self.assembly_code.append('    cdq\n')
                # CDQ (Convert Doubleword to Quadword): Diese Instruktion wird in 32-Bit-Architekturen verwendet.
                # CQO (Convert Quadword to Octoword):Diese Instruktion wird in 64-Bit-Architekturen verwendet.
                # Bereite Division vor: erweitere eax zu rdx:rax für eine vorzeichenbehaftete Division
                self.assembly_code.append('    cqo\n')  # Convert Quadword to Octoword (64-bit Version von cdq)
                self.assembly_code.append(
                    '    idiv rbx\n')  # Dividiert rdx:rax durch rbx, Ergebnis in rax, Rest in rdx
                # idiv  ecx             ; ebx = 1234/17     EDX = 1234%17
            elif op == '%':
                # Bereite für die Modulo-Operation vor: wie bei Division, aber interessiert nur der Rest
                self.assembly_code.append('    cqo\n')  # Convert Quadword to Octoword (64-bit Version von cdq)
                self.assembly_code.append('    idiv rbx\n')  # Dividiert rdx:rax durch rbx
                self.assembly_code.append('    mov rax, rdx\n')  # Bewege den Rest (rdx) zurück nach rax

def evaluate_primary(self, primary):
    if 'value' in primary:
        value = primary['value']
        if 'int_value' in value:
            self.assembly_code.append(f'    mov rax, {value["int_value"]}\n')
        elif 'variable' in value:
            self.assembly_code.append(f'    mov rax, [{value["variable"]}]\n')

        elif 'array' in value:
            if "index" in value and str(value["index"]).isdigit():
                self.assembly_code.append(f'    mov rdx, [{value["array"]} + {value["index"]} * 8]\n')
                self.assembly_code.append(f'    mov rax, [rdx]\n')
            else:
                self.assembly_code.append(f'    mov rdx, [{value["variable_index"]}]\n')
                self.assembly_code.append(f'    mov r11, [{value["array"]} + rdx * 8]\n')
                self.assembly_code.append(f'    mov rax, [r11]\n')
    elif 'expression' in primary:
        self.evaluate_expression(primary['expression'])




