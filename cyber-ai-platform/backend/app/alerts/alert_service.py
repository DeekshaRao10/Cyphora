class AlertService:

    def create_alert(
        self,
        user_id: str,
        risk_score: int,
        anomalies: list,
        decision: str
    ):

        severity = "LOW"

        if risk_score >= 70:
            severity = "HIGH"

        elif risk_score >= 40:
            severity = "MEDIUM"

        print(
            f"[ALERT]"
            f" USER={user_id}"
            f" RISK={risk_score}"
        )

        return {

            "alert_created":
            True,

            "severity":
            severity,

            "decision":
            decision,

            "anomalies":
            anomalies
        }