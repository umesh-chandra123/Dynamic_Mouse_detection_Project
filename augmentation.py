import os
import cv2
import random
import numpy as np


class Augmenter:
    """This class makes more images by changing them in small ways."""

    def __init__(self, target_count=18000):
        self.target = target_count  # Total images we want

    def random_rotate(self, img):
        """
        Rotate image by a random small angle.
        This makes image look slightly different.
        """
        angle = random.randint(-25, 25)
        h, w = img.shape[:2]
        rot_mat = cv2.getRotationMatrix2D((w//2, h//2), angle, 1.0)
        return cv2.warpAffine(img, rot_mat, (w, h), borderValue=(255, 255, 255))

    def augment(self, folder):
        """
        Create extra images in the folder
        until we reach the target number.
        """
        files = os.listdir(folder)  # All images in folder
        count = len(files)          # How many images already there
        idx = 0                     # Pick images one by one

        # Keep making images until count reaches target
        while count < self.target:

            img_name = files[idx % len(files)]  # Pick file in circular order
            img_path = os.path.join(folder, img_name)
            img = cv2.imread(img_path)

            augmentations = []  # List to store new edited images

            # Apply changes with 50% chance each
            if random.random() < 0.5:
                augmentations.append(("flip_h", cv2.flip(img, 1)))  # Flip left-right

            if random.random() < 0.5:
                augmentations.append(("flip_v", cv2.flip(img, 0)))  # Flip up-down

            if random.random() < 0.5:
                augmentations.append(("rot90", cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)))

            if random.random() < 0.5:
                augmentations.append(("rot180", cv2.rotate(img, cv2.ROTATE_180)))

            if random.random() < 0.5:
                augmentations.append(("rot270", cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)))

            if random.random() < 0.5:
                augmentations.append(("randrot", self.random_rotate(img)))  # Small random rotate

            # Save every new augmented image
            for name, aug_img in augmentations:
                save_path = os.path.join(folder, f"aug_{count}_{name}.jpg")
                cv2.imwrite(save_path, aug_img)
                count += 1  # Increase count after saving

                # Stop if we reached needed number
                if count >= self.target:
                    break

            idx += 1  # Go to next image number

        print(f"{folder}: {count} images now available.")
