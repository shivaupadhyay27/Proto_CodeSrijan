import { useState } from "react";

const symptomMapping = {
  "Chest Pain": "chest_pain",
  "Shortness of Breath": "shortness_of_breath",
  "Fatigue": "fatigue",
  "Dizziness": "dizziness",
  "Weight Loss": "weight_loss",
  "Fever": "fever",
  "Cough": "cough",
};
const symptomList = Object.keys(symptomMapping);

export default function SymptomChecker({ onNavigate }) {
  const [selectedSymptoms, setSelectedSymptoms] = useState([]);
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);

  const toggleSymptom = (symptom) => {
    setSelectedSymptoms(prev => 
      prev.includes(symptom) ? prev.filter(s => s !== symptom) : [...prev, symptom]
    );
  };

  const analyzeSymptoms = async () => {
    setLoading(true);
    const symptomsObj = {};
    symptomList.forEach(name => {
      symptomsObj[symptomMapping[name]] = selectedSymptoms.includes(name);
    });

    // Debugging: Console mein check karo kya data ja raha hai
    console.log("Sending to Backend:", symptomsObj);

    try {
      // 127.0.0.1 use karna localhost se zyada reliable hai
      const response = await fetch("http://127.0.0.1:5000/predict/symptoms", {
        method: "POST",
        headers: { 
          "Content-Type": "application/json",
          "Accept": "application/json"
        },
        body: JSON.stringify({ symptoms: symptomsObj }), 
      });

      if (!response.ok) {
        throw new Error(`Server Error: ${response.status}`);
      }

      const data = await response.json();
      console.log("Backend Response:", data);
      setResults(data);

      // Check recommendations and navigate
      if (data.recommended_checks && data.recommended_checks.length > 0) {
        const primaryRecommendation = data.recommended_checks[0];
        
        if (primaryRecommendation === "Heart Disease Check") {
          setTimeout(() => onNavigate('heart'), 2000);
        } else if (primaryRecommendation === "Diabetes Check") {
          setTimeout(() => onNavigate('diabetes'), 2000);
        }
      }
    } catch (error) {
      console.error("Fetch Error:", error);
      alert("Backend Connect Nahi Hua! Make sure Flask is running on port 5000.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-[#020617] text-white flex flex-col items-center justify-center p-6">
      <div className="max-w-4xl w-full bg-[#0f172a]/50 p-10 rounded-3xl border border-slate-800 shadow-2xl">
        <h1 className="text-4xl font-extrabold mb-4 text-center bg-gradient-to-r from-blue-400 to-emerald-400 bg-clip-text text-transparent">
          Initial Screening
        </h1>
        <p className="text-gray-400 text-center mb-10 text-lg font-medium">Select symptoms for AI assessment</p>

        {/* Symptoms Grid */}
        <div className="flex flex-wrap gap-4 justify-center mb-12">
          {symptomList.map((symptom) => (
            <button
              key={symptom}
              onClick={() => toggleSymptom(symptom)}
              className={`px-7 py-4 rounded-2xl border-2 transition-all duration-300 font-bold text-base ${
                selectedSymptoms.includes(symptom)
                  ? "bg-blue-600 border-blue-500 shadow-[0_0_20px_rgba(37,99,235,0.4)] scale-105 text-white"
                  : "bg-[#020617] border-slate-700 text-gray-400 hover:border-slate-500 hover:text-white"
              }`}
            >
              {symptom}
            </button>
          ))}
        </div>

        {/* Buttons */}
        <div className="flex flex-col sm:flex-row justify-center gap-6">
          <button 
            onClick={analyzeSymptoms}
            disabled={loading || selectedSymptoms.length === 0}
            className="bg-emerald-600 hover:bg-emerald-500 disabled:bg-slate-800 disabled:cursor-not-allowed text-white px-12 py-4 rounded-full font-bold text-xl transition-all shadow-lg active:scale-95"
          >
            {loading ? "Analyzing..." : "Analyze Symptoms →"}
          </button>
          <button 
            onClick={() => {setSelectedSymptoms([]); setResults(null);}}
            className="bg-slate-800 hover:bg-slate-700 text-white px-12 py-4 rounded-full font-bold text-xl transition-all active:scale-95"
          >
            Reset
          </button>
        </div>

        {/* Result Message */}
        {results && (
          <div className="mt-10 p-6 border border-blue-500/30 bg-blue-500/10 rounded-2xl animate-pulse text-center">
            <h2 className="text-2xl font-bold text-blue-400">
              Recommendation: {results.recommended_checks[0]}
            </h2>
            <p className="text-gray-500 mt-2 font-medium">Redirecting to specialized checkup...</p>
          </div>
        )}
      </div>
    </div>
  );
}