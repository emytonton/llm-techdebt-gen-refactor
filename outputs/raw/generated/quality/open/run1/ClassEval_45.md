<thought>*   Class: `ImageProcessor`
    *   Purpose: Load, save, resize, rotate, and adjust brightness of images using PIL.
    *   Methods to implement:
        *   `__init__`: Initialize `self.image` to `None`.
        *   `load_image(image_path)`: Open image using `Image.open()`.
        *   `save_image(save_path)`: Save image using `self.image.save()`.
        *   `resize_image(width, height)`: Resize image using `self.image.resize()`.
        *   `rotate_image(degrees)`: Rotate image using `self.image.rotate()`.
        *   `adjust_brightness(factor)`: Adjust brightness using `ImageEnhance.Brightness`.

    *   `load_image`: Simple `Image.open(image_path)`.
    *   `save_image`: Check if `self.image` is not None, then `self.image.save(save_path)`.
    *   `resize_image`: Check if `self.image` is not None, then `self.image = self.image.resize((width, height))`.
    *   `rotate_image`: Check if `self.image` is not None, then `self.image = self.image.rotate(degrees)`.
    *   `adjust_brightness`: Check if `self.image` is not None, then use `ImageEnhance.Brightness(self.image).enhance(factor)`.

    *   PEP 8 compliance.
    *   Short and simple methods.
    *   No duplicated code.
    *   Clear names.
    *   Handle the "if image has opened" condition mentioned in docstrings.

    *   `rotate_image` docstring example says `processor.resize_image(90)`, but the method is `rotate_image`. I should follow the method signature and logic, not the typo in the docstring example.
    *   `resize_image` takes `width` and `height`.
    *   `rotate_image` takes `degrees`.
    *   `adjust_brightness` takes `factor`.

    *   `load_image`: `self.image = Image.open(image_path)`
    *   `save_image`: `if self.image: self.image.save(save_path)`
    *   `resize_image`: `if self.image: self.image = self.image.resize((width, height))`
    *   `rotate_image`: `if self.image: self.image = self.image.rotate(degrees)`
    *   `adjust_brightness`: `if self.image: enhancer = ImageEnhance.Brightness(self.image); self.image = enhancer.enhance(factor)`</thought>```python
from PIL import Image, ImageEnhance

class ImageProcessor:
    """
    This is a class to process image, including loading, saving, resizing, rotating, and adjusting the brightness of images.
    """

    def __init__(self):
        """
        Initialize self.image
        """
        self.image = None

    def load_image(self, image_path):
        """
        Use Image util in PIL to open a image
        :param image_path: str, path of image that is to be
        >>> processor.load_image('test.jpg')
        >>> processor.image
        <PIL.JpegImagePlugin.JpegImageFile image mode=RGB size=3072x4096 at 0x194F2412A48>
        """
        self.image = Image.open(image_path)

    def save_image(self, save_path):
        """
        Save image to a path if image has opened
        :param save_path: str, the path that the image will be saved
        >>> processor.load_image('test.jpg')
        >>> processor.save_image('test2.jpg')
        """
        if self.image:
            self.image.save(save_path)

    def resize_image(self, width, height):
        """
        Risize the image if image has opened.
        :param width: int, the target width of image
        :param height: int, the target height of image
        >>> processor.load_image('test.jpg')
        >>> processor.resize_image(300, 300)
        >>> processor.image.width
        300
        >>> processor.image.height
        300
        """
        if self.image:
            self.image = self.image.resize((width, height))

    def rotate_image(self, degrees):
        """
        rotate image if image has opened
        :param degrees: float, the degrees that the image will be rotated
        >>> processor.load_image('test.jpg')
        >>> processor.resize_image(90)
        """
        if self.image:
            self.image = self.image.rotate(degrees)

    def adjust_brightness(self, factor):
        """
        Adjust the brightness of image if image has opened.
        :param factor: float, brightness of an image. A factor of 0.0 gives a black image. A factor of 1.0 gives the original image.
        >>> processor.load_image('test.jpg')
        >>> processor.adjust_brightness(0.5)
        """
        if self.image:
            enhancer = ImageEnhance.Brightness(self.image)
            self.image = enhancer.enhance(factor)
```