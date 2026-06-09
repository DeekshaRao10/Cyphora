function DashboardStats() {
    const stats = [
        {
            title: "Threats Detected",
            value: "24",
        },
        {
            title: "Blocked IPs",
            value: "13",
        },
        {
            title: "AI Decisions",
            value: "142",
        },
        {
            title: "Security Score",
            value: "91%",
        },
    ];

    return (
        <div
            style={{
                display: "grid",
                gridTemplateColumns:
                    "repeat(4, 1fr)",
                gap: "20px",
                marginTop: "30px",
            }}
        >
            {stats.map((item, index) => (
                <div
                    key={index}
                    style={{
                        background: "#111827",
                        padding: "20px",
                        borderRadius: "10px",
                    }}
                >
                    <h3
                        style={{
                            color: "#9CA3AF",
                        }}
                    >
                        {item.title}
                    </h3>

                    <h1>{item.value}</h1>
                </div>
            ))}
        </div>
    );
}

export default DashboardStats;