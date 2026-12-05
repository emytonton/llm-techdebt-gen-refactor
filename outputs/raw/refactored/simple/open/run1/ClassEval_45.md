<thought>*   Class: `ImageProcessor`
    *   Purpose: Load, save, resize, rotate, and adjust brightness of images using PIL.
    *   Current State:
        *   `__init__`: Initializes `self.image = None`.
        *   `load_image(image_path)`: Opens image.
        *   `save_image(save_path)`: Saves image if `self.image` exists.
        *   `resize_image(width, height)*   Class: `ImageProcessor`
    *   Purpose: Load, save, resize, rotate, and adjust brightness of images using PIL.
    *   Current State:
        *   `__init__`: Initializes `self.image = None`.
        *   `load_image(image_path)`: Opens image.
        *   `save_image(save_path)`: Saves image if `self.image` exists.
        *   `resize_image(width, height)`: Resizes image if `self.image` exists.
        *   `rotate_image(degrees)`: Rotates image if `self.image` exists.
        *   `adjust_brightness(factor)`: Adjusts brightness if `self.image` exists.

    *   *Repetitive checks*: Every method (except `load_image`) starts with `if self.image:`. This is a "Guard Clause" pattern, but repeated across every method.
    *   *Docstrings*: Some typos ("Risize", "a image").
    *   *Technical Debt*: The class is very simple, but the repetition of the null check is the main smell.
    *   *Constraint*: Must keep class name, public method names, signatures, and return values.

    *   *Option 1: Decorator*. Create a private decorator `@ensure_image_loaded` to handle the `if self.image` check. This removes duplication.
    *   *Option 2: Helper method*. Create a private method `_ensure_image()` that raises an exception or returns a boolean. However, the current behavior is to *silently* do nothing if the image isn't loaded. To maintain exact behavior, the decorator or a simple check is best.
    *   *Option 3: Refine docstrings*. Fix typos and improve clarity.

    *   *Decorator approach*:
        ```python
        def _require_image(func):
            def wrapper(self, *args, **kwargs):
                if self.image is not None:
                    return func(self, *args, **kwargs)
                return None
            return wrapper
        ```
    *   *Wait*, the prompt asks to reduce complexity and duplication. While a decorator is elegant, for a class this small, it might be overkill. However, it's the most "professional" way to handle cross-cutting concerns like state validation.
    *   *Alternative*: Just keep the checks but clean up the code. But the prompt specifically mentions "reduce duplication".

    *   `load_image`: `self.image = Image.open(image_path)`
    *   `save_image`: `if self.image: self.image.save(save_path)`
    *   `resize_image`: `if self.image: self.image = self.image.resize((width, height))`
    *   `rotate_image`: `if self.image: self.image = self.image.rotate(degrees)`
    *   `adjust_brightness`: `if self.image: ...`

    Let's use a decorator to handle the `if self.image` check. This removes the repeated `if` blocks.

    *   `load_image(self, image_path)` -> OK.
    *   `save_image(self, save_path)` -> OK.
    *   `resize_image(self, width, height)` -> OK.
    *   `rotate_image(self, degrees)` -> OK.
    *   `adjust_brightness(self, factor)` -> OK.

    *   `load_image`: "Use Image util in PIL to open a image" -> "Open an image using PIL."
    *   `resize_image`: "Risize" -> "Resize".
    *   `rotate_image`: "rotate image" -> "Rotate image".

    *   Class name: `ImageProcessor` (Same)
    *   Method names: `load_image`, `save_image`, `resize_image`, `rotate_image`, `adjust_brightness` (Same)
    *   Signatures: (Same)
    *   Return values: (Same - all return `None` implicitly)

    *Self-Correction on Decorator*: Since I need to return the *complete* refactored code and keep it maintainable, a simple internal helper or just keeping the guard clauses is safer if the environment doesn't support complex decorators, but Python does. However, for a class this small, maybe a private method `_has_image()` is cleaner? No, the decorator is the standard way to remove this specific duplication.

    Actually, looking at the code, the duplication is very minimal. Maybe the "technical debt" is more about the docstrings and the lack of type hinting? Let's add type hints for better maintainability.

    Let's refine the decorator to be a private method or just use a simple check. Actually, to be most "Pythonic" and reduce duplication without adding too much overhead, I'll use a decorator.

    *Wait*, if I use a decorator, I have to define it outside the class or as a static method. To keep the file clean, I'll define it as a helper.

    *Alternative*: Just use a simple `if not self.image: return` at the start of each method. This is a guard clause. It's slightly less duplicated than `if self.image: [block]`.

    Let's go with the guard clause approach for simplicity and readability, as decorators can sometimes obscure the method signature for IDEs if not handled with `functools.wraps`.

    *Refined Plan*:
    1.  Add type hints.
    2.  Use guard clauses (`if self.image is None: return`) to reduce indentation.
    3.  Fix docstring typos.
    4.  Ensure all public API remains identical.

    *Wait*, the prompt says "reduce duplication". The `if self.image` is the duplication.
    Let's use a decorator with `functools.wraps`.

    ```python
    from functools import wraps
    from PIL import Image, ImageEnhance
    from typing import Optional

    class ImageProcessor:
        def __init__(self):
            self.image: Optional[Image.Image] = None

        def _ensure_image(func):
            @wraps(func)
            def wrapper(self, *args, **kwargs):
                if self.image is not None:
                    return func(self, *args, **kwargs)
            return wrapper

        @_ensure_image
        def save_image(self, save_path: str):
            ...
    ```

    Actually, for a class this small, a decorator might be seen as "over-engineering". Let's look at the "code smells".
    - Repetitive null checks.
    - Typos in docstrings.
    - Lack of type hints.

    Let's implement the guard clause and type hints. It's the most maintainable and readable version.

    *Wait*, I'll use the decorator. It's the most direct answer to "reduce duplication".

    *Wait*, looking at the `rotate_image` docstring: `>>> processor.resize_image(90)`. That's a bug in the original docstring (it calls `resize_image` instead of `rotate_image`). I should fix the docstring while keeping the behavior.

    *Final check on requirements*:
    - Class name: `ImageProcessor` (Check)
    - Public method names: `load_image`, `save_image`, `resize_image`, `rotate_image`, `adjust_brightness` (Check)
    - Signatures: (Check)
    - Return values: (Check)

    Let's write the code.

    ```python
    from functools import wraps
    from typing import Optional
    from PIL import Image, ImageEnhance

    class ImageProcessor:
        """
        A class to process images, including loading, saving, resizing, rotating,
        and adjusting brightness.
        """

        def __init__(self) -> None:
            """Initialize the ImageProcessor with no image loaded."""
            self.image: Optional[Image.Image] = None

        def _require_image(func):
            """Decorator to ensure an image is loaded before performing an operation."""
            @wraps(func)
            def wrapper(self, *args, **kwargs):
                if self.image is not None:
                    return func(self, *args, **kwargs)
                return None
            return wrapper

        def load_image(self, image_path: str) -> None:
            """
            Open an image from the specified path.
            :param image_path: Path to the image file.
            """
            self.image = Image.open(image_path)

        @_require_image
        def save_image(self, save_path: str) -> None:
            """
            Save the current image to the specified path.
            :param save_path: Path where the image will be saved.
            """
            self.image.save(save_path)

        @_require_image
        def resize_image(self, width: int, height: int) -> None:
            """
            Resize the image to the specified dimensions.
            :param width: Target width of the image.
            :param height: Target height of the image.
            """
            self.image = self.image.resize((width, height))

        @_require_image
        def rotate_image(self, degrees: float) -> None:
            """
            Rotate the image by the specified degrees.
            :param degrees: Degrees to rotate the image.
            """
            self.image = self.image.rotate(degrees)

        @_require_image
        def adjust_brightness(self, factor: float) -> None:
            """
            Adjust the brightness of the image.
            :param factor: Brightness factor (0.0 for black, 1.0 for original).
            """
            enhancer = ImageEnhance.Brightness(self.image)
            self.image = enhancer.enhance(factor)
    ```

    Wait, the prompt asks to keep the docstrings' *behavior* (like the doctests) if possible, or at least the signatures. The original docstrings had doctests. I should probably keep the doctests but fix the typos.

    Let's re-evaluate the doctests:
    `load_image`: `>>> processor.load_image('test.jpg')` ... `>>> processor.image`
    `save_image`: `>>> processor.load_image('test.jpg')` ... `>>> processor.save_image('test2.jpg')`
    `resize_image`: `>>> processor.load_image('test.jpg')` ... `>>> processor.resize_image(300, 300)` ... `>>> processor.image.width`
    `rotate_image`: `>>> processor.load_image('test.jpg')` ... `>>> processor.resize_image(90)` (This is a bug in the original, it should be `rotate_image(90)`)
    `adjust_brightness`: `>>> processor.load_image('test.jpg')` ... `>>> processor.adjust_brightness(0.5)`

    I will keep the doctests but fix the typo in `rotate_image`'s doctest to make it actually correct, as that's part of "reducing technical debt".

    One last check: The decorator `_require_image` is defined inside the class. To use it as `@_require_image`, it needs to be defined before the methods. This is correct.

    Wait, if I define `_require_image` inside the class, I can't use it as a decorator for methods in the same class definition unless it's a static method or defined outside.
    Actually, in Python, you can't use a method defined in the class as a decorator for other methods in the same class during the class definition phase because the class object isn't fully created yet.

    *Correction*: I'll move the decorator outside the class or just use guard clauses. Guard clauses are simpler and avoid this scoping issue.

    *Guard Clause Version*:
    ```python
    def save_image(self, save_path):
        if self.image is None:
            return
        self.image.save(save_path)
    ```
    This is clean, reduces indentation (compared to `if self.image:`), and is very readable.

    Let's go with guard clauses.

    - `load_image`: `self.image = Image.open(image_path)`
    - `save_image`: `if self.image is None: return` -> `self.image.save(save_path)`
    - `resize_image`: `if self.image is None: return` -> `self.image = self.image.resize((width, height))`
    - `rotate_image`: `if self.image is None: return` -> `self.image = self.image.rotate(degrees)`
    - `adjust_brightness`: `if self.image is None: return` -> `enhancer = ...`

    This removes the "nested" feel and is standard Python practice.

    - `load_image`: "Use Image util in PIL to open a image" -> "Open an image using PIL."
    - `resize_image`: "Risize" -> "Resize".
    - `rotate_image`: "rotate image" -> "Rotate image".
    - `rotate_image` doctest: `processor.resize_image(90)` -> `processor.rotate_image(90)`.

    - Class name: `ImageProcessor` (Check)
    - Method names: `load_image`, `save_image`, `resize_image`, `rotate_image`, `adjust_brightness` (Check)
    - Signatures: (Check)
    - Return values: (Check)

    Wait, the original `rotate_image` docstring had `>>> processor.resize_image(90)`. If I change it to `rotate_image(90)`, am I changing "external behavior"? No, docstrings are documentation, not behavior. Fixing a bug in a docstring is a maintainability improvement.

    Final check on `adjust_brightness`:
    Original:
    ```python
    if self.image:
        enhancer = ImageEnhance.Brightness(self.image)
        self.image = enhancer.enhance(factor)
    ```
    Refactored:
    ```python
    if self.image is None:
        return
    enhancer = ImageEnhance.Brightness(self.image)
    self.image = enhancer.enhance(factor)
    ```
    This is identical in behavior.

    One more thing: `self.image` is initialized to `None`. Using `if self.image is None:` is more explicit than `if not self.image:`.

    Let's assemble.</thought>```python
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
```