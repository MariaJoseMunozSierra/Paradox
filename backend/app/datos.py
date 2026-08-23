from app.models.usuario import Usuario
from app.models.paradoja import Paradoja, Capa

# Usuarios de prueba: 3 escuelas, 4 usuarios cada una = 12 
escuelas = ["Esceptico", "Estoico", "Existencialista"]
usuarios = []

for escuela in escuelas:
    for i in range(1, 5):
        usuarios.append(Usuario(f"{escuela.lower()}_{i}", "password123", escuela))

# Paradojas de prueba
paradojas = []

# Etica
p1 = Paradoja(
    titulo="El dilema del tranvía",
    statement="Un tranvía va a matar a 5 personas. Puedes desviarlo y matar solo a 1. ¿Es correcto actuar?",
    categoria="Etica",
    creador_id=usuarios[0].id,
)
p1.capas.append(Capa("¿Es lo mismo actuar que dejar que algo pase?", 1))
p1.capas.append(Capa("¿El número de vidas justifica la decisión?", 2))
p1.estado = "Active"
paradojas.append(p1)

# Tiempo
p2 = Paradoja(
    titulo="La paradoja del abuelo",
    statement="Si viajas al pasado y evitas que tus abuelos se conozcan, ¿cómo puedes existir para viajar en el tiempo?",
    categoria="Tiempo",
    creador_id=usuarios[1].id,
)
p2.capas.append(Capa("¿Se puede alterar el pasado sin contradicción?", 1))
p2.capas.append(Capa("¿Existen líneas de tiempo paralelas?", 2))
p2.estado = "Active"
paradojas.append(p2)

# Espacio
p3 = Paradoja(
    titulo="Aquiles y la tortuga",
    statement="Aquiles nunca alcanza a la tortuga si esta siempre avanza un poco más antes de que él llegue a su posición anterior.",
    categoria="Espacio",
    creador_id=usuarios[2].id,
)
p3.capas.append(Capa("¿El espacio se puede dividir infinitamente?", 1))
p3.capas.append(Capa("¿Cómo se relaciona esto con el movimiento real?", 2))
p3.estado = "Draft"
paradojas.append(p3)

# Conocimiento
p4 = Paradoja(
    titulo="La paradoja de la profecía",
    statement="Si sabes con certeza que algo va a pasar, ¿sigue siendo libre tu decisión de actuar?",
    categoria="Conocimiento",
    creador_id=usuarios[3].id,
)
p4.capas.append(Capa("¿El conocimiento del futuro elimina el libre albedrío?", 1))
p4.capas.append(Capa("¿Puede una predicción ser cierta y evitable a la vez?", 2))
p4.estado = "Draft"
paradojas.append(p4)

# Realidad
p5 = Paradoja(
    titulo="El argumento del sueño de Descartes",
    statement="¿Cómo sabes que no estás soñando en este momento?",
    categoria="Realidad",
    creador_id=usuarios[4].id,
)
p5.capas.append(Capa("¿Existe una diferencia real entre soñar y estar despierto?", 1))
p5.capas.append(Capa("¿Qué evidencia distingue la realidad de la ilusión?", 2))
p5.estado = "Draft"
paradojas.append(p5)

# Identidad
p6 = Paradoja(
    titulo="La paradoja de los gemelos idénticos",
    statement="Si dos personas comparten el 100% de su ADN, ¿qué hace que sean individuos distintos?",
    categoria="Identidad",
    creador_id=usuarios[5].id,
)
p6.capas.append(Capa("¿La identidad depende del cuerpo o de la mente?", 1))
p6.capas.append(Capa("¿Qué papel juega la experiencia individual?", 2))
p6.estado = "Frozen"
paradojas.append(p6)

# Etica
p7 = Paradoja(
    titulo="La paradoja de Newcomb",
    statement="Te ofrecen dos cajas: una transparente con dinero visible y otra opaca según una predicción sobre tu elección. ¿Es más racional elegir una o las dos?",
    categoria="Etica",
    creador_id=usuarios[6].id,
)
p7.capas.append(Capa("¿Puede una predicción perfecta afectar tu decisión libre?", 1))
p7.capas.append(Capa("¿Qué estrategia maximiza la ganancia esperada?", 2))
p7.estado = "Resolved"
paradojas.append(p7)

# Sabiduria 
p8 = Paradoja(
    titulo="La paradoja de Monty Hall",
    statement="En un concurso con 3 puertas, cambiar tu elección después de revelar una puerta vacía duplica tus posibilidades de ganar.",
    categoria="Conocimiento",
    creador_id=usuarios[7].id,
)
p8.capas.append(Capa("¿Por qué la probabilidad no es 50/50 tras revelar una puerta?", 1))
p8.capas.append(Capa("¿Cómo cambia la información nueva la estrategia óptima?", 2))
p8.estado = "Resolved"
paradojas.append(p8)

# Etica - Active
p9 = Paradoja(
    titulo="El dilema del prisionero",
    statement="Dos sospechosos: si ambos cooperan les va mejor que si ambos se traicionan, pero individualmente cada uno gana más traicionando al otro.",
    categoria="Etica",
    creador_id=usuarios[8].id,
)
p9.capas.append(Capa("¿Es racional cooperar si no puedes confiar en el otro?", 1))
p9.capas.append(Capa("¿Qué pasa si el juego se repite muchas veces?", 2))
p9.estado = "Active"
paradojas.append(p9)

# Identidad - Active
p10 = Paradoja(
    titulo="La nave de Teseo",
    statement="Si reemplazas todas las piezas de un barco una por una, ¿sigue siendo el mismo barco?",
    categoria="Identidad",
    creador_id=usuarios[9].id,
)
p10.capas.append(Capa("¿La identidad depende de la materia o de la forma?", 1))
p10.capas.append(Capa("¿Qué pasa si alguien arma un segundo barco con las piezas originales?", 2))
p10.estado = "Active"
paradojas.append(p10)


def buscar_usuario_por_id(usuario_id):
    return next((u for u in usuarios if u.id == usuario_id), None)


def buscar_paradoja_por_id(paradoja_id):
    return next((p for p in paradojas if p.id == paradoja_id), None)
