import AgentPanel from "../components/AgentPanel";

function Dashboard() {
    return (
        <div
            style={{
                background: "#020B2D",
                minHeight: "100vh",
                padding: "40px",
            }}
        >
            <h1
                style={{
                    color: "white",
                    fontSize: "64px",
                    fontWeight: "bold",
                    marginBottom: "40px",
                }}
            >
                AI Security Operations Center
            </h1>

            <AgentPanel />
        </div>
    );
}

export default Dashboard;