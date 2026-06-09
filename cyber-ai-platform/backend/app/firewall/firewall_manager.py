class FirewallManager:

    def block_ip(
        self,
        ip: str
    ):

        print(
            f"[FIREWALL] "
            f"BLOCKING IP: {ip}"
        )

        return {
            "status": "blocked",
            "ip": ip
        }

    def temp_block_ip(
        self,
        ip: str,
        minutes: int = 30
    ):

        print(
            f"[FIREWALL] "
            f"TEMP BLOCK: {ip}"
        )

        return {
            "status":
            "temporary_block",

            "ip":
            ip,

            "duration":
            minutes
        }

    def allow_ip(
        self,
        ip: str
    ):

        return {
            "status":
            "allowed",

            "ip":
            ip
        }