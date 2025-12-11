import cv2
import numpy as np
from typing import List
from loader import MouseEvent


class Mapper:
    """This class changes mouse events into a picture."""

    def __init__(self, size: int = 550):
        self.size = size  # Final image size (width and height)

    def normalize(self, x: int, y: int, x_max: int, y_max: int) -> tuple[int, int]:
        """
        Change mouse screen position to fit inside a small image.
        Example: Larger screen → small 384x384 image
        """
        nx = int((x / x_max) * (self.size - 1))
        ny = int((y / y_max) * (self.size - 1))
        return nx, ny

    def draw(self, events: List[MouseEvent]) -> np.ndarray:
        """
        Draw mouse actions as colors and shapes:
        - Red line     = mouse moving
        - Blue dot     = left button press
        - Green X      = left button release
        - Black dot    = right button press
        - Black X      = right button release
        - Yellow line  = drag while holding left button
        - Cyan UP/Down = scroll wheel
        - Small square = mouse did not move (stay)
        """
        # Take all X and Y values from events
        xs = [e.x for e in events]
        ys = [e.y for e in events]

        # Max screen size to scale correctly
        x_max, y_max = max(xs) + 1, max(ys) + 1

        # Create white blank image
        img = np.ones((self.size, self.size, 3), np.uint8) * 255

        # Go through each event one by one
        for i in range(len(events) - 1):
            e1, e2 = events[i], events[i + 1]

            # Convert screen positions into image positions
            x1, y1 = self.normalize(e1.x, e1.y, x_max, y_max)
            x2, y2 = self.normalize(e2.x, e2.y, x_max, y_max)

            # Draw red line for normal movement
            if e1.state == 0:
                cv2.line(img, (x1, y1), (x2, y2), (0, 0, 255), 2)

            # Draw blue circle for left button press
            if e1.state == 1 and e1.button == 1:
                cv2.circle(img, (x1, y1), 4, (255, 0, 0), -1)

            # Draw green X for left button release
            if e1.state == 2 and e1.button == 1:
                cv2.drawMarker(img, (x1, y1), (0, 255, 0),
                               markerType=cv2.MARKER_TILTED_CROSS, thickness=2)

            # Draw black circle for right button press
            if e1.state == 1 and e1.button == 2:
                cv2.circle(img, (x1, y1), 3, (0, 0, 0), -1)

            # Draw black X for right button release
            if e1.state == 2 and e1.button == 2:
                cv2.drawMarker(img, (x1, y1), (0, 0, 0),
                               markerType=cv2.MARKER_TILTED_CROSS, thickness=2)

            # Draw yellow line if dragging is happening
            if e1.button == 1 and e1.state == 1 and e2.state == 0:
                cv2.line(img, (x1, y1), (x2, y2), (0, 255, 255), 3)

            # Draw cyan UP triangle for scroll up
            if e1.state == 6:
                cv2.drawMarker(img, (x1, y1), (255, 255, 0),
                               markerType=cv2.MARKER_TRIANGLE_UP, thickness=3)

            # Draw cyan DOWN triangle for scroll down
            if e1.state == 7:
                cv2.drawMarker(img, (x1, y1), (255, 255, 0),
                               markerType=cv2.MARKER_TRIANGLE_DOWN, thickness=3)

            # Draw square if mouse stays still (no movement)
            if e1.x == e2.x and e1.y == e2.y:
                cv2.rectangle(img, (x1-3, y1-3), (x1+3, y1+3), (50, 200, 200), 1)

        return img  # Return the final drawing
