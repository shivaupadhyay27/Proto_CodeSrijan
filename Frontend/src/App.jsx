import { BrowserRouter, Routes, Route } from "react-router-dom";
import SymptomChecker from "./components/SymptomChecker";

function App() {
  return (
    <BrowserRouter>
      <div className="min-h-screen bg-[#020617]">
        <Routes>
          <Route path="/" element={<SymptomChecker />} />
          <Route path="/symptoms" element={<SymptomChecker />} />
        </Routes>
      </div>
    </BrowserRouter>
  );
}

export default App;