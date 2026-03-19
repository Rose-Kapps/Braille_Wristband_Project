import subprocess
from datetime import datetime
import os

def capture_image(output_directory):
    # Ensure the output directory exists
    os.makedirs(output_directory, exist_ok=True)

    # Create a timestamped filename
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename = f"image_{timestamp}.jpg"

    # Create the full path for the output file
    filepath = os.path.join(output_directory, filename)

    # Command to capture the image
    command = ['libcamera-jpeg', '-o', filepath]

    try:
        # Run the command
        subprocess.run(command, check=True)
        print(f"Image saved as: {filepath}")
    except subprocess.CalledProcessError as e:
        print(f"An error occurred: {e}")
    
    return filepath
