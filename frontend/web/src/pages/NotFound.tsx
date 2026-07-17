import { Link } from "react-router-dom";

export default function NotFound() {
  return (
    <div
      style={{
        background: "#0F172A",
        color: "white",
        minHeight: "100vh",
        display: "flex",
        justifyContent: "center",
        alignItems: "center",
        flexDirection: "column",
      }}
    >
      <h1>404</h1>

      <p>Page Not Found</p>

      <Link
        to="/"
        style={{
          color: "#7C3AED",
          marginTop: "20px",
        }}
      >
        Go Home
      </Link>
    </div>
  );
}