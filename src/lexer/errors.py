class LexerError(Exception):
    def __init__(self, message: str, line: int, column: int):
        self.line    = line
        self.column  = column
        self.message = message
        super().__init__(f"[Ligne {line}, Colonne {column}] Erreur lexicale : {message}")