export default function LandingPage({ onStart }) {
  return (
    <div className="min-h-screen bg-[#020617] text-white flex flex-col items-center justify-center p-6 text-center">
      <div className="absolute top-6 left-6 text-blue-400 font-bold text-xl">VitalCheck</div>
      
      <span className="text-xs font-bold tracking-widest text-emerald-400 border border-emerald-400/30 px-3 py-1 rounded-full mb-6">
        EARLY DETECTION MATTERS
      </span>
      
      <h1 className="text-5xl md:text-7xl font-bold mb-6 max-w-4xl leading-tight">
        Know Your <span className="text-blue-500">Health Risk</span> <br /> Before It Knows You
      </h1>
      
      <p className="text-gray-400 max-w-xl mb-10 text-lg">
        Enter your vitals and lifestyle data to get an AI-powered risk estimate for diabetes or heart disease — in under 60 seconds.
      </p>
      
      <button 
        onClick={onStart}
        className="bg-blue-600 hover:bg-blue-700 text-white px-8 py-4 rounded-full font-bold text-lg transition-all transform hover:scale-105 shadow-lg shadow-blue-500/20"
      >
        Start AI Screener →
      </button>
    </div>
  );
}