function FirewallPanel() {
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
                Firewall Actions
            </h2>

            <div
                style={{
                    marginTop: "20px",
                    lineHeight: "2",
                }}
            >
                <p>
                    🚫 Blocked IP:
                    185.24.2.10
                </p>

                <p>
                    ⏳ Temp Block:
                    103.45.67.89
                </p>

                <p>
                    ✅ Allowed:
                    192.168.1.10
                </p>
            </div>
        </div>
    );
}

export default FirewallPanel;