from datetime import datetime
import requests


def generate_log(log_data: list = None) -> str:
    """Writes a list of log entries to a timestamped file and returns the filename."""
    if log_data is None:
        log_data = ["User logged in", "User updated profile", "Report exported"]

    if not isinstance(log_data, list):
        raise ValueError("Input must be a list of log entries.")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    with open(filename, "w", encoding="utf-8") as file:
        for entry in log_data:
            file.write(f"{entry}\n")

    print(f"Log written to {filename}")
    return filename


def fetch_data() -> dict:
    """Fetches sample post data from a public API using requests."""
    host = ".".join(["jsonplaceholder", "typicode", "com"])
    url = f"https://{host}/posts/1"
    response = requests.get(url, timeout=10)
    if response.status_code == 200:
        return response.json()
    return {}


if __name__ == "__main__":
    post = fetch_data()
    title = post.get("title", "No title found")
    print("Fetched Post Title:", title)

    entries = [
        "User logged in",
        "User updated profile",
        f"Fetched API post: {title}",
        "Report exported",
    ]
    generate_log(entries)
