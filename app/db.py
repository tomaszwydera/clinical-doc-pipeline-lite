cases = []

def save_case(data, alerts):
    case = {
        "data": data,
        "alerts": alerts,
        "status": "REVIEW" if alerts else "OK"
    }
    cases.append(case)
    return case

def get_cases():
    return cases 
