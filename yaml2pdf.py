#!/usr/bin/env python3
"""
YAML to PDF Converter
Converts YAML files to formatted PDF documents
"""

import yaml
import sys
import argparse
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Preformatted
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.colors import HexColor
from io import StringIO


def format_yaml_content(data, indent=0):
    """
    Format YAML data into a readable string with proper indentation
    """
    output = []
    indent_str = "  " * indent
    
    if isinstance(data, dict):
        for key, value in data.items():
            if isinstance(value, (dict, list)):
                output.append(f"{indent_str}<b>{key}:</b>")
                output.extend(format_yaml_content(value, indent + 1))
            else:
                output.append(f"{indent_str}<b>{key}:</b> {value}")
    elif isinstance(data, list):
        for i, item in enumerate(data):
            if isinstance(item, (dict, list)):
                output.append(f"{indent_str}- ")
                output.extend(format_yaml_content(item, indent + 1))
            else:
                output.append(f"{indent_str}- {item}")
    else:
        output.append(f"{indent_str}{data}")
    
    return output


def yaml_to_pdf(yaml_file, pdf_file, page_size='letter'):
    """
    Convert YAML file to PDF
    
    Args:
        yaml_file: Path to input YAML file
        pdf_file: Path to output PDF file
        page_size: Page size ('letter' or 'a4')
    """
    # Read YAML file
    try:
        with open(yaml_file, 'r', encoding='utf-8') as f:
            yaml_data = yaml.safe_load(f)
    except FileNotFoundError:
        print(f"Error: File '{yaml_file}' not found")
        sys.exit(1)
    except yaml.YAMLError as e:
        print(f"Error parsing YAML: {e}")
        sys.exit(1)
    
    # Set page size
    pagesize = letter if page_size.lower() == 'letter' else A4
    
    # Create PDF
    doc = SimpleDocTemplate(
        pdf_file,
        pagesize=pagesize,
        rightMargin=0.75*inch,
        leftMargin=0.75*inch,
        topMargin=0.75*inch,
        bottomMargin=0.75*inch
    )
    
    # Container for PDF elements
    story = []
    
    # Styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=18,
        textColor=HexColor('#2C3E50'),
        spaceAfter=20,
        alignment=TA_LEFT
    )
    
    content_style = ParagraphStyle(
        'Content',
        parent=styles['Normal'],
        fontSize=10,
        leading=14,
        fontName='Courier',
        textColor=HexColor('#34495E'),
        leftIndent=0,
        spaceAfter=6
    )
    
    # Add title
    title = Paragraph(f"YAML Document: {yaml_file}", title_style)
    story.append(title)
    story.append(Spacer(1, 0.2*inch))
    
    # Format and add content
    formatted_lines = format_yaml_content(yaml_data)
    
    for line in formatted_lines:
        para = Paragraph(line, content_style)
        story.append(para)
    
    # Build PDF
    try:
        doc.build(story)
        print(f"Successfully converted '{yaml_file}' to '{pdf_file}'")
    except Exception as e:
        print(f"Error creating PDF: {e}")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description='Convert YAML files to PDF documents',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s config.yaml output.pdf
  %(prog)s data.yml report.pdf --page-size a4
        """
    )
    
    parser.add_argument('input', help='Input YAML file')
    parser.add_argument('output', help='Output PDF file')
    parser.add_argument(
        '--page-size',
        choices=['letter', 'a4'],
        default='letter',
        help='PDF page size (default: letter)'
    )
    
    args = parser.parse_args()
    
    yaml_to_pdf(args.input, args.output, args.page_size)


if __name__ == '__main__':
    main()
