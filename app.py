from flask import Flask, render_template, request, send_file, redirect, url_for
import io
import re
from PIL import Image
import pillow_heif
import img2pdf

app = Flask(__name__)

# Limit uploads to ~50MB total
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "heic", "heif"}


def allowed_file(filename: str) -> bool:
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


def heic_to_pillow_image(file_storage) -> Image.Image:
    """Convert an uploaded HEIC/HEIF file to a Pillow Image."""
    heif_data = pillow_heif.read_heif(file_storage.read())
    img = Image.frombytes(
        heif_data.mode,
        heif_data.size,
        heif_data.data,
        "raw"
    )
    return img


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        raw_name = (request.form.get("pdf_name") or "").strip()
        if not raw_name:
            raw_name = "PDF_Maker_Output"
        if raw_name.lower().endswith(".pdf"):
            raw_name = raw_name[:-4]
        safe_name = re.sub(r"[^A-Za-z0-9_\-]+", "_", raw_name)
        if not safe_name:
            safe_name = "PDF_Maker_Output"
        download_filename = f"{safe_name}.pdf"

        files = request.files.getlist("files")
        image_bytes_list = []

        for f in files:
            if not f or f.filename == "":
                continue
            if not allowed_file(f.filename):
                continue

            ext = f.filename.rsplit(".", 1)[1].lower()
            if ext in ("heic", "heif"):
                img = heic_to_pillow_image(f)   # if using pillow-heif
            else:
                img = Image.open(f.stream)

            if img.mode in ("RGBA", "LA"):
                bg = Image.new("RGB", img.size, (255, 255, 255))
                bg.paste(img, mask=img.split()[-1])
                img = bg
            else:
                img = img.convert("RGB")

            buf = io.BytesIO()
            img.save(buf, format="JPEG", quality=95)
            buf.seek(0)
            image_bytes_list.append(buf.read())

        if not image_bytes_list:
            # With the new frontend, this should only happen if something is really wrong.
            return redirect(url_for("index"))

        pdf_bytes = img2pdf.convert(image_bytes_list)

        return send_file(
            io.BytesIO(pdf_bytes),
            mimetype="application/pdf",
            as_attachment=True,
            download_name=download_filename,
        )

    return render_template("index.html")



if __name__ == "__main__":
    app.run(debug=True)
