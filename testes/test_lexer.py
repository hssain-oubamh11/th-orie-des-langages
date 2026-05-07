import pytest
from src.lexer import tokenize, token, TokenType, LexerError


def tokens(source):
    """Helper : retourne la liste complète des tokens (EOF inclus)."""
    return list(tokenize(source))


# ── Littéraux ────────────────────────────────────────────────────────────────

def test_integer():
    t = tokens("42")
    assert t[0].type  == TokenType.INTEGER
    assert t[0].value == "42"

def test_float():
    t = tokens("3.14")
    assert t[0].type  == TokenType.FLOAT
    assert t[0].value == "3.14"

def test_string():
    t = tokens('"hello"')
    assert t[0].type  == TokenType.STRING
    assert t[0].value == '"hello"'


# ── Mots-clés vs identifiants ─────────────────────────────────────────────────

def test_keyword():
    t = tokens("if")
    assert t[0].type == TokenType.KEYWORD

def test_ident():
    t = tokens("iffy")
    assert t[0].type == TokenType.IDENT

def test_keyword_and_ident():
    t = tokens("if iffy")
    assert t[0].type == TokenType.KEYWORD
    assert t[1].type == TokenType.IDENT


# ── Opérateurs ───────────────────────────────────────────────────────────────

def test_eq_vs_assign():
    t = tokens("== =")
    assert t[0].type == TokenType.EQ
    assert t[1].type == TokenType.ASSIGN

def test_operators():
    t = tokens("+ - * /")
    assert [x.type for x in t[:4]] == [
        TokenType.PLUS, TokenType.MINUS,
        TokenType.STAR, TokenType.SLASH
    ]


# ── Positions (ligne / colonne) ───────────────────────────────────────────────

def test_column():
    t = tokens("x == 42")
    assert t[0].column == 1   # x
    assert t[1].column == 3   # ==
    assert t[2].column == 6   # 42

def test_line():
    t = tokens("x\ny")
    assert t[0].line == 1
    assert t[1].line == 2


# ── Commentaires & espaces ───────────────────────────────────────────────────

def test_comment_ignored():
    t = tokens("x # ceci est un commentaire\ny")
    types = [x.type for x in t]
    assert TokenType.IDENT in types
    assert len([x for x in t if x.type == TokenType.IDENT]) == 2

def test_whitespace_ignored():
    t = tokens("   42   ")
    assert t[0].type == TokenType.INTEGER


# ── Erreurs ───────────────────────────────────────────────────────────────────

def test_unknown_character():
    with pytest.raises(LexerError) as exc_info:
        tokens("@")
    assert "1" in str(exc_info.value)   # ligne 1 mentionnée

def test_eof():
    t = tokens("")
    assert t[-1].type == TokenType.EOF