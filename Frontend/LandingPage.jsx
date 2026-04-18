import { useEffect, useRef } from "react";
import { useNavigate } from "react-router-dom";
import "./LandingPage.css";

const features = [
  {
    icon: "🩺",
    title: "Smart Symptom Detection",
    desc: "Select symptoms you're experiencing and our AI-powered engine analyzes possible conditions instantly.",
  },
  {
    icon: "🌐",
    title: "Multilingual Support",
    desc: "Available in English, हिंदी, मराठी, বাংলা, తెలుగు, and தமிழ் — healthcare for everyone.",
  },
  {
    icon: "⚡",
    title: "Instant Results",
    desc: "No waiting, no appointments. Get a preliminary health insight in seconds, right from your browser.",
  },
  {
    icon: "🔒",
    title: "Private & Secure",
    desc: "Your health data never leaves your device. We believe privacy is a fundamental right.",
  },
];

const symptoms = [
  "Chest pain", "Fever", "Cough", "Fatigue", "Headache",
  "Nausea", "Blurred vision", "Joint pain", "Night sweats", "Shortness of breath",
];

export default function LandingPage() {
  const navigate = useNavigate();
  const pillsRef = useRef(null);

  useEffect(() => {
    // Floating pills animation stagger
    const pills = pillsRef.current?.querySelectorAll(".pill");
    pills?.forEach((p, i) => {
      p.style.animationDelay = `${i * 0.15}s`;
    });

    // Parallax orbs on mouse move
    const handleMove = (e) => {
      const { innerWidth, innerHeight } = window;
      const x = (e.clientX / innerWidth - 0.5) * 30;
      const y = (e.clientY / innerHeight - 0.5) * 30;
      document.querySelectorAll(".orb").forEach((orb, i) => {
        const factor = (i + 1) * 0.4;
        orb.style.transform = `translate(${x * factor}px, ${y * factor}px)`;
      });
    };
    window.addEventListener("mousemove", handleMove);
    return () => window.removeEventListener("mousemove", handleMove);
  }, []);

  return (
    <div className="landing-root">
      {/* Background orbs */}
      <div className="orb orb-1" />
      <div className="orb orb-2" />
      <div className="orb orb-3" />

      {/* Nav */}
      <nav className="nav">
        <div className="nav-logo">
          <span className="logo-pulse" />
          Health Darpan
        </div>
        <button className="nav-cta" onClick={() => navigate("/symptoms")}>
          Check Symptoms →
        </button>
      </nav>

      {/* Hero */}
      <section className="hero">
        <div className="hero-badge">🏥 AI-Powered Health Insights</div>
        <h1 className="hero-title">
          Know Your Body.<br />
          <span className="gradient-text">Understand Your Health.</span>
        </h1>
        <p className="hero-sub">
          Health Darpan is your personal symptom mirror — select the symptoms
          you feel, and we'll reflect back what your body might be telling you.
          Fast, private, and available in 6 Indian languages.
        </p>

        <div className="hero-actions">
          <button
            className="btn-primary"
            onClick={() => navigate("/symptoms")}
          >
            <span>Start Symptom Check</span>
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5">
              <path d="M5 12h14M12 5l7 7-7 7" />
            </svg>
          </button>
          <p className="hero-note">Free · No sign-up · Results in seconds</p>
        </div>

        {/* Floating symptom pills */}
        <div className="pills-cloud" ref={pillsRef}>
          {symptoms.map((s) => (
            <span key={s} className="pill">
              {s}
            </span>
          ))}
        </div>
      </section>

      {/* How it works */}
      <section className="how-section">
        <h2 className="section-title">How It Works</h2>
        <div className="steps-row">
          {[
            { n: "01", t: "Pick Symptoms", d: "Browse and select all symptoms you're currently experiencing from our comprehensive list." },
            { n: "02", t: "AI Analysis", d: "Our engine cross-references your symptom combination against hundreds of conditions." },
            { n: "03", t: "Get Insights", d: "Receive a clear breakdown of possible conditions with likelihood scores and guidance." },
          ].map((step) => (
            <div className="step-card" key={step.n}>
              <div className="step-num">{step.n}</div>
              <h3>{step.t}</h3>
              <p>{step.d}</p>
            </div>
          ))}
        </div>
      </section>

      {/* Features */}
      <section className="features-section">
        <h2 className="section-title">Why Health Darpan?</h2>
        <div className="features-grid">
          {features.map((f) => (
            <div className="feature-card" key={f.title}>
              <div className="feature-icon">{f.icon}</div>
              <h3>{f.title}</h3>
              <p>{f.desc}</p>
            </div>
          ))}
        </div>
      </section>

      {/* CTA Banner */}
      <section className="cta-banner">
        <h2>Your health check is one click away.</h2>
        <p>No account. No cost. Just answers.</p>
        <button className="btn-primary" onClick={() => navigate("/symptoms")}>
          <span>Check My Symptoms</span>
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5">
            <path d="M5 12h14M12 5l7 7-7 7" />
          </svg>
        </button>
      </section>

      {/* Footer */}
      <footer className="footer">
        <div className="footer-logo">
          <span className="logo-pulse small" />
          Health Darpan
        </div>
        <p>⚠️ For informational purposes only. Always consult a qualified doctor for medical advice.</p>
      </footer>
    </div>
  );
}