from docx import Document

def create_resume(data):
    doc = Document()

    doc.add_heading("Aceis Resume Format", 0)

    doc.add_paragraph(f"Name: {data.get('Name','')}")
    doc.add_paragraph(f"Email: {data.get('Email','')}")
    doc.add_paragraph(f"Phone: {data.get('Phone','')}")

    doc.add_heading("Skills", level=1)
    for skill in data.get("Skills", []):
        doc.add_paragraph(skill)

    doc.add_heading("Education", level=1)
    for edu in data.get("Education", []):
        doc.add_paragraph(str(edu))

    doc.add_heading("Experience", level=1)
    for exp in data.get("Experience", []):
        doc.add_paragraph(str(exp))

    output_path = "formatted_resume.docx"
    doc.save(output_path)

    return output_path

