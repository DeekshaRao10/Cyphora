import { useState } from "react";
import api from "../api/api";

function AgentPanel() {
    const [email, setEmail] = useState("");
    const [password, setPassword] = useState("");
    const [response, setResponse] = useState(null);
    const [loading, setLoading] = useState(false);

    const login = async () => {
        if (!email || !password) {
            alert("Please enter email and password");
            return;
        }

        try {
            setLoading(true);

            const res = await api.post("/login", {
                email,
                password,
            });

            console.log(res.data);
            setResponse(res.data);
        } catch (error) {
            console.log(error);

            if (error.response?.data) {
                setResponse(error.response.data);
            } else {
                alert("Backend connection failed");
            }
        } finally {
            setLoading(false);
        }
    };

    const getDecisionColor = (action) => {
        switch (action) {
            case "ALLOW":
                return "#00FF99";

            case "BLOCK":
                return "#FF3B3B";

            case "ALERT":
                return "#FFA500";

            case "MFA":
                return "#3B82F6";

            default:
                return "#94A3B8";
        }
    };

    return (
        <div style={containerStyle}>
            <div style={glassCard}>
                <h2 style={titleStyle}>
                    🛡 AI Security Agent Login
                </h2>

                <p style={subtitleStyle}>
                    Intelligent cybersecurity agent
                    powered by AI
                </p>

                <input
                    type="email"
                    placeholder="Enter Email"
                    value={email}
                    onChange={(e) =>
                        setEmail(e.target.value)
                    }
                    style={inputStyle}
                />

                <input
                    type="password"
                    placeholder="Enter Password"
                    value={password}
                    onChange={(e) =>
                        setPassword(
                            e.target.value
                        )
                    }
                    style={inputStyle}
                />

                <button
                    onClick={login}
                    style={buttonStyle}
                >
                    {loading
                        ? "🔍 AI Checking..."
                        : "🚀 Secure Login"}
                </button>

                {response && (
                    <div
                        style={{
                            ...resultCard,
                            border: `2px solid ${getDecisionColor(
                                response
                                    ?.decision
                                    ?.action
                            )}`,
                            boxShadow: `0 0 25px ${getDecisionColor(
                                response
                                    ?.decision
                                    ?.action
                            )}`,
                        }}
                    >
                        <h2
                            style={{
                                marginBottom:
                                    "25px",
                            }}
                        >
                            🤖 AI Security Result
                        </h2>

                        <InfoRow
                            label="📧 Email"
                            value={
                                response.email
                            }
                        />

                        <InfoRow
                            label="🌍 IP Address"
                            value={
                                response.ip
                            }
                        />

                        <InfoRow
                            label="📍 Country"
                            value={
                                response.country
                            }
                        />

                        <InfoRow
                            label="⚠ Threat Score"
                            value={
                                response.risk_score
                            }
                        />

                        <div
                            style={{
                                marginBottom:
                                    "15px",
                            }}
                        >
                            <strong>
                                🧠 Decision:
                            </strong>

                            <span
                                style={{
                                    marginLeft:
                                        "10px",
                                    padding:
                                        "10px 18px",
                                    borderRadius:
                                        "12px",
                                    background:
                                        getDecisionColor(
                                            response
                                                ?.decision
                                                ?.action
                                        ),
                                    color:
                                        "black",
                                    fontWeight:
                                        "bold",
                                }}
                            >
                                {
                                    response
                                        ?.decision
                                        ?.action
                                }
                            </span>
                        </div>

                        <InfoRow
                            label="📝 Reason"
                            value={
                                response
                                    ?.decision
                                    ?.reason
                            }
                        />

                        <InfoRow
                            label="⚡ Executed"
                            value={
                                response
                                    ?.decision
                                    ?.executed
                                    ? "YES"
                                    : "NO"
                            }
                        />
                    </div>
                )}
            </div>
        </div>
    );
}

function InfoRow({
    label,
    value,
}) {
    return (
        <div style={rowStyle}>
            <strong>{label}:</strong>
            <span>{value}</span>
        </div>
    );
}

const containerStyle = {
    display: "flex",
    justifyContent: "center",
    marginTop: "30px",
};

const glassCard = {
    width: "850px",
    background:
        "rgba(255,255,255,0.05)",
    backdropFilter:
        "blur(15px)",
    border:
        "1px solid rgba(255,255,255,0.1)",
    borderRadius: "25px",
    padding: "40px",
    boxShadow:
        "0 0 40px rgba(0,0,0,0.5)",
};

const titleStyle = {
    color: "white",
    fontSize: "36px",
    marginBottom: "10px",
};

const subtitleStyle = {
    color: "#94A3B8",
    marginBottom: "30px",
};

const inputStyle = {
    width: "100%",
    padding: "18px",
    marginBottom: "18px",
    borderRadius: "14px",
    border:
        "1px solid rgba(255,255,255,0.1)",
    background:
        "rgba(255,255,255,0.08)",
    color: "white",
    fontSize: "16px",
    outline: "none",
    boxSizing: "border-box",
};

const buttonStyle = {
    width: "100%",
    padding: "18px",
    borderRadius: "14px",
    border: "none",
    background:
        "linear-gradient(90deg,#2563EB,#7C3AED)",
    color: "white",
    fontWeight: "bold",
    fontSize: "18px",
    cursor: "pointer",
    marginTop: "10px",
};

const resultCard = {
    marginTop: "35px",
    background:
        "rgba(255,255,255,0.04)",
    padding: "30px",
    borderRadius: "20px",
    color: "white",
};

const rowStyle = {
    display: "flex",
    justifyContent:
        "space-between",
    marginBottom: "16px",
    borderBottom:
        "1px solid rgba(255,255,255,0.08)",
    paddingBottom: "10px",
};

export default AgentPanel;