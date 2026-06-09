class GeoService:

    def impossible_travel(
        self,
        previous_country: str,
        current_country: str
    ) -> bool:
        """
        Detect impossible travel.

        Example:
        India -> Russia
        in short duration
        """

        if not previous_country:
            return False

        if (
            previous_country.lower()
            != current_country.lower()
        ):
            return True

        return False

    def geo_risk_score(
        self,
        previous_country: str,
        current_country: str
    ):

        anomalies = []
        score = 0

        if self.impossible_travel(
            previous_country,
            current_country
        ):

            score += 25

            anomalies.append(
                "IMPOSSIBLE_TRAVEL"
            )

        return {
            "score": score,
            "anomalies": anomalies
        }