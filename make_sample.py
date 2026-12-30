"""Create sample.docx and sample.pptx with a fictional secret cropped out."""
from io import BytesIO
from docx import Document
from docx.oxml.ns import qn
from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation

image = Image.new("RGB", (600, 300), "#dbe7e2")
draw = ImageDraw.Draw(image)
font = ImageFont.load_default(28)
draw.text((30, 100), "Team lunch is on Friday!", fill="black", font=font)
draw.rectangle((380, 40, 580, 260), fill="#ffe27a")
draw.text((395, 90), "FAKE PIN\n\n4821", fill="black", font=font)
data = BytesIO()
image.save(data, "PNG")

doc = Document()
doc.add_paragraph("Fictional example. The picture below has been cropped.")
picture = doc.add_picture(data)
fill = picture._inline.graphic.graphicData.pic.blipFill
rect = fill.makeelement(qn("a:srcRect"), {"r": "40000"})
fill.insert(1, rect)
picture.width = int(picture.width * 0.6)
doc.save("sample.docx")

deck = Presentation()
data.seek(0)
shape = deck.slides.add_slide(deck.slide_layouts[6]).shapes.add_picture(data, 0, 0)
shape.crop_right = 0.4
deck.save("sample.pptx")
