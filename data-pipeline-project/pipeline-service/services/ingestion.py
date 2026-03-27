import requests

FLASK_URL = "http://mock-server:5000/api/customers"

def fetch_all_customers():
    page = 1
    limit = 10
    all_data = []

    while True:
        response = requests.get(FLASK_URL, params={"page": page, "limit": limit})
        data = response.json()

        customers = data["data"]
        if not customers:
            break

        all_data.extend(customers)
        page += 1

    return all_data