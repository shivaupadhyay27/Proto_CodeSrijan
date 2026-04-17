export default function DiabetesForm({ onBack }) {
  return (
    <div className="p-10 max-w-4xl mx-auto text-white bg-[#020617]">
      <button onClick={onBack} className="text-blue-400 mb-4">← Back</button>
      <h2 className="text-3xl font-bold mb-8">Diabetes Risk Check</h2>
      <div className="grid grid-cols-2 gap-6">
        <input placeholder="Glucose (mg/dL)" className="bg-[#0f172a] border border-slate-700 p-4 rounded-lg" />
        <input placeholder="BMI" className="bg-[#0f172a] border border-slate-700 p-4 rounded-lg" />
      </div>
      <button className="mt-8 w-full bg-blue-600 p-4 rounded-lg font-bold">Analyze Risk</button>
    </div>
  );
}