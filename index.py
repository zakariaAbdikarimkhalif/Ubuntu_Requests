import requests
import os
import hashlib
from urllib.parse import urlparse

def sanitize_filename(filename):
    """Ensure filename is safe and valid"""
    return "".join(c for c in filename if c.isalnum() or c in (' ', '.', '_')).rstrip()

def get_filename_from_url(url):
    """Extract filename from URL or generate one"""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename:  # Fallback if URL ends with /
        filename = "downloaded_image.jpg"
    return sanitize_filename(filename)

def file_already_exists(filepath, content):
    """Prevent duplicates by checking file hash"""
    if not os.path.exists(filepath):
        return False
    with open(filepath, "rb") as f:
        existing_hash = hashlib.sha256(f.read()).hexdigest()
    new_hash = hashlib.sha256(content).hexdigest()
    return existing_hash == new_hash

def fetch_image(url, save_dir="Fetched_Images"):
    """Download and save an image from a given URL"""
    try:
        # Create directory if it doesn't exist
        os.makedirs(save_dir, exist_ok=True)

        # Fetch with safety headers
        headers = {"User-Agent": "Ubuntu-Image-Fetcher/1.0"}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        # Security precaution: check content type
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"✗ Skipped (Not an image): {url}")
            return

        # Get filename
        filename = get_filename_from_url(url)
        filepath = os.path.join(save_dir, filename)

        # Prevent duplicates
        if os.path.exists(filepath) and file_already_exists(filepath, response.content):
            print(f"⟳ Duplicate skipped: {filename}")
            return

        # Save file
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Allow multiple URLs separated by spaces
    urls = input("Please enter one or more image URLs (separated by spaces): ").split()

    for url in urls:
        fetch_image(url)

    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
