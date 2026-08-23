import { useState } from "react";
import { useNavigate } from "react-router-dom";
import conexion from "../servicios/conexion";
import { useAuth } from "../contexto/ContextoAutenticacion";

const categorias = ["Tiempo", "Espacio", "Identidad", "Conocimiento", "Etica", "Realidad"];

function CrearParadoja() {
  const [titulo, setTitulo] = useState("");
  const [statement, setStatement] = useState("");
  const [categoria, setCategoria] = useState(categorias[0]);
  const [capas, setCapas] = useState(["", ""]);
  const [error, setError] = useState("");
  const { usuario } = useAuth();
  const navigate = useNavigate();

  const actualizarCapa = (indice, valor) => {
    const nuevasCapas = [...capas];
    nuevasCapas[indice] = valor;
    setCapas(nuevasCapas);
  };

  const agregarCapa = () => {
    setCapas([...capas, ""]);
  };

  const eliminarCapa = (indice) => {
    if (capas.length <= 2) return;
    setCapas(capas.filter((_, i) => i !== indice));
  };

  const manejarSubmit = (evento) => {
    evento.preventDefault();
    setError("");

    if (!usuario) {
      setError("Debes iniciar sesión para crear una paradoja");
      return;
    }

    conexion.post("/paradojas/", {
      titulo,
      statement,
      categoria,
      creador_id: usuario.id,
      capas: capas.filter((c) => c.trim() !== ""),
    })
      .then(() => {
        navigate("/");
      })
      .catch((err) => {
        if (err.response) {
          setError(err.response.data.error);
        } else {
          setError("Error de conexión con el servidor");
        }
      });
  };

  if (!usuario) {
    return <p>Debes iniciar sesión para crear una paradoja.</p>;
  }

  return (
    <div>
      <h1>Crear paradoja</h1>
      <form onSubmit={manejarSubmit}>
        <div>
          <label>Título:</label>
          <input
            type="text"
            value={titulo}
            onChange={(e) => setTitulo(e.target.value)}
          />
        </div>
        <div>
          <label>Statement (máx. 300 caracteres):</label>
          <textarea
            value={statement}
            maxLength={300}
            onChange={(e) => setStatement(e.target.value)}
          />
          <p>{statement.length}/300</p>
        </div>
        <div>
          <label>Categoría:</label>
          <select value={categoria} onChange={(e) => setCategoria(e.target.value)}>
            {categorias.map((c) => (
              <option key={c} value={c}>{c}</option>
            ))}
          </select>
        </div>

        <h3>Capas (mínimo 2)</h3>
        {capas.map((capa, indice) => (
          <div key={indice}>
            <input
              type="text"
              placeholder={`Capa ${indice + 1}`}
              value={capa}
              onChange={(e) => actualizarCapa(indice, e.target.value)}
            />
            {capas.length > 2 && (
              <button type="button" onClick={() => eliminarCapa(indice)}>
                Eliminar
              </button>
            )}
          </div>
        ))}
        <button type="button" onClick={agregarCapa}>
          + Agregar capa
        </button>

        {error && <p style={{ color: "red" }}>{error}</p>}
        <button type="submit">Crear paradoja</button>
      </form>
    </div>
  );
}

export default CrearParadoja;