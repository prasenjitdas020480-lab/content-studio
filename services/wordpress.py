import os
import requests
from dotenv import load_dotenv

load_dotenv(override=True)


def publish_draft(title, content, excerpt="", slug=""):
    wordpress_url = os.getenv("WORDPRESS_URL")
    username = os.getenv("WORDPRESS_USERNAME")
    app_password = os.getenv("WORDPRESS_APP_PASSWORD")

    print("URL:", wordpress_url)
    print("Username:", username)
    print("Password loaded:", bool(app_password))

    endpoint = f"{wordpress_url}/wp-json/wp/v2/posts"

    data = {
        "title": title,
        "content": content,
        "excerpt": excerpt,
        "slug": slug,
        "status": "draft",
    }

    response = requests.post(
        endpoint,
        json=data,
        auth=(username, app_password),
        timeout=30,
    )

    if response.status_code in [200, 201]:
        return True, response.json()

    return False, response.text