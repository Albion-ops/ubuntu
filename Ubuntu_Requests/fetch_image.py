"""
Starlet Technologies - Ubuntu Requests Project
-----------------------------------------------
This script fetches images from the web, following Ubuntu principles:
- Community: Connects to the wider web community by retrieving shared resources.
- Respect: Handles errors gracefully without crashing the program.
- Sharing: Organizes fetched images into a dedicated directory for reuse.
- Practicality: Provides a simple, real-world tool for downloading images.

Repository: Ubuntu_Requests
Author: Starlet Technologies
"""

import os
import requests
from urllib.parse import urlparse
import uuid

def fetch_image():
    # Prompt the user for an image URL
    image_url = input("Please enter the image URL: ").strip()

    if not image_url:
        print("⚠️ No URL provided. Exiting gracefully.")
        return

    # Directory where images will be saved
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try:
        # Send request to fetch the image
        response = requests.get(image_url, timeout=10)
        response.raise_for_status()  # Raise HTTPError for bad responses

        # Try to extract filename from URL
        parsed_url = urlparse(image_url)
        filename = os.path.basename(parsed_url.path)

        # If filename is empty, generate one
        if not filename:
            filename = f"image_{uuid.uuid4().hex}.jpg"

        save_path = os.path.join(save_dir, filename)

        # Save the image in binary mode
        with open(save_path, "wb") as file:
            file.write(response.content)

        print(f"✅ Image successfully fetched and saved as: {save_path}")

    except requests.exceptions.HTTPError as http_err:
        print(f"❌ HTTP error occurred: {http_err}")
    except requests.exceptions.ConnectionError:
        print("❌ Connection error. Please check your internet connection.")
    except requests.exceptions.Timeout:
        print("❌ Request timed out. Please try again later.")
    except Exception as err:
        print(f"❌ An unexpected error occurred: {err}")

if __name__ == "__main__":
    print("🌍 Welcome to Starlet Technologies - Ubuntu Requests Image Fetcher")
    fetch_image()
