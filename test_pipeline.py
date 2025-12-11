import os
from loader import SessionLoader
from mapper import Mapper
from preprocess import Preprocessor
from utils import make_folder

DATA = "training_files/"     # Folder with original CSV data
TEST_OUTPUT = "test_output/" # Folder to save test output images


def test_basic_flow():
    """
    Quick check:
    - Load one session
    - Take 50 mouse events
    - Make an image from them
    - Check everything works
    """

    # Make folder for test output
    make_folder(TEST_OUTPUT)

    # Load sessions
    loader = SessionLoader(DATA)
    users = sorted(os.listdir(DATA))

    # Check if users exist
    assert users, "No users found in training_files!"

    # Take first user
    first_user = users[0]
    sessions = loader.load_user_sessions(os.path.join(DATA, first_user))

    # Check if sessions exist
    assert len(sessions) > 0, "No sessions loaded!"
    assert len(sessions[0]) > 50, "Not enough events for mapping!"

    # Make mapper
    mapper = Mapper()

    # Take first 50 events from first session
    segment = sessions[0][:50]

    # Try drawing
    img = mapper.draw(segment)

    # Check if image is created
    assert img is not None and img.shape[0] > 0, "Image generation failed!"

    print("Mapping test passed!")  # Message if everything is good


if __name__ == "__main__":
    test_basic_flow()
