from fastapi import FastAPI, UploadFile, File
from PIL import Image
import pytesseract
import io
import pillow_heif
import asyncio

pillow_heif.register_heif_opener()

app = FastAPI()

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

@app.post("/ocr")
async def ocr(
    file: UploadFile = File(...),
    lang: str = "eng+hin"
):
    contents = await file.read()

    image = Image.open(io.BytesIO(contents))
    image = image.convert("RGB")  # IMPORTANT for HEIC

    # Run OCR in a worker thread (non-blocking)
    text = await asyncio.to_thread(
        pytesseract.image_to_string,
        image,
        lang=lang
    )

    return {
        "success": True,
        "lang": lang,
        "text": text
    }