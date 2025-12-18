import base64
import uuid
import imghdr
from django.core.files.base import ContentFile

def base64_to_image(data):
    """
    Convert Base64 string to Django ContentFile
    """
    if data is None:
        return None

    # If data is already a file instance (editing without changing image)
    if hasattr(data, "name"):
        return data

    # Strip header: data:image/png;base64,xxxx
    if "base64," in data:
        data = data.split("base64,")[1]

    try:
        decoded = base64.b64decode(data)
    except:
        raise ValueError("Invalid base64 image")

    file_name = f"{uuid.uuid4().hex}"
    file_ext = imghdr.what(None, decoded)

    return ContentFile(decoded, name=f"{file_name}.{file_ext or 'jpg'}")
