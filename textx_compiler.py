#!/bin/python
import textx
import textx.export

# usage
# $ ./textx_compiler.py > test1.s
# $ gcc -g -o test1 test1.s
# $ ./test1
# $ echo $?
# 120

# cf. https://github.com/textX/textX/blob/master/examples/expression/calc.py
grammar = """
    Expression: term=Term rhs*=extraTerm;
    extraTerm: op=addOp term=Term;
    addOp: '+' | '-';

    Term: factor=Factor rhs*=extraFactor;
    extraFactor: op=mulOp factor=Factor;
    mulOp: '*';

    Factor: (sign=addOp)?  op=Operand;
    Operand: op=INT | op=ID | ('(' op=Expression ')');
"""

metamodel = textx.metamodel_from_str(grammar)
textx.export.metamodel_export(metamodel, 'grammar.dot')

# built-in source code, better read it from input
source_code = "(7-(1--2))*(9-2+-1)*(1+((1+1)+(1+1)))"
#source_code = "3+4+5"
#source_code = "some_external_var"

tree = metamodel.model_from_str(source_code)
textx.export.model_export(tree, 'parse_tree.dot')


################# code generation #################

# we use the parse tree here as AST, but this could be improved 
# there is no clever register allocation, registers are allocated on a 'first come, first served' basis
# there is no optimization, not even constant propagation, cse, or operand reordering

def emit(instruction):
    print(instruction)


def find_symbol(name):
    if len(name) == 1 and name.islower():
        offset = 8 + 8 * (ord(name[0]) - ord('a'))
        return ('local', offset)
    else:
        # assume some externally defined variable (resolved by the linker)
        return ('global', name)


def generateOperand(node, target_register, available_registers):
    """
    node -- the tree node for code generation
    target_register  -- the register where the result should be placed
    available_registers -- unused registers free for intermediate use  
    """
    if isinstance(node.op, int):
        emit(f"  mov {target_register}, {node.op}")
    elif isinstance(node.op, str):
        (where, what) = find_symbol(node.op)
        if where == 'local':
            # https://eli.thegreenplace.net/2011/09/06/stack-frame-layout-on-x86-64
            emit(f"  mov {target_register}, [rbp - {what}]")
        else: # 'global' == some external variable
            # https://cs61.seas.harvard.edu/site/2023/Asm/#rip-relative-addressing
            emit(f"  mov {target_register}, {what}[rip]")

    else:
        generateExpression(node.op, target_register, available_registers)


def generateFactor(node, target_register, available_registers):
    """
    node -- the tree node for code generation
    target_register  -- the register where the result should be placed
    available_registers -- unused registers free for intermediate use  
    """
    generateOperand(node.op, target_register, available_registers)
    if node.sign == '-':
        emit(f"  neg {target_register}")


def generateTerm(node, target_register, available_registers):
    """
    node -- the tree node for code generation
    target_register  -- the register where the result should be placed
    available_registers -- unused registers free for intermediate use  
    """
    generateFactor(node.factor, target_register, available_registers)
    # find another register where the result of the second sub-expression 
    # can be stored and remove that register from available_registers
    reg2 = available_registers.pop() # remove last element from list
    for rhs in node.rhs:
        generateFactor(rhs.factor, reg2, available_registers)
        if rhs.op=='*':
            emit(f"  imul {target_register}, {reg2}")
    # the result is in target_register, and reg2 is no longer needed 
    # return reg2 to the list of available_registers
    available_registers.append(reg2) # append reg2 to end of list


def generateExpression(node, target_register, available_registers):
    """
    node -- the tree node for code generation
    target_register  -- the register where the result should be placed
    available_registers -- unused registers free for intermediate use  
    """
    # ger
    generateTerm(node.term, target_register, available_registers) 

    # find another register where the result of the second sub-expression(s)
    # can be stored and remove that register from available_registers
    reg2 = available_registers.pop() # remove last element from list
    for rhs in node.rhs:
        generateTerm(rhs.term, reg2, available_registers)
        if rhs.op=='+':
            emit(f"  add {target_register}, {reg2}")
        elif rhs.op=='-':
            emit(f"  sub {target_register}, {reg2}")
    # the result is in target_register, and reg2 is no longer needed 
    # return reg2 to the list of available_registers
    available_registers.append(reg2) # append reg2 to end of list

def main():
    # asm file header
    emit(".intel_syntax noprefix")
        
    # function prolog
    emit(".section .text")
    emit(".globl main")             # define a global (visible for the linker) object
    emit("main:")                   # emit the function name as a label
    emit("  push rbp")              # save caller's base pointer rbp 
    emit("  mov rbp, rsp")          # set new base pointer (rbp) for this function   
    emit(f"  sub rsp, {26*8}")      # reserve space on stack for 26 local variables (we don't oprimize for the red zone)

    # list of registers available for aux. computations 
    available_registers = ['r15', 'r14', 'r13', 'r12', 'rbx']
    target_register = 'rax' # where the final result should be
    try:
        generateExpression(tree, target_register, available_registers)
    except Exception as e:
        print("code generation failed: ", e)

    # The ABI expectes the return value in the 64-bit register rax
    # function epilog
    emit("  mov rsp, rbp")      # free local stack space reserved in the prolog
    emit("  pop rbp")           # restore caller's base pointer rbp
    emit("  ret")               # return to caller (use address on stack)


if __name__ == "__main__":
    main()
