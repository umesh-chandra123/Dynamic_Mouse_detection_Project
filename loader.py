import os
import pandas as pd
from typing import List


class MouseEvent:
    """Stores one mouse event (one cursor action: move/click/drag/scroll)."""

    def __init__(self, x: int, y: int, button: int, state: int):
        self.x = x
        self.y = y
        self.button = button
        self.state = state


class SessionLoader:
    """Loads mouse behavior sessions from CSV files and converts to event objects."""

    def __init__(self, root_folder: str):
        self.root_folder = root_folder

    def load_session(self, filepath: str) -> List[MouseEvent]:
        """Reads one CSV session → returns list of MouseEvent objects."""
        
        df = pd.read_csv(filepath, skiprows=1, header=None)
        events: List[MouseEvent] = []

        for row in df.itertuples(index=False):
            try:
                # Read X/Y coordinates
                x = int(float(row[4]))
                y = int(float(row[5]))

                # Convert button text → numeric
                btn_str = str(row[2]).lower()
                if "left" in btn_str:
                    button = 1
                elif "right" in btn_str:
                    button = 2
                else:
                    button = 0  # NoButton or unknown

                # Convert state text → numeric
                state_str = str(row[3]).lower()
                if "move" in state_str:
                    state = 0
                elif "press" in state_str:
                    state = 1
                elif "release" in state_str:
                    state = 2
                elif "drag" in state_str:
                    state = 5
                elif "scrollup" in state_str:
                    state = 6
                elif "scrolldown" in state_str:
                    state = 7
                else:
                    state = 0  # default fallback

                events.append(MouseEvent(x, y, button, state))

            except:
                continue  # Ignore bad rows

        return events

    def load_user_sessions(self, user_folder: str) -> List[List[MouseEvent]]:
        """Loads all sessions for a user into memory."""
        
        sessions = []
        for file in sorted(os.listdir(user_folder)):
            full_path = os.path.join(user_folder, file)

            if file.lower().endswith(".csv"):
                sessions.append(self.load_session(full_path))

        return sessions
