class RuleEngine:

    def apply_rules(
        self,
        action: str,
        ip: str,
        firewall
    ):

        if action == "BLOCK":

            return firewall.block_ip(
                ip
            )

        if action == "TEMP_BLOCK":

            return firewall.temp_block_ip(
                ip
            )

        if action == "ALLOW":

            return firewall.allow_ip(
                ip
            )

        if action == "MFA":

            return {
                "status":
                "require_mfa",

                "ip":
                ip
            }

        return {
            "status":
            "unknown_action"
        }