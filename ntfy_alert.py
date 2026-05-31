import requests


def get_plant_status(moisture, ph):
    issues = []

    if moisture < 30:
        issues.append("Needs Water")

    if ph < 5.5:
        issues.append("Too Acidic")

    elif ph > 7.5:
        issues.append("Too Alkaline")

    if not issues:
        issues.append("Healthy")

    return issues

def send_alert(message):

    requests.post(
        "https://ntfy.sh/smartplanter-ststephens",
        data=message.encode("utf-8")
    )