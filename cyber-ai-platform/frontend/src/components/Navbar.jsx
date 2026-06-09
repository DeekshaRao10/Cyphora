function Navbar() {
    return (
        <div
            style={{
                display: "flex",
                justifyContent: "space-between",
                alignItems: "center",
                background: "#111827",
                padding: "20px 40px",
                borderBottom: "1px solid #1F2937",
            }}
        >
            <div>
                <h2
                    style={{
                        color: "#3B82F6",
                        margin: 0,
                    }}
                >
                    CYPHORAA
                </h2>
            </div>

            <div
                style={{
                    display: "flex",
                    gap: "30px",
                    color: "#D1D5DB",
                    fontWeight: "500",
                }}
            >
                <span>Dashboard</span>
                <span>Threat Monitor</span>
                <span>Firewall</span>
                <span>Alerts</span>
            </div>
        </div>
    );
}

export default Navbar;