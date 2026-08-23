class Usuario:
    contador_id = 1

    def __init__(self, username, password, escuela):
        self.id = Usuario.contador_id
        Usuario.contador_id += 1
        self.username = username
        self.password = password
        self.escuela = escuela
        self.paradox_score = 0
        self.chaos_index = 0

    def to_dict(self):
        return {
            "id": self.id,
            "username": self.username,
            "escuela": self.escuela,
            "paradox_score": self.paradox_score,
            "chaos_index": self.chaos_index,
        }