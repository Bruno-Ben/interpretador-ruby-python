# Interpretador Simples de Ruby em Python

Projeto em **Python** que lê, analisa e executa códigos escritos em um subconjunto básico da linguagem **Ruby**.

## O que ele entende e executa
- Variáveis (números e textos)
- Impressão na tela (`print`)
- Condições (`if`)
- Laços de repetição (`for`)

## Estrutura
- `core/lexer.py`: separa o código em palavras e símbolos.
- `core/parser.py`: valida a gramática e monta a árvore de execução.
- `main.py`: executa o código validado nos arquivos de exemplo em `examples/`.

## Como rodar

```bash
python main.py
```
