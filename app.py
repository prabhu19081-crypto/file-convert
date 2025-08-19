from flask import Flask, request, render_template, send_file
import pdfplumber
import docx
import os
import pandas as pd

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def extract_text_from_pdf(pdf_path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    return text

def extract_text_from_docx(docx_path):
    doc = docx.Document(docx_path)
    return "\n".join([para.text for para in doc.paragraphs])

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["file"]
        if file:
            file_path = os.path.join(UPLOAD_FOLDER, file.filename)
            file.save(file_path)
            if file.filename.endswith(".pdf"):
                content = extract_text_from_pdf(file_path)
            elif file.filename.endswith(".docx"):
                content = extract_text_from_docx(file_path)
            else:
                return "Unsupported file format"

            # Save to output.txt
            output_path = os.path.join(UPLOAD_FOLDER, "output.txt")
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(content)

            return send_file(output_path, as_attachment=True)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
