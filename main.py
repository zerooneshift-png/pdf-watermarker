"""
PDF Watermarker - Add watermarks to PDF files.
"""
import sys
import PyPDF2
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
import io

class PDFWatermarker:
    def __init__(self, text: str = "CONFIDENTIAL"):
        self.text = text

    def create_watermark(self, pw: float = 612, ph: float = 792):
        packet = io.BytesIO()
        c = canvas.Canvas(packet, pagesize=(pw, ph))
        c.setFont("Helvetica", 60)
        c.setFillAlpha(0.15)
        c.saveState()
        c.translate(pw / 2, ph / 2)
        c.rotate(45)
        c.drawCentredString(0, 0, self.text)
        c.restoreState()
        c.save()
        packet.seek(0)
        return packet

    def apply(self, input_pdf: str, output_pdf: str = "watermarked.pdf"):
        reader = PyPDF2.PdfReader(input_pdf)
        page = reader.pages[0]
        wp = self.create_watermark(float(page.mediabox.width), float(page.mediabox.height))
        wm_reader = PyPDF2.PdfReader(wp)
        writer = PyPDF2.PdfWriter()
        for i in range(len(reader.pages)):
            pg = reader.pages[i]
            pg.merge_page(wm_reader.pages[0])
            writer.add_page(pg)
        with open(output_pdf, "wb") as f:
            writer.write(f)
        print(f"Watermarked PDF: {output_pdf}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py input.pdf")
        sys.exit(1)
    wm = PDFWatermarker("DRAFT" if len(sys.argv) < 3 else sys.argv[2])
    wm.apply(sys.argv[1])
