from reportlab.platypus import BaseDocTemplate, Frame, PageTemplate
from reportlab.platypus import Paragraph, Spacer, ListFlowable, ListItem
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.pagesizes import A4

def generate_pdf(obras, filename):

    doc = BaseDocTemplate(
        filename,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=60,
        bottomMargin=40
    )

    width, height = A4

    # Crear dos columnas
    frame_width = (width - 80) / 2
    frame_height = height - 100

    frame1 = Frame(
        40,
        40,
        frame_width,
        frame_height,
        id='col1'
    )

    frame2 = Frame(
        40 + frame_width,
        40,
        frame_width,
        frame_height,
        id='col2'
    )

    template = PageTemplate(id='TwoColumns', frames=[frame1, frame2])
    doc.addPageTemplates([template])

    elements = []
    styles = getSampleStyleSheet()

    # Estilos mejorados
    titulo_style = ParagraphStyle(
        'TituloObra',
        parent=styles['Heading2'],
        fontSize=15,
        spaceAfter=8
    )

    campo_style = ParagraphStyle(
        'Campo',
        parent=styles['Normal'],
        fontSize=12,
        spaceAfter=5
    )

    material_style = ParagraphStyle(
        'Material',
        parent=styles['Normal'],
        fontSize=12,
        leftIndent=12,
        spaceAfter=3
    )

    for i, obra in enumerate(obras):

        elements.append(Paragraph(f"<b>OBRA {i+1}:</b> {obra.get('nombre', '')}", titulo_style))
        elements.append(Spacer(1, 6))

        elements.append(Paragraph(f"<b>Fecha de Entrega:</b> {obra.get('fecha_entrega', '')}", campo_style))
        elements.append(Paragraph(f"<b>Jefe de Terreno:</b> {obra.get('jefe', '')}", campo_style))
        elements.append(Paragraph(f"<b>Distrito:</b> {obra.get('distrito', '')}", campo_style))
        elements.append(Paragraph(f"<b>Hora de Llegada:</b> {obra.get('hora_llegada', '')}", campo_style))

        elements.append(Spacer(1, 8))
        elements.append(Paragraph("<b>Materiales:</b>", campo_style))
        elements.append(Spacer(1, 4))

        lista_materiales = []

        for material in obra.get("materiales", []):
            lista_materiales.append(
                ListItem(Paragraph(material, material_style))
            )

        elements.append(ListFlowable(lista_materiales, bulletType='bullet'))
        elements.append(Spacer(1, 18))

    doc.build(elements)