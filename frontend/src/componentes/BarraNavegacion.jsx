import { Link } from "react-router-dom";
import { useAuth } from "../contexto/ContextoAutenticacion";

function BarraNavegacion() {
  const { usuario, setUsuario } = useAuth();

  const cerrarSesion = () => {
    setUsuario(null);
  };

  return (
    <nav style={{ display: "flex", gap: "1rem", padding: "1rem", borderBottom: "1px solid #444" }}>
      <Link to="/">Paradojas</Link>
      <Link to="/crear">Crear Paradoja</Link>

      {usuario ? (
        <>
          <Link to="/perfil">Mi Perfil ({usuario.username})</Link>
          <button onClick={cerrarSesion}>Cerrar sesión</button>
        </>
      ) : (
        <>
          <Link to="/login">Iniciar sesión</Link>
          <Link to="/registro">Registrarme</Link>
        </>
      )}
    </nav>
  );
}

export default BarraNavegacion;