```python
from __future__ import annotations

from functools import wraps
from typing import Optional

from PIL import Image, ImageEnhance


def require_image(func):
    """
    Decorator to ensure an image is loaded before executing the wrapped method.
    If no image is loaded, the method returns None silently, preserving original behavior.
    """
    @wraps(func)
    def wrapper(self: "ImageProcessor", *args, **kwargs):
        if self.image is not None:
            return func(self, *args, **kwargs)
        return None
    return wrapper


class ImageProcessor:
    """
    A class to process images, including loading, saving, resizing, rotating,
    and adjusting brightness.
    """

    def __init__(self) -> None:
        """Initialize the processor with no loaded image."""
        self.image: Optional[Image.Image] = None

    def load_image(self, image_path: str) -> None:
        """
        Load an image from the specified file path.

        :param image_path: Path to the image file.
        """
        self.image = Image.open(image_path)

    @require_image
    def save_image(self, save_path: str) -> None:
        """
        Save the currently loaded image to the specified path.

        :param save_path: Path where the image will be saved.
        """
        self.image.save(save_path)

    @require_image
    def resize_image(self, width: int, height: int) -> None:
        """
        Resize the loaded image to the specified dimensions.

        :param width: Target width in pixels.
        :param height: Target height in pixels.
        """
        self.image = self.image.resize((width, height))

    @require_image
    def rotate_image(self, degrees: float) -> None:
        """
        Rotate the loaded image by the specified number of degrees.

        :param degrees: Degrees to rotate the image (counter-clockwise).
        """
        self.image = self.image.rotate(degrees)

    @require_image
    def adjust_brightness(self, factor: float) -> None:
        """
        Adjust the brightness of the loaded image.

        :param factor: Brightness factor. 0.0 is black, 1.0 is original.
        """
        enhancer = ImageEnhance.Brightness(self.image)
        self.image = enhancer.enhance(factor)
```