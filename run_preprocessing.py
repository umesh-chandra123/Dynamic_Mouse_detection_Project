import os
from loader import SessionLoader
from mapper import Mapper
from preprocess import Preprocessor
from augmentation import Augmenter
from utils import make_folder

DATA = "training_files/"   # Folder that has original CSV files
OUTPUT = "simple_output/"  # Folder where images will be saved


def main():
    print("\nStarting preprocessing...\n")

    # Create output folder if it does not exist
    make_folder(OUTPUT)

    # Create objects to use in the pipeline
    loader = SessionLoader(DATA)        # Load mouse events
    mapper = Mapper()                   # Convert events to image
    pre = Preprocessor(mapper, segment_size=50)  # Cut into parts and save
    aug = Augmenter(target_count=2000)  # Make more images

    # Get all users inside training folder
    users = sorted(os.listdir(DATA))

    # Do the same steps for every user
    for user in users:
        print(f"Processing {user}...")

        user_path = os.path.join(DATA, user)
        sessions = loader.load_user_sessions(user_path)

        # Folder for this user's images
        out_folder = os.path.join(OUTPUT, user)
        make_folder(out_folder)

        # Convert sessions into images
        pre.process_user(user, sessions, out_folder)

        # Make more images to balance data
        aug.augment(out_folder)

    # Save metadata with image path and user name
    meta_file = os.path.join(OUTPUT, "metadata.csv")
    pre.save_metadata(meta_file)

    print("\nMetadata saved at:", meta_file)
    print("\nCompleted Successfully!\n")


if __name__ == "__main__":
    main()
