import { useState } from "react";
import axios from "axios";

function App() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [loading, setLoading] = useState(false);

  const [securityResult, setSecurityResult] = useState(null);

  const handleLogin = async () => {
    try {
      setLoading(true);

      const response = await axios.post(
        "http://127.0.0.1:8000/login",
        {
          email: email,
          password: password,
        }
      );

      console.log("BACKEND RESPONSE:");
      console.log(response.data);

      setSecurityResult({
        email: response.data.email,
        ip: response.data.ip,
        country: response.data.country,
        threatScore: response.data.threat_score,
        decision: response.data.decision,
        reason: response.data.reason,
        executed: response.data.executed,
      });
    } catch (error) {
      console.error(error);
      alert("Backend connection failed");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div
      style={{
        backgroundColor: "#06133b",
        minHeight: "100vh",
        padding: "50px",
        color: "white",
        fontFamily: "Arial",
      }}
    >
      <h1
        style={{
          fontSize: "55px",
          marginBottom: "40px",
        }}
      >
        AI Security Operations Center
      </h1>

      {/* Email Input */}
      <input
        type="email"
        placeholder="Enter email"
        value={email}
        onChange={(e) => setEmail(e.target.value)}
        style={{
          width: "650px",
          padding: "20px",
          fontSize: "20px",
          borderRadius: "15px",
          border: "2px solid gray",
          marginBottom: "20px",
          display: "block",
        }}
      />

      {/* Password Input */}
      <input
        type="password"
        placeholder="Enter password"
        value={password}
        onChange={(e) => setPassword(e.target.value)}
        style={{
          width: "650px",
          padding: "20px",
          fontSize: "20px",
          borderRadius: "15px",
          border: "2px solid gray",
          marginBottom: "20px",
          display: "block",
        }}
      />

      {/* Login Button */}
      <button
        onClick={handleLogin}
        disabled={loading}
        style={{
          width: "650px",
          padding: "20px",
          border: "none",
          borderRadius: "15px",
          background:
            "linear-gradient(to right, #2563eb, #9333ea)",
          color: "white",
          fontSize: "28px",
          cursor: "pointer",
          marginBottom: "40px",
        }}
      >
        {loading
          ? "🔍 AI Checking..."
          : "🚀 Secure Login"}
      </button>

      {/* Security Result */}
      {securityResult && (
        <div
          style={{
            width: "900px",
            backgroundColor: "#18244d",
            borderRadius: "25px",
            padding: "40px",
            border: "2px solid #64748b",
            boxShadow:
              "0px 0px 25px rgba(255,255,255,0.2)",
          }}
        >
          <h2
            style={{
              fontSize: "40px",
              marginBottom: "30px",
            }}
          >
            🤖 AI Security Result
          </h2>

          <p>
            <strong>📧 Email:</strong>{" "}
            {securityResult.email}
          </p>
          <hr />

          <p>
            <strong>🌍 IP Address:</strong>{" "}
            {securityResult.ip}
          </p>
          <hr />

          <p>
            <strong>📍 Country:</strong>{" "}
            {securityResult.country}
          </p>
          <hr />

          <p>
            <strong>⚠️ Threat Score:</strong>{" "}
            {securityResult.threatScore}
          </p>
          <hr />

          <p>
            <strong>🧠 Decision:</strong>{" "}
            {securityResult.decision}
          </p>
          <hr />

          <p>
            <strong>📝 Reason:</strong>{" "}
            {securityResult.reason}
          </p>
          <hr />

          <p>
            <strong>⚡ Executed:</strong>{" "}
            {securityResult.executed}
          </p>
        </div>
      )}
    </div>
  );
}

export default App;