import cv2
import numpy as np


def load_and_segment_image(
    image_bytes: bytes,
    color_count: int = 4,
    max_size: int = 1024,
):
    """
    Load image, normalize size, and reduce it to a small color palette using k-means.
    Returns:
        segmented_rgb: RGB image after color quantization
        width: int
        height: int
        palette_rgb: list[list[int]]
    """
    np_arr = np.frombuffer(image_bytes, np.uint8)
    image = cv2.imdecode(np_arr, cv2.IMREAD_UNCHANGED)

    if image is None:
        raise ValueError("Invalid image file")

    # Handle transparent PNGs by compositing on white
    if len(image.shape) == 3 and image.shape[2] == 4:
        alpha = image[:, :, 3] / 255.0
        bgr = image[:, :, :3].astype(np.float32)
        white = np.ones_like(bgr, dtype=np.float32) * 255.0

        composed = bgr * alpha[:, :, None] + white * (1.0 - alpha[:, :, None])
        image = composed.astype(np.uint8)

    # Ensure BGR 3-channel
    if len(image.shape) == 2:
        image = cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)

    height, width = image.shape[:2]

    # Resize if too large, preserve aspect ratio
    largest_side = max(width, height)
    if largest_side > max_size:
        scale = max_size / largest_side
        new_width = max(1, int(width * scale))
        new_height = max(1, int(height * scale))
        image = cv2.resize(image, (new_width, new_height), interpolation=cv2.INTER_AREA)
        height, width = image.shape[:2]

    # Light bilateral filter preserves edges better than blur
    filtered = cv2.bilateralFilter(image, d=5, sigmaColor=30, sigmaSpace=30)

    # Convert to RGB for SVG color output
    rgb = cv2.cvtColor(filtered, cv2.COLOR_BGR2RGB)

    pixels = rgb.reshape((-1, 3)).astype(np.float32)

    color_count = max(2, min(int(color_count), 12))

    criteria = (
        cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER,
        30,
        0.5,
    )

    _compactness, labels, centers = cv2.kmeans(
        pixels,
        color_count,
        None,
        criteria,
        8,
        cv2.KMEANS_PP_CENTERS,
    )

    centers = np.uint8(centers)
    segmented = centers[labels.flatten()].reshape(rgb.shape)

    palette_rgb = centers.tolist()

    return segmented, width, height, palette_rgb