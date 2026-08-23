import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import conexion from "../servicios/conexion";

function Paradojas() {
  const [paradojas, setParadojas] = useState([]);

  useEffect(() => {
    conexion.get("/paradojas/")
      .then((respuesta) => {
        setParadojas(respuesta.data);
      })
      .catch((error) => {
        console.error("Error al obtener paradojas:", error);
      });
  }, []);

  return (
    <div>
      <h1>Paradojas</h1>
      {paradojas.length === 0 ? (
        <p>No hay paradojas todavía.</p>
      ) : (
        <ul>
          {paradojas.map((p) => (
            <li key={p.id}>
              <Link to={`/paradojas/${p.id}`}>{p.titulo}</Link>
              {" "}— {p.categoria} — {p.estado}
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

export default Paradojas;