import os
import csv
import cv2


class Preprocessor:
    """This class cuts mouse data into small parts and saves each part as an image."""

    def __init__(self, mapper, segment_size=50):
        self.mapper = mapper              # Used to draw the image
        self.segment_size = segment_size  # Number of events in one image
        self.metadata = []                # Store image path and user name

    def process_user(self, user, sessions, output_folder):
        """
        Take all sessions of one user,
        break them into equal pieces,
        and save each piece as a picture.
        """
        os.makedirs(output_folder, exist_ok=True)  # Create folder if missing
        count = 0  # To count saved images

        # Go through every session of the user
        for session in sessions:

            # Cut into parts of fixed size
            for i in range(0, len(session), self.segment_size):
                part = session[i:i + self.segment_size]

                # Only use complete parts
                if len(part) == self.segment_size:

                    # Make image using mapper
                    img = self.mapper.draw(part)
                    img_path = os.path.join(output_folder, f"{user}_{count}.jpg")

                    # Save image to folder
                    cv2.imwrite(img_path, img)

                    # Store info for training later
                    self.metadata.append([img_path, user])

                    count += 1

        print(f"{user}: {count} images saved.")  # Show how many were saved

    def save_metadata(self, path):
        """Save image paths and user names to a CSV file."""
        with open(path, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["image_path", "user"])  # Header
            writer.writerows(self.metadata)         # All stored data
