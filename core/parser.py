from sly import Parser
from .lexer import RubyLexer

class RubyParser(Parser):
    debugfile = 'parser.out'
    tokens = RubyLexer.tokens

    @_('statements')
    def program(self, p):
        return p.statements

    @_('statements statement')
    def statements(self, p):
        p.statements.append(p.statement)
        return p.statements

    @_('statement')
    def statements(self, p):
        return [p.statement]


    @_('ID "=" expr')
    def statement(self, p):
        return ('ASSIGN', p.ID, p.expr)

    @_('PUTS expr', 'PRINT expr')
    def statement(self, p):
        return ('PRINT', p.expr)


    @_('IF expr EQ expr statements END')
    def statement(self, p):
        return ('IF', p.expr0, p.expr1, p.statements)


    @_('FOR ID IN expr RANGE expr statements END')
    def statement(self, p):
        return ('FOR', p.ID, p.expr0, p.expr1, p.statements)


    @_('NUMBER')
    def expr(self, p): return ('NUM', p.NUMBER)

    @_('STRING')
    def expr(self, p): return ('STR', p.STRING)

    @_('ID')
    def expr(self, p): return ('VAR', p.ID)