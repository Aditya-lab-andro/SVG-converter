import cv2
from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from fastapi.responses import JSONResponse

from app.services.preprocess import load_and_segment_image
from app.services.tracer import trace_segmented_image_to_svg

router = APIRouter()


@router.post("/trace")
async def trace_image(
    file: UploadFile = File(...),
    mode: str = Form("color"),
    threshold: int = Form(160),
    smoothness: int = Form(1),
    invert: bool = Form(False),
    color_count: int = Form(6),
):
    try:
        image_bytes = await file.read()

        if not image_bytes:
            raise HTTPException(status_code=400, detail="Empty file uploaded")

        segmented_rgb, width, height, palette_rgb = load_and_segment_image(
            image_bytes=image_bytes,
            color_count=color_count,
            max_size=1024,
        )

        cv2.imwrite("debug_segmented.png", cv2.cvtColor(segmented_rgb, cv2.COLOR_RGB2BGR))
        print("Palette:", palette_rgb)
        print("Segmented shape:", segmented_rgb.shape)

        traced = trace_segmented_image_to_svg(
            segmented_rgb=segmented_rgb,
            width=width,
            height=height,
            smoothness=smoothness,
        )

        return JSONResponse(
            {
                "success": True,
                "filename": file.filename,
                "mode": mode,
                "threshold": threshold,
                "smoothness": smoothness,
                "invert": invert,
                "color_count": color_count,
                "width": width,
                "height": height,
                "palette": palette_rgb,
                "detected_colors": traced["colors"],
                "svg": traced["svg"],
            }
        )

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))