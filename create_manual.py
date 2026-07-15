import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

def generate_factory_pdf():
    output_filename = "Boiler_and_Thermal_Systems_SOP.pdf"
    c = canvas.Canvas(output_filename, pagesize=letter)
    
    # Page 1: Thermal Systems
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, 750, "STANDARD OPERATING PROCEDURES: MAIN STATION BOILERS")
    
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, 710, "SYSTEM DIAGNOSTIC CODE: E-402 - CORE OVERHEATING DETECTED")
    
    c.setFont("Helvetica", 11)
    c.drawString(50, 680, "Protocol Action Step 1: If the internal core temperature reads above 180 degrees,")
    c.drawString(50, 665, "operators must immediately engage the primary auxiliary coolant valve lines.")
    c.drawString(50, 650, "Do not attempt to vent pressure valves manually during an active E-402 thermal spike.")
    
    # Page 2: Assembly Safety
    c.showPage()
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, 750, "ROBOTIC ASSEMBLY LINE INTERFACES - SAFETY CODES")
    
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, 710, "ALARM SYSTEM CODE: ERR-901 - MECHANICAL AXIS MISALIGNMENT")
    
    c.setFont("Helvetica", 11)
    c.drawString(50, 680, "Protocol Action Step 1: Disengage hydraulic pressure arrays immediately.")
    c.drawString(50, 665, "Initiate emergency safe-stop sequence E-Stop 4 from the primary control floor panel.")
    c.drawString(50, 650, "Recalibrate the structural arm axes using the physical laser diagnostic alignment kit.")
    
    c.save()
    print(f"Success! Created a realistic industrial PDF: '{output_filename}'")

if __name__ == "__main__":
    generate_factory_pdf()