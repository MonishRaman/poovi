import { useNavigate } from "react-router-dom";
import './LandingPage.css';

export default function LandingPage() {
  const navigate = useNavigate();

  return (
    <main className="landing-page">
      <section className="landing-page__card">
        <h1 className="landing-page__title">
          🌸 Poovi
        </h1>

        <h2 className="landing-page__subtitle">
          Your Personal Intelligence Platform
        </h2>

        <p className="landing-page__tagline">
          Your AI companion that remembers your journey and helps you achieve your goals.
        </p>

        <button
          className="landing-page__button"
          onClick={() => navigate("/dashboard")}
        >
          Get Started
        </button>
      </section>
    </main>
  );
}