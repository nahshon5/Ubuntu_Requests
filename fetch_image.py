import os
import requests
from urllib.parse import urlparse
import hashlib

def get_filename_from_url(url):
    """Extract filename from URL, or generate a safe one."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename or "." not in filename:
        filename = f"image_{hashlib.md5(url.encode()).hexdigest()}.jpg"
    return filename

def is_duplicate(filepath, content):
    """Check if file with same content already exists to avoid duplicates."""
    if os.path.exists(filepath):
        with open(filepath, "rb") as f:
            existing_content = f.read()
            return hashlib.md5(existing_content).hexdigest() == hashlib.md5(content).hexdigest()
    return False

def fetch_images(urls):
    """Download one or more images safely."""
    os.makedirs("Fetched_Images", exist_ok=True)

    for url in urls:
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()

            # Check Content-Type header
            content_type = response.headers.get("Content-Type", "")
            if not content_type.startswith("image/"):
                print(f"✗ Skipped (not an image): {url}")
                continue

            filename = get_filename_from_url(url)
            filepath = os.path.join("Fetched_Images", filename)

            # Prevent duplicates
            if is_duplicate(filepath, response.content):
                print(f"⚠ Duplicate skipped: {filename}")
                continue

            # Save image
            with open(filepath, "wb") as f:
                f.write(response.content)

            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Image saved to {filepath}\n")

        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error fetching {url}: {e}")
        except Exception as e:
            print(f"✗ An error occurred for {url}: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Accept multiple URLs separated by commas
    urls = input("Please enter image URL(s), separated by commas:\n").split(",")
    urls = [u.strip() for u in urls if u.strip()]

    fetch_images(urls)

    print("Connection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
