function AlertPanel() {
    const alerts = [
        {
            time: "12:41 PM",
            event:
                "Russia Login",
            action:
                "BLOCKED",
        },
        {
            time: "12:45 PM",
            event:
                "India Login",
            action:
                "ALLOWED",
        },
        {
            time: "12:50 PM",
            event:
                "Impossible Travel",
            action:
                "MFA REQUIRED",
        },
    ];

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
                Live Security Events
            </h2>

            <div
                style={{
                    marginTop: "20px",
                }}
            >
                {alerts.map(
                    (
                        alert,
                        index
                    ) => (
                        <div
                            key={index}
                            style={{
                                marginBottom:
                                    "15px",
                            }}
                        >
                            <strong>
                                {
                                    alert.time
                                }
                            </strong>

                            {" — "}

                            {
                                alert.event
                            }

                            {" → "}

                            <span
                                style={{
                                    color:
                                        "#F87171",
                                }}
                            >
                                {
                                    alert.action
                                }
                            </span>
                        </div>
                    )
                )}
            </div>
        </div>
    );
}

export default AlertPanel;