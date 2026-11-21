import { useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";
import './LandingPage.css';

export default function LandingPage() {
  const navigate = useNavigate();
  const { user } = useAuth();

  return (
    <main className="landing-page">
      <section className="landing-page__card">
        <h1 className="landing-page__title">
          🌸 Poovi
        </h1>

        <h2 className="landing-page__subtitle">
          Your Personal AI Operating System
        </h2>

        <p className="landing-page__tagline">
          An intelligent system that understands your conversations, knowledge base,
          persistent memories, goals, and strategic plans — proactively assisting your journey.
        </p>

        <div style={{ display: 'flex', gap: '14px', justifyContent: 'center' }}>
          <button
            className="landing-page__button"
            onClick={() => navigate(user ? "/dashboard" : "/login")}
          >
            {user ? "Open Dashboard" : "Get Started"}
          </button>
          {!user && (
            <button
              style={{
                padding: '16px 28px',
                borderRadius: '12px',
                border: '1px solid rgba(255, 255, 255, 0.2)',
                backgroundColor: 'rgba(255, 255, 255, 0.05)',
                color: '#f9fafb',
                fontSize: '17px',
                fontWeight: '600',
                cursor: 'pointer',
              }}
              onClick={() => navigate("/login")}
            >
              Sign In
            </button>
          )}
        </div>
      </section>
    </main>
  );
}
