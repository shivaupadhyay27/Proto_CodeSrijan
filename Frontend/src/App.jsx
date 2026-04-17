import { useState } from "react";
import SymptomChecker from "./SymptomChecker";
import DiabetesForm from "./components/DiabetesForm";
import HeartForm from "./components/HeartForm";
import LandingPage from "./components/LandingPage"; // Agar kabhi wapas chahiye ho

function App() {
  // Yahan 'selection' likhne se website seedha Screening page se shuru hogi
  const [currentStep, setCurrentStep] = useState("selection"); 

  return (
    <div className="min-h-screen bg-[#020617]">
      {/* 1. Initial Screening (Ab ye Default First Page hai) */}
      {currentStep === "selection" && (
        <SymptomChecker 
          onNavigate={(target) => setCurrentStep(target)} 
        />
      )}

      {/* 2. Detailed Diabetes Form */}
      {currentStep === "diabetes" && (
        <DiabetesForm onBack={() => setCurrentStep("selection")} />
      )}

      {/* 3. Detailed Heart Form */}
      {currentStep === "heart" && (
        <HeartForm onBack={() => setCurrentStep("selection")} />
      )}

      {/* 4. Landing Page (Optional: Agar aapko ye pehle chahiye toh 'landing' set karo) */}
      {currentStep === "landing" && (
        <LandingPage onStart={() => setCurrentStep("selection")} />
      )}
    </div>
  );
}

export default App;