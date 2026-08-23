import { useState } from "react";
import { useNavigate } from "react-router-dom";
import conexion from "../servicios/conexion";
import { useAuth } from "../contexto/ContextoAutenticacion";

function Login() {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const { setUsuario } = useAuth();
  const navigate = useNavigate();

  const manejarSubmit = (evento) => {
    evento.preventDefault();
    setError("");

    conexion.post("/auth/login", { username, password })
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
      <h1>Iniciar sesión</h1>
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
        {error && <p style={{ color: "red" }}>{error}</p>}
        <button type="submit">Entrar</button>
      </form>
    </div>
  );
}

export default Login;