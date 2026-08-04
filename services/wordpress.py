import os
import requests
from dotenv import load_dotenv

load_dotenv(override=True)


def publish_draft(title, content, excerpt="", slug="", featured_media=None):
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
def upload_media(uploaded_file):
    wordpress_url = os.getenv("WORDPRESS_URL")
    username = os.getenv("WORDPRESS_USERNAME")
    app_password = os.getenv("WORDPRESS_APP_PASSWORD")

    endpoint = f"{wordpress_url}/wp-json/wp/v2/media"

    headers = {
        "Content-Disposition": f'attachment; filename="{uploaded_file.name}"',
        "Content-Type": uploaded_file.type,
    }

    response = requests.post(
        endpoint,
        headers=headers,
        data=uploaded_file.getvalue(),
        auth=(username, app_password),
        timeout=60,
    )

    if response.status_code in [200, 201]:
        return True, response.json()

    return False, response.text