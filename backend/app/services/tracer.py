import cv2
import numpy as np


UPSCALE_FACTOR = 2.0


def rgb_to_hex(rgb):
    return "#{:02x}{:02x}{:02x}".format(rgb[0], rgb[1], rgb[2])


def contour_to_path(contour):
    pts = contour.reshape(-1, 2)

    if len(pts) < 2:
        return ""

    d = f"M {round(float(pts[0][0]), 2)} {round(float(pts[0][1]), 2)} "
    for p in pts[1:]:
        d += f"L {round(float(p[0]), 2)} {round(float(p[1]), 2)} "
    d += "Z"
    return d


def build_svg(traced_layers, width, height):
    elements = []

    for layer in traced_layers:
        fill = layer["hex"]
        fill_rule = layer.get("fill_rule", "nonzero")

        for path_d in layer["paths"]:
            elements.append(
                f'<path fill="{fill}" fill-rule="{fill_rule}" d="{path_d}"/>'
            )

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}">'
        + "".join(elements)
        + "</svg>"
    )


def is_circle(contour):
    area = cv2.contourArea(contour)
    perimeter = cv2.arcLength(contour, True)

    if perimeter == 0 or area <= 0:
        return False

    circularity = 4 * np.pi * (area / (perimeter * perimeter))
    return 0.82 < circularity < 1.18


def classify_contour(contour):
    area = cv2.contourArea(contour)
    x, y, w, h = cv2.boundingRect(contour)

    if area < 10:
        return "noise"

    aspect_ratio = w / (h + 1e-6)

    if area < 250 or w < 8 or h < 8 or aspect_ratio > 5 or aspect_ratio < 0.2:
        return "detail"

    if area < 1200:
        return "text"

    if is_circle(contour) and area > 2500:
        return "round_shape"

    return "shape"


def preprocess_mask(mask):
    kernel = np.ones((2, 2), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
    return mask


def upscale_mask(mask, scale=UPSCALE_FACTOR):
    return cv2.resize(
        mask,
        None,
        fx=scale,
        fy=scale,
        interpolation=cv2.INTER_CUBIC,
    )


def refine_upscaled_mask(mask):
    kernel_close = np.ones((3, 3), np.uint8)
    kernel_open = np.ones((2, 2), np.uint8)

    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel_close)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel_open)
    mask = cv2.GaussianBlur(mask, (3, 3), 0)
    _, mask = cv2.threshold(mask, 127, 255, cv2.THRESH_BINARY)
    return mask


def contour_perimeter_points(points):
    points = np.asarray(points, dtype=np.float32)
    if len(points) < 2:
        return points, np.array([0.0], dtype=np.float32)

    closed = np.vstack([points, points[0]])
    diffs = np.diff(closed, axis=0)
    seg_lengths = np.sqrt((diffs ** 2).sum(axis=1))
    cumulative = np.concatenate([[0.0], np.cumsum(seg_lengths)])
    return closed, cumulative


def resample_contour(contour, spacing=2.0):
    pts = contour.reshape(-1, 2).astype(np.float32)

    if len(pts) < 8:
        return contour

    closed, cumulative = contour_perimeter_points(pts)
    total_len = cumulative[-1]

    if total_len <= spacing:
        return contour

    sample_count = max(int(total_len / spacing), len(pts))
    distances = np.linspace(0, total_len, sample_count, endpoint=False)

    resampled = []
    j = 0

    for d in distances:
        while j < len(cumulative) - 2 and cumulative[j + 1] < d:
            j += 1

        d0 = cumulative[j]
        d1 = cumulative[j + 1]

        p0 = closed[j]
        p1 = closed[j + 1]

        if d1 - d0 == 0:
            p = p0
        else:
            t = (d - d0) / (d1 - d0)
            p = p0 + t * (p1 - p0)

        resampled.append(p)

    resampled = np.array(resampled, dtype=np.float32)
    return resampled.reshape(-1, 1, 2).astype(np.int32)


def smooth_contour(contour, window_size=5):
    pts = contour.reshape(-1, 2).astype(np.float32)

    if len(pts) < window_size + 2:
        return contour

    if window_size % 2 == 0:
        window_size += 1

    pad = window_size // 2
    extended = np.vstack([pts[-pad:], pts, pts[:pad]])

    kernel = np.ones(window_size, dtype=np.float32) / window_size
    smoothed_x = np.convolve(extended[:, 0], kernel, mode="valid")
    smoothed_y = np.convolve(extended[:, 1], kernel, mode="valid")

    smoothed = np.stack([smoothed_x, smoothed_y], axis=1)
    return smoothed.reshape(-1, 1, 2).astype(np.int32)


