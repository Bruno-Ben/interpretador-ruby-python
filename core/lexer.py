from sly import Lexer

class RubyLexer(Lexer):
    tokens = { ID, NUMBER, STRING, IF, END, FOR, IN, PUTS, PRINT, EQ, RANGE }
    
    ignore = ' \t'
    ignore_comment = r'\#.*'
    
    literals = { '=' }

    RANGE = r'\.\.'
    EQ = r'=='

    @_(r'\d+')
    def NUMBER(self, t):
        t.value = int(t.value)
        return t

    @_(r'".*?"|\'.*?\'')
    def STRING(self, t):
        t.value = t.value[1:-1]
        return t

    ID = r'[a-zA-Z_][a-zA-Z0-9_]*'
    
    ID['if'] = IF
    ID['end'] = END
    ID['for'] = FOR
    ID['in'] = IN
    ID['puts'] = PUTS
    ID['print'] = PRINT

    @_(r'\n+')
    def ignore_newline(self, t):
        self.lineno += t.value.count('\n')

    def error(self, t):
        print(f"Erro Léxico: Caractere ilegal '{t.value[0]}' na linha {self.lineno}")
        self.index += 1