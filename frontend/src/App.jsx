import { BrowserRouter, Routes, Route } from "react-router-dom";
import { AuthProvider } from "./contexto/ContextoAutenticacion";
import BarraNavegacion from "./componentes/BarraNavegacion";
import Login from "./paginas/Login";
import Registro from "./paginas/Registro";
import Paradojas from "./paginas/Paradojas";
import Perfil from "./paginas/Perfil";
import CrearParadoja from "./paginas/CrearParadoja";
import DetalleParadoja from "./paginas/DetalleParadoja";
import "./App.css";

function App() {
  return (
    <AuthProvider>
      <BrowserRouter>
        <BarraNavegacion />
        <Routes>
          <Route path="/" element={<Paradojas />} />
          <Route path="/login" element={<Login />} />
          <Route path="/registro" element={<Registro />} />
          <Route path="/perfil" element={<Perfil />} />
          <Route path="/crear" element={<CrearParadoja />} />
          <Route path="/paradojas/:id" element={<DetalleParadoja />} />
        </Routes>
      </BrowserRouter>
    </AuthProvider>
  );
}

export default App;