def snap_straight_segments(contour, angle_threshold_deg=8, min_run=5):
    pts = contour.reshape(-1, 2).astype(np.float32)
    n = len(pts)

    if n < min_run + 2:
        return contour

    snapped = pts.copy()

    def segment_angle(p1, p2):
        dx = p2[0] - p1[0]
        dy = p2[1] - p1[1]
        return np.degrees(np.arctan2(dy, dx))

    i = 0
    while i < n:
        run_start = i
        run_end = i + 1

        base_angle = segment_angle(pts[i], pts[(i + 1) % n])

        while run_end < n - 1:
            ang = segment_angle(pts[run_end], pts[(run_end + 1) % n])
            diff = (ang - base_angle + 180) % 360 - 180

            if abs(diff) <= angle_threshold_deg:
                run_end += 1
            else:
                break

        run_length = run_end - run_start + 1

        if run_length >= min_run:
            segment = pts[run_start:run_end + 1]

            dx = segment[-1, 0] - segment[0, 0]
            dy = segment[-1, 1] - segment[0, 1]

            if abs(dx) < abs(dy) * 0.25:
                x_mean = np.mean(segment[:, 0])
                snapped[run_start:run_end + 1, 0] = x_mean

            elif abs(dy) < abs(dx) * 0.25:
                y_mean = np.mean(segment[:, 1])
                snapped[run_start:run_end + 1, 1] = y_mean

        i = max(run_end, i + 1)

    return snapped.reshape(-1, 1, 2).astype(np.int32)


def simplify_contour(contour, smoothness):
    contour_type = classify_contour(contour)
    perimeter = cv2.arcLength(contour, True)

    if perimeter == 0:
        return contour

    if contour_type == "detail":
        epsilon = 0.0002 * perimeter
    elif contour_type == "text":
        epsilon = 0.00035 * perimeter
    elif contour_type == "round_shape":
        epsilon = 0.0005 * perimeter
    elif contour_type == "shape":
        epsilon = (0.0007 + smoothness * 0.00014) * perimeter
    else:
        return None

    simplified = cv2.approxPolyDP(contour, epsilon, True)
    return simplified if len(simplified) >= 3 else contour


def scale_contour_down(contour, scale=UPSCALE_FACTOR):
    pts = contour.reshape(-1, 2).astype(np.float32)
    pts /= scale
    return pts.reshape(-1, 1, 2)


def refine_contour(contour, smoothness):
    contour_type = classify_contour(contour)

    if contour_type == "detail":
        spacing = 1.5
        window = 3
        snap_lines = False
    elif contour_type == "text":
        spacing = 1.8
        window = 3
        snap_lines = True
    elif contour_type == "round_shape":
        spacing = 2.0
        window = 7
        snap_lines = False
    else:
        spacing = 2.0
        window = 5 + min(max(smoothness, 1), 4)
        snap_lines = True

    contour = resample_contour(contour, spacing=spacing)
    contour = smooth_contour(contour, window_size=window)

    if snap_lines:
        contour = snap_straight_segments(contour)

    contour = simplify_contour(contour, smoothness)
    return contour


def build_compound_paths(contours, hierarchy, smoothness, min_area):
    layer_paths = []
    total_area = 0

    if hierarchy is None or len(contours) == 0:
        return layer_paths, total_area

    hierarchy = hierarchy[0]

    for i, contour in enumerate(contours):
        if hierarchy[i][3] != -1:
            continue

        area = cv2.contourArea(contour)
        if area < min_area:
            continue

        x, y, w, h = cv2.boundingRect(contour)
        if w < 2 or h < 2:
            continue

        contour_type = classify_contour(contour)
        if contour_type == "noise":
            continue

        refined_parent = refine_contour(contour, smoothness)
        if refined_parent is None:
            continue

        refined_parent = scale_contour_down(refined_parent)
        compound_path = contour_to_path(refined_parent)
        if not compound_path:
            continue

        total_area += area

        child_idx = hierarchy[i][2]
        while child_idx != -1:
            child_contour = contours[child_idx]
            child_area = cv2.contourArea(child_contour)

            if child_area >= max(3, min_area * 0.12):
                refined_child = refine_contour(child_contour, smoothness)
                if refined_child is not None:
                    refined_child = scale_contour_down(refined_child)
                    child_path = contour_to_path(refined_child)
                    if child_path:
                        compound_path += " " + child_path

            child_idx = hierarchy[child_idx][0]

        layer_paths.append(compound_path)

    return layer_paths, total_area


def trace_segmented_image_to_svg(
    segmented_rgb,
    width,
    height,
    smoothness=2,
):
    unique_colors = np.unique(segmented_rgb.reshape(-1, 3), axis=0)

    traced_layers = []
    total_pixels = width * height
    min_area = max(8, total_pixels * 0.000003) * (UPSCALE_FACTOR ** 2)

    for color in unique_colors:
        color = tuple(int(c) for c in color.tolist())

        mask = cv2.inRange(
            segmented_rgb,
            np.array(color, dtype=np.uint8),
            np.array(color, dtype=np.uint8),
        )

        mask = preprocess_mask(mask)
        mask = upscale_mask(mask, UPSCALE_FACTOR)
        mask = refine_upscaled_mask(mask)

        contours, hierarchy = cv2.findContours(
            mask,
            cv2.RETR_CCOMP,
            cv2.CHAIN_APPROX_NONE,
        )

        layer_paths, total_area = build_compound_paths(
            contours, hierarchy, smoothness, min_area
        )

        if layer_paths:
            traced_layers.append(
                {
                    "hex": rgb_to_hex(color),
                    "paths": layer_paths,
                    "area": total_area,
                    "fill_rule": "evenodd",
                }
            )

    traced_layers.sort(key=lambda x: x["area"], reverse=True)

    svg = build_svg(traced_layers, width, height)

    return {
        "svg": svg,
        "colors": [
            {
                "hex": layer["hex"],
                "path_count": len(layer["paths"]),
                "area": layer["area"],
            }
            for layer in traced_layers
        ],
    }