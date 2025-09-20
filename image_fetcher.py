"""
Python Assignment: Image Fetcher
--------------------------------
This script fetches images from user-provided URLs and saves them
to a local directory called 'Fetched_Images'.

Ubuntu Principles applied:
1. Community   - Connects to the wider web.
2. Respect     - Handles errors gracefully.
3. Sharing     - Organizes fetched images for reuse.
4. Practicality- Provides a useful real-world tool.
"""

import os
import requests
from urllib.parse import urlparse
import uuid
import hashlib

# Directory where images will be stored
SAVE_DIR = "Fetched_Images"
os.makedirs(SAVE_DIR, exist_ok=True)

def sanitize_filename(filename: str) -> str:
    """Ensure filename is valid and unique if missing."""
    return filename if filename else f"image_{uuid.uuid4().hex}.jpg"

def get_content_hash(content: bytes) -> str:
    """Return a SHA-256 hash of the file content to detect duplicates."""
    return hashlib.sha256(content).hexdigest()

def download_image(url: str, downloaded_hashes: set):
    """Download a single image from a URL and save it locally."""
    try:
        # Use a friendly User-Agent for respect to servers
        headers = {"User-Agent": "Ubuntu-ImageFetcher/1.0"}
        response = requests.get(url, timeout=10, headers=headers)
        response.raise_for_status()

        # Check headers before saving
        content_type = response.headers.get("Content-Type", "")
        if not content_type.startswith("image/"):
            print(f"⚠ Skipped: {url} (Not an image, Content-Type={content_type})")
            return

        # Prevent duplicates using hash
        file_hash = get_content_hash(response.content)
        if file_hash in downloaded_hashes:
            print(f"🔁 Duplicate skipped: {url}")
            return
        downloaded_hashes.add(file_hash)

        # Extract filename or create one
        parsed_url = urlparse(url)
        filename = sanitize_filename(os.path.basename(parsed_url.path))
        filepath = os.path.join(SAVE_DIR, filename)

        # Save in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✅ Saved: {filepath}")

    except requests.exceptions.RequestException as e:
        print(f"⚠ Error fetching {url}: {e}")

def main():
    # Allow multiple URLs (space-separated)
    urls = input("Enter one or more image URLs (separated by spaces):\n").split()
    downloaded_hashes = set()

    for url in urls:
        download_image(url.strip(), downloaded_hashes)

if _name_ == "_main_":
    main()