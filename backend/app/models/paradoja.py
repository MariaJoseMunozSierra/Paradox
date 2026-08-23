from datetime import datetime


class Capa:
    contador_id = 1

    def __init__(self, pregunta, profundidad):
        self.id = Capa.contador_id
        Capa.contador_id += 1
        self.pregunta = pregunta
        self.profundidad = profundidad
        self.resolution_score = 0

    def to_dict(self):
        return {
            "id": self.id,
            "pregunta": self.pregunta,
            "profundidad": self.profundidad,
            "resolution_score": self.resolution_score,
        }


class Paradoja:
    contador_id = 1

    def __init__(self, titulo, statement, categoria, creador_id):
        self.id = Paradoja.contador_id
        Paradoja.contador_id += 1
        self.titulo = titulo
        self.statement = statement
        self.categoria = categoria
        self.creador_id = creador_id
        self.estado = "Draft"
        self.capas = []
        self.intentos = 0
        self.fecha_creacion = datetime.utcnow()

    def calcular_chaos_index(self):
        if not self.capas:
            return 0
        promedio = sum(c.resolution_score for c in self.capas) / len(self.capas)
        return (self.intentos * 2) + (len(self.capas) * 5) - (promedio * 0.5)

    def to_dict(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "statement": self.statement,
            "categoria": self.categoria,
            "creador_id": self.creador_id,
            "estado": self.estado,
            "capas": [c.to_dict() for c in self.capas],
            "chaos_index": self.calcular_chaos_index(),
        }