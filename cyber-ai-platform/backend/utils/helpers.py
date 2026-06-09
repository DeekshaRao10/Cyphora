import requests


# -------------------------
# GET PUBLIC IP
# -------------------------
def get_public_ip():

    try:

        response = requests.get(
            "https://api64.ipify.org?format=json",
            timeout=5
        )

        return response.json()[
            "ip"
        ]

    except:

        return "127.0.0.1"


# -------------------------
# GET COUNTRY FROM IP
# -------------------------
def get_country(ip):

    try:

        response = requests.get(
            f"http://ip-api.com/json/{ip}",
            timeout=5
        )

        data = response.json()

        return data.get(
            "country",
            "Unknown"
        )

    except:

        return "Unknown"