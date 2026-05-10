""""ce fichier permet de définir les catégories lexicales 
ainsi que la structure des tokens manipulés par l’analyseur lexical. 
Il constitue la base de représentation
 des unités lexicales reconnues dans le programme source."""

from dataclasses import dataclass
from enum import Enum, auto

class TokenType(Enum):
    # Littéraux
    INTEGER   = auto()
    FLOAT     = auto()
    STRING    = auto()

    # Identifiant & mot-clé
    IDENT     = auto()
    KEYWORD   = auto()

    # Opérateurs arithmétiques
    PLUS      = auto()
    MINUS     = auto()
    STAR      = auto()
    SLASH     = auto()

    # Opérateurs de comparaison
    EQ        = auto()   # ==
    NEQ       = auto()   # !=
    LT        = auto()   # 
    GT        = auto()   # >
    LTE       = auto()   # <=
    GTE       = auto()   # >=

    # Affectation
    ASSIGN    = auto()   # =

    # Délimiteurs
    LPAREN    = auto()   # (
    RPAREN    = auto()   # )
    LBRACE    = auto()   # {
    RBRACE    = auto()   # }
    LBRACKET  = auto()   # [
    RBRACKET  = auto()   # ]
    SEMICOLON = auto()   # ;
    COMMA     = auto()   # ,
    COLON     = auto()   # :

    # Spéciaux
    EOF       = auto()
    UNKNOWN   = auto()

@dataclass
class Token:
    type:   TokenType
    value:  str
    line:   int
    column: int

    def __repr__(self):
        return f"Token({self.type.name}, {self.value!r}, {self.line}:{self.column})"