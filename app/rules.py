 
def detect_alerts(data):
    alerts = []

    if data["Hb"] and data["Hb"] < 10:
        alerts.append("Possible anemia")

    if data["WBC"] and data["WBC"] > 10:
        alerts.append("Possible infection")

    return alerts
