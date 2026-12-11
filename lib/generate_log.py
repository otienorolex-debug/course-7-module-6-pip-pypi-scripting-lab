from datetime import datetime
import requests

def generate_log(data):
    if not isinstance(data, list):
        raise ValueError("data must be a list")

    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"
    with open(filename, "w", encoding="utf-8") as file:
        for entry in data:
            file.write(f"{entry}\n")

    print(f"Log file created: {filename}")
    return filename


def main():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/1",
        timeout=10,
    )
    response.raise_for_status()
    post = response.json()
    generate_log([f"Title: {post['title']}", post["body"]])


if __name__ == "__main__":
    main()
