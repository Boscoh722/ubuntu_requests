import os
import requests
from urllib.parse import urlparse

def create_directory():
    """Create Fetched_Images directory if it doesn't exist."""
    os.makedirs("Fetched_Images", exist_ok=True)

def get_filename_from_url(url):
    """Extract filename from URL or generate a default one."""
    parsed_url = urlparse(url)
    filename = os.path.basename(parsed_url.path)
    if not filename:
        filename = "downloaded_image.jpg"  # Default filename if none extracted
    return filename

def download_image(url):
    """Download image from URL and save to Fetched_Images directory."""
    try:
    
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Check for HTTP errors

       
        if 'image' not in response.headers.get('Content-Type', '').lower():
            print("Error: The provided URL does not point to an image.")
            return

     
        create_directory()

      
        filename = get_filename_from_url(url)
        save_path = os.path.join("Fetched_Images", filename)

        with open(save_path, 'wb') as file:
            file.write(response.content)
        print(f"Image successfully downloaded and saved to {save_path}")

    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
    except requests.exceptions.ConnectionError:
        print("Error: Failed to connect to the server. Please check your internet connection.")
    except requests.exceptions.Timeout:
        print("Error: The request timed out.")
    except requests.exceptions.RequestException as err:
        print(f"An error occurred: {err}")
    except IOError as io_err:
        print(f"Error saving the image: {io_err}")

def main():
    """Main function to prompt user for URL and download the image."""
    print("Welcome to the Image Downloader!")
    url = input("Please enter the URL of the image to download: ")
    
    if not url:
        print("Error: No URL provided.")
        return
    
    download_image(url)

if __name__ == "__main__":
    main()