function RiskCard() {
    return (
        <div
            style={{
                background: "#111827",
                padding: "25px",
                borderRadius: "14px",
                marginTop: "30px",
            }}
        >
            <h2>
                Current Threat Level
            </h2>

            <div
                style={{
                    background: "#7F1D1D",
                    color: "#FCA5A5",
                    padding: "12px",
                    borderRadius: "8px",
                    marginTop: "15px",
                    width: "200px",
                    textAlign: "center",
                    fontWeight: "bold",
                }}
            >
                HIGH RISK
            </div>

            <p
                style={{
                    color: "#9CA3AF",
                    marginTop: "20px",
                }}
            >
                Multiple suspicious login
                attempts detected.
            </p>
        </div>
    );
}

export default RiskCard;