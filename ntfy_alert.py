import requests


PLANT_RULES = {

    "aloe_vera": {

        "min_moisture": 20,
        "max_moisture": 60,

        "min_ph": 6.0,
        "max_ph": 7.5

    },

    "tomato": {

        "min_moisture": 50,
        "max_moisture": 80,

        "min_ph": 5.5,
        "max_ph": 6.8

    },

    "rose": {

        "min_moisture": 40,
        "max_moisture": 75,

        "min_ph": 6.0,
        "max_ph": 7.0

    }

}

def get_plant_status(
    plant_type,
    moisture,
    ph
):

    rules = PLANT_RULES[plant_type]

    issues = []

    if moisture < rules["min_moisture"]:

        issues.append(
            "💧 Needs Water"
        )
    
    elif moisture > rules["max_moisture"]:

        issues.append(
        "💧 Too Much Water"
        )

    if ph < rules["min_ph"]:

        issues.append(
            "🧪 Soil Too Acidic"
        )

    elif ph > rules["max_ph"]:

        issues.append(
            "🧪 Soil Too Alkaline"
        )

    if not issues:

        issues.append(
            "✅ Healthy"
        )

    return issues


def send_alert(message):

    try:

        response = requests.post(

            "https://ntfy.sh/smartplanter-ststephens",

            data=message.encode("utf-8")

        )

        print(
            "Notification status:",
            response.status_code
        )

        print(
            "Notification message:",
            message
        )

    except Exception as e:

        print(
            "Notification error:",
            e
        )