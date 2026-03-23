def rgb_to_hex(rgb):
    """Convert (r, g, b) tuple to hex string."""
    return "#{:02x}{:02x}{:02x}".format(int(rgb[0]), int(rgb[1]), int(rgb[2]))


def contour_to_path(contour):
    """
    Convert OpenCV contour to a safe SVG path using line segments.
    This is more stable than aggressive curve smoothing.
    """
    if contour is None or len(contour) < 3:
        return ""

    points = contour.squeeze()

    if len(points.shape) != 2 or len(points) < 3:
        return ""

    d = f"M {points[0][0]} {points[0][1]}"
    for pt in points[1:]:
        d += f" L {pt[0]} {pt[1]}"
    d += " Z"

    return d


def build_svg(traced_layers, width, height):
    """Build SVG string from traced layers."""
    paths = []

    for layer in traced_layers:
        fill = layer["hex"]
        for path_d in layer["paths"]:
            paths.append(f'<path fill="{fill}" d="{path_d}"/>')

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}">'
        + "".join(paths)
        + "</svg>"
    )