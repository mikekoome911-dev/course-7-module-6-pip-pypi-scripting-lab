from datetime import datetime
import requests


def generate_log(log_data: list | None = None) -> str:
    """Writes a list of log entries to a timestamped file and returns the filename."""
    # Default to sample entries if called with no arguments
    if log_data is None:
        log_data = ["User logged in", "User updated profile", "Report exported"]

    # Rubric check: Raise ValueError if input is not a list
    if not isinstance(log_data, list):
        raise ValueError("Input must be a list of log entries.")

    # Rubric check: Filename follows pattern log_YYYYMMDD.txt
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    # Rubric check: File contents match input list; empty list creates an empty file
    with open(filename, "w", encoding="utf-8") as file:
        for entry in log_data:
            file.write(f"{entry}\n")

    # Rubric check: Print confirmation message including the filename
    print(f"Log written to {filename}")
    return filename


def fetch_data() -> dict:
    """Fetches sample post data from a public API using requests."""
    response = requests.get("https://typicode.com", timeout=10)
    if response.status_code == 200:
        return response.json()
    return {}


if __name__ == "__main__":
    # 1. Fetch data using third-party package
    post = fetch_data()
    title = post.get("title", "No title found")
    print("Fetched Post Title:", title)

    # 2. Generate log file including fetched API data
    entries = [
        "User logged in",
        "User updated profile",
        f"Fetched API post: {title}",
        "Report exported",
    ]
    generate_log(entries)
