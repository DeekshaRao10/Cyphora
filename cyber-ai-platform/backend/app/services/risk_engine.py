class RiskEngine:

    def calculate_risk(
        self,
        country: str,
        failed_attempts: int,
        is_new_device: bool,
        ip_reputation_score: int = 0,
        geo_risk_score: int = 0
    ):

        score = 0
        anomalies = []

        high_risk_countries = [
            "Russia",
            "North Korea",
            "Iran",
            "China"
        ]

        # Country Risk
        if country in high_risk_countries:

            score += 30

            anomalies.append(
                "HIGH_RISK_COUNTRY"
            )

        # Failed Attempts
        if failed_attempts >= 3:

            score += 25

            anomalies.append(
                "FAILED_ATTEMPTS"
            )

        # Device Risk
        if is_new_device:

            score += 20

            anomalies.append(
                "NEW_DEVICE"
            )

        # IP Reputation
        if ip_reputation_score > 0:

            score += (
                ip_reputation_score
            )

            anomalies.append(
                "MALICIOUS_IP"
            )

        # Geo Risk
        if geo_risk_score > 0:

            score += (
                geo_risk_score
            )

            anomalies.append(
                "IMPOSSIBLE_TRAVEL"
            )

        # Risk Threshold
        if score >= 70:

            anomalies.append(
                "HIGH_RISK"
            )

        return {
            "risk_score": min(
                score,
                100
            ),
            "anomalies": (
                list(
                    set(anomalies)
                )
            )
        }