from PIL import Image, ImageEnhance
from typing import Optional

class ImageProcessor:
    """
    A class to process images, including loading, saving, resizing, rotating, 
    and adjusting the brightness of images.
    """

    def __init__(self) -> None:
        """
        Initialize the ImageProcessor with no image loaded.
        """
        self.image: Optional[Image.Image] = None

    def load_image(self, image_path: str) -> None:
        """
        Open an image using PIL.
        :param image_path: str, path of the image to be opened.
        >>> processor.load_image('test.jpg')
        >>> processor.image
        <PIL.JpegImagePlugin.JpegImageFile image mode=RGB size=3072x4096 at 0x194F2412A48>
        """
        self.image = Image.open(image_path)

    def save_image(self, save_path: str) -> None:
        """
        Save the image to a path if an image is loaded.
        :param save_path: str, the path where the image will be saved.
        >>> processor.load_image('test.jpg')
        >>> processor.save_image('test2.jpg')
        """
        if self.image is None:
            return
        self.image.save(save_path)

    def resize_image(self, width: int, height: int) -> None:
        """
        Resize the image if an image is loaded.
        :param width: int, the target width of the image.
        :param height: int, the target height of the image.
        >>> processor.load_image('test.jpg')
        >>> processor.resize_image(300, 300)
        >>> processor.image.width
        300
        >>> processor.image.height
        300
        """
        if self.image is None:
            return
        self.image = self.image.resize((width, height))

    def rotate_image(self, degrees: float) -> None:
        """
        Rotate the image if an image is loaded.
        :param degrees: float, the degrees that the image will be rotated.
        >>> processor.load_image('test.jpg')
        >>> processor.rotate_image(90)
        """
        if self.image is None:
            return
        self.image = self.image.rotate(degrees)

    def adjust_brightness(self, factor: float) -> None:
        """
        Adjust the brightness of the image if an image is loaded.
        :param factor: float, brightness factor. 0.0 gives a black image, 1.0 gives the original image.
        >>> processor.load_image('test.jpg')
        >>> processor.adjust_brightness(0.5)
        """
        if self.image is None:
            return
        enhancer = ImageEnhance.Brightness(self.image)
        self.image = enhancer.enhance(factor)
