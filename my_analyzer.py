import string
from Lexical.my_key_words import *

class LexicalAnalyzer:
    def __init__(self, file):
        file.seek(0)
        self.source = file.read()
        self.position = 0
        self.line = 1
        self.column = 1
        self.identifiers = {}
        self.constants = []
        self.errors = []

    def peek(self):
        return self.source[self.position] if self.position < len(self.source) else ""

    def advance(self):
        ch = self.peek()
        self.position += 1
        self.column += 1
        if ch == "\n":
            self.line += 1
            self.column = 1
        return ch

    def skip_whitespace(self):
        while self.peek() and self.peek().isspace():
            self.advance()

    def collect_identifier(self):
        text = []
        while self.peek() and (self.peek().isalnum() or self.peek() == "_"):
            text.append(self.advance())
        word = "".join(text)
        if word in KEYWORDS:
            return KEYWORDS[word], None
        # Se não for keyword, é identificador
        if word not in self.identifiers:
            self.identifiers[word] = len(self.identifiers)
        return ID, self.identifiers[word]

    def collect_number(self):
        digits = []
        while self.peek().isdigit():
            digits.append(self.advance())
        num = "".join(digits)
        if num not in self.constants:
            self.constants.append(num)
        return NUMERAL, self.constants.index(num)

    def collect_string(self):
        self.advance()  # consumir "
        chars = []
        while self.peek() and self.peek() != "\"":
            chars.append(self.advance())
        self.advance()  # consumir fechamento "
        text = "\"" + "".join(chars) + "\""
        if text not in self.constants:
            self.constants.append(text)
        return STRINGVAL, self.constants.index(text)

    def collect_char(self):
        self.advance()  # consumir '
        c = self.advance()
        self.advance()  # consumir '
        if c not in self.constants:
            self.constants.append(c)
        return CHARACTER, self.constants.index(c)

    def next_token(self):
        self.skip_whitespace()
        c = self.peek()
        if c == "":
            return EOF, None
        if c.isalpha():
            return self.collect_identifier()
        if c.isdigit():
            return self.collect_number()
        if c == "\"":
            return self.collect_string()
        if c == "'":
            return self.collect_char()

        # Operadores e delimitadores
        token_map = {
            ":": COLON, ";": SEMI_COLON, ",": COMMA,
            "[": LEFT_SQUARE, "]": RIGHT_SQUARE,
            "{": LEFT_BRACES, "}": RIGHT_BRACES,
            "(": LEFT_PARENTHESIS, ")": RIGHT_PARENTHESIS,
            "+": PLUS, "-": MINUS, "*": TIMES,
            "/": DIVIDE, ".": DOT, "=": EQUALS,
            "<": LESS_THAN, ">": GREATER_THAN,
            "!": NOT, "&": AND, "|": OR,
        }

        # tratar casos compostos
        if c == "+":
            self.advance()
            if self.peek() == "+":
                self.advance()
                return PLUS_PLUS, None
            return PLUS, None
        if c == "-":
            self.advance()
            if self.peek() == "-":
                self.advance()
                return MINUS_MINUS, None
            return MINUS, None
        if c == "=":
            self.advance()
            if self.peek() == "=":
                self.advance()
                return EQUAL_EQUAL, None
            return EQUALS, None
        if c == "<":
            self.advance()
            if self.peek() == "=":
                self.advance()
                return LESS_OR_EQUAL, None
            return LESS_THAN, None
        if c == ">":
            self.advance()
            if self.peek() == "=":
                self.advance()
                return GREATER_OR_EQUAL, None
            return GREATER_THAN, None
        if c == "!":
            self.advance()
            if self.peek() == "=":
                self.advance()
                return NOT_EQUAL, None
            return NOT, None
        if c == "&":
            self.advance()
            if self.peek() == "&":
                self.advance()
                return AND, None
            return UNKNOWN, None
        if c == "|":
            self.advance()
            if self.peek() == "|":
                self.advance()
                return OR, None
            return UNKNOWN, None

        # símbolos simples
        if c in token_map:
            self.advance()
            return token_map[c], None

        # caractere desconhecido
        self.errors.append((self.line, self.column, c))
        self.advance()
        return UNKNOWN, None

    def run(self):
        tokens = []
        while True:
            token, sec = self.next_token()
            tokens.append((token, sec))
            if token == EOF:
                break
        if self.errors:
            for line, col, c in self.errors:
                print(f"Erro léxico: caractere '{c}' inesperado na linha {line}, coluna {col}")
        else:
            print("Nenhum erro léxico encontrado.")
        return tokens
