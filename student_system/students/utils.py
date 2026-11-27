
import requests


def get_external_data(user_id):
    try:
        response = requests.get(
            f"https://jsonplaceholder.typicode.com/users/{user_id}",
            timeout=5
        )

        response.raise_for_status()

        return {
            "data": response.json(),
            "error": None
        }

    except requests.Timeout:
        return {
            "data": None,
            "error": "External service timed out"
        }

    except requests.RequestException:
        return {
            "data": None,
            "error": "External service failed"
        }
