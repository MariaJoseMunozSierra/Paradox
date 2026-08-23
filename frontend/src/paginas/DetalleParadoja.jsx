import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import conexion from "../servicios/conexion";

function DetalleParadoja() {
  const { id } = useParams();
  const [paradoja, setParadoja] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    conexion.get(`/paradojas/${id}`)
      .then((respuesta) => {
        setParadoja(respuesta.data);
      })
      .catch(() => {
        setError("No se pudo cargar la paradoja");
      });
  }, [id]);

  if (error) return <p>{error}</p>;
  if (!paradoja) return <p>Cargando...</p>;

  return (
    <div>
      <h1>{paradoja.titulo}</h1>
      <p><strong>Categoría:</strong> {paradoja.categoria}</p>
      <p><strong>Estado:</strong> {paradoja.estado}</p>
      <p><strong>Chaos Index:</strong> {paradoja.chaos_index.toFixed(2)}</p>
      <p>{paradoja.statement}</p>

      <h2>Capas</h2>
      <ul>
        {paradoja.capas.map((capa) => (
          <li key={capa.id}>
            <strong>Nivel {capa.profundidad}:</strong> {capa.pregunta}
            {" "}— Resolution score: {capa.resolution_score}
          </li>
        ))}
      </ul>
    </div>
  );
}

export default DetalleParadoja;