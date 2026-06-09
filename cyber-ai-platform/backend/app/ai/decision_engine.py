class DecisionEngine:

    def decide(
        self,
        risk_score
    ):

        if risk_score >= 80:
            return "BLOCK"

        elif risk_score >= 50:
            return "MFA"

        return "ALLOW"