class IPReputationService:

    def check_ip(
        self,
        ip: str
    ):

        suspicious_ips = [

            "185.24.2.10",

            "192.168.99.99",

            "103.45.67.89"
        ]

        if ip in suspicious_ips:

            return {
                "malicious": True,
                "score": 35
            }

        return {
            "malicious": False,
            "score": 0
        }