import React from 'react';

export default function LandingPage({ onStart }) {
  return (
    <div className="min-h-screen bg-[#020617] text-white flex flex-col items-center justify-center p-6 relative overflow-hidden">
      {/* Background Glow Effect */}
      <div className="absolute top-[-10%] left-[-10%] w-[40%] h-[40%] bg-blue-900/20 blur-[120px] rounded-full"></div>
      <div className="absolute bottom-[-10%] right-[-10%] w-[40%] h-[40%] bg-emerald-900/10 blur-[120px] rounded-full"></div>

      {/* Navbar Logo Placeholder */}
      <div className="absolute top-8 left-8">
        <h2 className="text-xl font-bold tracking-tighter text-blue-400">Vital<span className="text-white">Check</span></h2>
      </div>

      {/* Hero Badge */}
      <div className="mb-6 animate-fade-in">
        <span className="px-4 py-1.5 rounded-full border border-emerald-500/30 bg-emerald-500/5 text-emerald-400 text-xs font-bold tracking-[0.2em] uppercase">
          • Early Detection Matters
        </span>
      </div>

      {/* Main Heading */}
      <h1 className="text-5xl md:text-7xl font-extrabold text-center max-w-5xl leading-[1.1] mb-8">
        Know Your <span className="text-transparent bg-clip-text bg-gradient-to-r from-blue-400 to-blue-600">Health Risk</span> <br /> 
        Before It Knows You
      </h1>

      {/* Subtext */}
      <p className="text-gray-400 text-lg md:text-xl text-center max-w-2xl mb-12 leading-relaxed">
        Enter your vitals and lifestyle data to get an AI-powered 
        risk estimate for diabetes or heart disease — in under 60 seconds.
      </p>

      {/* CTA Button */}
      <button 
        onClick={onStart}
        className="group relative px-10 py-4 bg-blue-600 hover:bg-blue-500 text-white rounded-full font-bold text-lg transition-all duration-300 shadow-[0_0_40px_rgba(37,99,235,0.3)] hover:shadow-[0_0_60px_rgba(37,99,235,0.5)] transform hover:-translate-y-1"
      >
        <span className="flex items-center gap-2">
          Start AI Screener 
          <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5 group-hover:translate-x-1 transition-transform" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 7l5 5m0 0l-5 5m5-5H6" />
          </svg>
        </span>
      </button>

      {/* Footer Hint */}
      <div className="mt-20 flex gap-8 text-gray-500 text-sm font-medium uppercase tracking-widest">
        <span>AI Powered</span>
        <span>•</span>
        <span>Secure Data</span>
        <span>•</span>
        <span>Instant Results</span>
      </div>
    </div>
  );
}