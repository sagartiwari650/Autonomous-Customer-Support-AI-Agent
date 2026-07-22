import os
import uuid
import shutil

UPLOAD_DIR = "app/uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)


def save_image(upload_file):
    """
    Save uploaded image and return its path.
    """

    extension = os.path.splitext(upload_file.filename)[1]

    filename = f"{uuid.uuid4()}{extension}"

    filepath = os.path.join(UPLOAD_DIR, filename)

    with open(filepath, "wb") as buffer:
        shutil.copyfileobj(upload_file.file, buffer)

    return filepath