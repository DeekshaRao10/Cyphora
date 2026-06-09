class AnomalyDetector:

    def detect(
        self,
        current_country: str,
        previous_country: str,
        current_device: str,
        known_devices: list
    ):

        anomalies = []

        # GEO anomaly
        if (
            previous_country
            and (
                current_country
                != previous_country
            )
        ):

            anomalies.append(
                "GEO_ANOMALY"
            )

        # New Device
        if (
            current_device
            not in known_devices
        ):

            anomalies.append(
                "NEW_DEVICE"
            )

        return anomalies