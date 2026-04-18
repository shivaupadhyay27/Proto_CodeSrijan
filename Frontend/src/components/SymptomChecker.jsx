import { useState } from "react";
import { useNavigate } from "react-router-dom";

export default function SymptomChecker() {
  const navigate = useNavigate();

  const [lang, setLang] = useState("en");
  const [selectedSymptoms, setSelectedSymptoms] = useState([]);
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);

  const t = UI[lang];

  const toggleSymptom = (key) => {
    setSelectedSymptoms((prev) =>
      prev.includes(key)
        ? prev.filter((s) => s !== key)
        : [...prev, key]
    );
  };

  const computeScores = () => {
    const scores = { heart: 0, diabetes: 0, cancer: 0, general: 0 };
    const matched = { heart: [], diabetes: [], cancer: [], general: [] };

    selectedSymptoms.forEach((key) => {
      const s = SYMPTOMS.find((x) => x.key === key);
      if (!s) return;

      Object.keys(scores).forEach((d) => {
        scores[d] += s[d];
        if (s[d] > 0) matched[d].push(s[lang] || s.en);
      });
    });

    const maxScore = Math.max(...Object.values(scores));
    if (maxScore === 0) return [];

    return Object.keys(scores)
      .filter((d) => scores[d] > 0)
      .sort((a, b) => scores[b] - scores[a])
      .map((d) => ({
        disease: d,
        score: scores[d],
        pct: Math.round((scores[d] / maxScore) * 100),
        matched: matched[d],
      }));
  };

  const analyzeSymptoms = async () => {
    setLoading(true);

    const symptomsObj = {};
    SYMPTOMS.forEach(({ key }) => {
      symptomsObj[key] = selectedSymptoms.includes(key);
    });

    const localResults = computeScores();
    setResults(localResults);

    try {
      const response = await fetch("http://127.0.0.1:5000/predict/symptoms", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Accept: "application/json",
        },
        body: JSON.stringify({ symptoms: symptomsObj }),
      });

      if (!response.ok) throw new Error(`Server Error: ${response.status}`);

      const data = await response.json();
      console.log("Backend Response:", data);

      if (data?.recommended_checks?.length > 0) {
        const primary = data.recommended_checks[0];

        const match = Object.values(DISEASES).find(
          (d) => d.backendKey === primary
        );

        if (match?.navigate) {
          setTimeout(() => navigate(`/${match.navigate}`), 2000);
        }
      }
    } catch (error) {
      console.error("Fetch Error:", error);
    } finally {
      setLoading(false);
    }
  };

  const resetAll = () => {
    setSelectedSymptoms([]);
    setResults(null);
  };

  return (
    <div className="min-h-screen bg-[#020617] text-white flex flex-col items-center justify-center p-6">
      <div className="max-w-4xl w-full bg-[#0f172a]/50 p-10 rounded-3xl border border-slate-800 shadow-2xl">

        {/* Back button */}
        <div className="flex justify-start mb-4">
          <button
            onClick={() => navigate("/")}
            className="text-blue-400 hover:text-blue-300"
          >
            {t.backHome}
          </button>
        </div>

        {/* Language Toggle */}
        <div className="flex justify-end mb-6">
          <LangToggle lang={lang} setLang={setLang} />
        </div>

        {/* Header */}
        <h1 className="text-4xl font-extrabold mb-4 text-center">
          {t.title}
        </h1>

        <p className="text-gray-400 text-center mb-10">
          {t.subtitle}
        </p>

        {/* Symptoms */}
        <div className="flex flex-wrap gap-3 mb-6">
          {SYMPTOMS.map((s) => (
            <button
              key={s.key}
              onClick={() => toggleSymptom(s.key)}
              className={`px-4 py-2 rounded border ${
                selectedSymptoms.includes(s.key)
                  ? "bg-blue-600"
                  : "bg-slate-800"
              }`}
            >
              {s[lang] || s.en}
            </button>
          ))}
        </div>

        {/* Selected */}
        {selectedSymptoms.length > 0 && (
          <p className="text-center text-slate-500 mb-4">
            {t.selected(selectedSymptoms.length)}
          </p>
        )}

        {/* Buttons */}
        <div className="flex gap-4 justify-center">
          <button
            onClick={analyzeSymptoms}
            disabled={loading}
            className="bg-emerald-600 px-6 py-2 rounded"
          >
            {loading ? t.analyzing : t.analyze}
          </button>

          <button
            onClick={resetAll}
            className="bg-slate-700 px-6 py-2 rounded"
          >
            {t.reset}
          </button>
        </div>

        {/* Results */}
        {results && results.length > 0 && (
          <div className="mt-6">
            <p className="mb-2">{t.recommendation}</p>

            {results.map((r) => (
              <div key={r.disease}>
                {r.disease} - {r.pct}%
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}