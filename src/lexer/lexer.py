import re
from typing import Generator
from src.lexer.token  import Token, TokenType
from src.lexer.errors import LexerError

# ── Mots-clés réservés ───────────────────────────────────────────────────────
KEYWORDS = {
    'if', 'else', 'elif', 'while', 'for', 'return',
    'and', 'or', 'not', 'true', 'false', 'null'
}

# ── Règles (ordre : spécifique → général) ────────────────────────────────────
PATTERNS = [
    (TokenType.FLOAT,     r'\d+\.\d+'),
    (TokenType.INTEGER,   r'\d+'),
    (TokenType.STRING,    r'"[^"]*"'),
    (TokenType.EQ,        r'=='),
    (TokenType.NEQ,       r'!='),
    (TokenType.LTE,       r'<='),
    (TokenType.GTE,       r'>='),
    (TokenType.LT,        r'<'),
    (TokenType.GT,        r'>'),
    (TokenType.ASSIGN,    r'='),
    (TokenType.PLUS,      r'\+'),
    (TokenType.MINUS,     r'-'),
    (TokenType.STAR,      r'\*'),
    (TokenType.SLASH,     r'/'),
    (TokenType.LPAREN,    r'\('),
    (TokenType.RPAREN,    r'\)'),
    (TokenType.LBRACE,    r'\{'),
    (TokenType.RBRACE,    r'\}'),
    (TokenType.LBRACKET,  r'\['),
    (TokenType.RBRACKET,  r'\]'),
    (TokenType.SEMICOLON, r';'),
    (TokenType.COMMA,     r','),
    (TokenType.COLON,     r':'),
    (TokenType.IDENT,     r'[a-zA-Z_]\w*'),
]

# ── Compilation unique de la regex maître ────────────────────────────────────
MASTER_RE = re.compile(
    '|'.join(f'(?P<T{i}>{pat})' for i, (_, pat) in enumerate(PATTERNS))
)

WHITESPACE_RE = re.compile(r'[ \t\r\n]+')
COMMENT_RE    = re.compile(r'#[^\n]*')          # commentaires style Python


def tokenize(source: str) -> Generator[Token, None, None]:
    """
    Transforme une chaîne source en un générateur de Token.
    Lève LexerError en cas de caractère non reconnu.
    """
    pos        = 0
    line       = 1
    line_start = 0
    length     = len(source)

    while pos < length:

        # 1. Ignorer espaces et sauts de ligne
        m = WHITESPACE_RE.match(source, pos)
        if m:
            newlines = m.group().count('\n')
            if newlines:
                line      += newlines
                line_start = m.end() - len(m.group()) + m.group().rfind('\n') + 1
            pos = m.end()
            continue

        # 2. Ignorer les commentaires
        m = COMMENT_RE.match(source, pos)
        if m:
            pos = m.end()
            continue

        # 3. Faire correspondre un token
        m = MASTER_RE.match(source, pos)
        if m:
            value  = m.group()
            col    = pos - line_start + 1

            # Identifier le type via l'index du groupe capturant
            kind_index = next(
                i for i, g in enumerate(m.groups()) if g is not None
            )
            ttype = PATTERNS[kind_index][0]

            # Promouvoir IDENT → KEYWORD si besoin
            if ttype == TokenType.IDENT and value in KEYWORDS:
                ttype = TokenType.KEYWORD

            yield Token(ttype, value, line, col)
            pos = m.end()

        else:
            # Caractère inconnu
            col = pos - line_start + 1
            raise LexerError(
                f"Caractère inattendu : {source[pos]!r}",
                line, col
            )

    yield Token(TokenType.EOF, '', line, 0)