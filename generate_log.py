
from datetime import datetime
import requests


def fetch_data():
    """Fetch a sample post from a public API."""
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/1",
        timeout=10
    )
    response.raise_for_status()
    return response.json()


def generate_log(data):
    if not isinstance(data, list):
        raise ValueError("Input data must be a list")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    with open(filename, "w", encoding="utf-8") as file:
        for entry in data:
            file.write(f"{entry}\n")

    print(f"Log written to {filename}")
    return filename


if __name__ == "__main__":
    log_data = [
        "User logged in",
        "User updated profile",
        "Report exported"
    ]

    generate_log(log_data)

    try:
        post = fetch_data()
        print("Fetched Post Title:", post.get("title", "No title found"))
    except requests.RequestException as error:
        print("API request failed:", error)
