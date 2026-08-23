import { useState } from "react";
import { useNavigate } from "react-router-dom";
import conexion from "../servicios/conexion";
import { useAuth } from "../contexto/ContextoAutenticacion";

const escuelas = ["Esceptico", "Estoico", "Existencialista"];

function Registro() {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [escuela, setEscuela] = useState(escuelas[0]);
  const [error, setError] = useState("");
  const { setUsuario } = useAuth();
  const navigate = useNavigate();

  const manejarSubmit = (evento) => {
    evento.preventDefault();
    setError("");

    conexion.post("/auth/registro", { username, password, escuela })
      .then((respuesta) => {
        setUsuario(respuesta.data);
        navigate("/perfil");
      })
      .catch((err) => {
        if (err.response) {
          setError(err.response.data.error);
        } else {
          setError("Error de conexión con el servidor");
        }
      });
  };

  return (
    <div>
      <h1>Crear cuenta</h1>
      <form onSubmit={manejarSubmit}>
        <div>
          <label>Usuario:</label>
          <input
            type="text"
            value={username}
            onChange={(e) => setUsername(e.target.value)}
          />
        </div>
        <div>
          <label>Contraseña:</label>
          <input
            type="password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
          />
        </div>
        <div>
          <label>Escuela filosófica:</label>
          <select value={escuela} onChange={(e) => setEscuela(e.target.value)}>
            {escuelas.map((e) => (
              <option key={e} value={e}>{e}</option>
            ))}
          </select>
        </div>
        {error && <p style={{ color: "red" }}>{error}</p>}
        <button type="submit">Registrarme</button>
      </form>
    </div>
  );
}

export default Registro;