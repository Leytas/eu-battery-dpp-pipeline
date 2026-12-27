from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def create_pdf(path: str, lines: list[str]):
    c = canvas.Canvas(path, pagesize=A4)
    y = 800
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, "Supplier Battery Technical Datasheet")
    y -= 35
    c.setFont("Helvetica", 11)
    for line in lines:
        c.drawString(50, y, line)
        y -= 20
    c.save()

if __name__ == "__main__":
    valid_lines = [
        "Serial / ID: EU-BAT-2027-000142",
        "Manufacturer: Helios Energy Systems GmbH",
        "Model: HES-IND-100",
        "Category: Industrial >2kWh",
        "Plant: Munich, Germany",
        "Date: 2026-11-15",
        "Weight: 42.5 kg",
        "Chemistry: LFP",
        "Capacity: 200 Ah",
        "Voltage: 51.2 V",
        "Energy: 10.24 kWh",
    ]
    broken_lines = [
        "Serial / ID: EU-BAT-2027-BAD01",
        "Manufacturer: Helios Energy Systems GmbH",
        "Model: HES-IND-100",
        "Category: Industrial >2kWh",
        "Weight: -5.0 kg",
        "Capacity: 200 Ah",
    ]
    create_pdf("data/supplier_valid.pdf", valid_lines)
    create_pdf("data/supplier_broken.pdf", broken_lines)
    print("Sample PDFs created in data/")
