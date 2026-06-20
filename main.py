import os
from core.lexer import RubyLexer
from core.parser import RubyParser

class RubyInterpreter:
    def __init__(self):
        self.env = {} 

    def execute(self, ast):
        if ast is None: return
        
        if isinstance(ast, list):
            for node in ast:
                self.execute(node)
            return

        op = ast[0]

        if op == 'ASSIGN':
            _, var_name, expr = ast
            self.env[var_name] = self.evaluate(expr)
            
        elif op == 'PRINT':
            _, expr = ast
            val = self.evaluate(expr)
            print(val)
            
        elif op == 'IF':
            _, left_expr, right_expr, body = ast
            if self.evaluate(left_expr) == self.evaluate(right_expr): 
                self.execute(body)
                
        elif op == 'FOR':
            _, var_name, start_expr, end_expr, body = ast
            start_val = self.evaluate(start_expr)
            end_val = self.evaluate(end_expr)
            
            for i in range(start_val, end_val + 1):
                self.env[var_name] = i
                self.execute(body)

    def evaluate(self, node):
        op = node[0]
        if op == 'NUM': return node[1]
        if op == 'STR': return node[1]
        if op == 'VAR':
            if node[1] in self.env:
                return self.env[node[1]]
            else:
                print(f"Erro: Variável '{node[1]}' não definida.")
                return 0

def main():
    arquivos_teste = ['examples/valid.txt', 'examples/invalid.txt']

    for filepath in arquivos_teste:
        if not os.path.exists(filepath):
            print(f"\n[AVISO] Arquivo não encontrado: {filepath}")
            continue

        with open(filepath, 'r', encoding='utf-8') as file:
            data = file.read()

        lexer = RubyLexer()
        parser = RubyParser()
        interpreter = RubyInterpreter()

        print(f"--- Iniciando alidação: {filepath} ---\n")

        tokens = lexer.tokenize(data)
        ast = parser.parse(tokens)
        
        if ast is not None:
            interpreter.execute(ast)
            
        print(f"\n--- Fim da execução de {filepath} ---\n")

if __name__ == '__main__':
    main()