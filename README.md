# YAML to PDF Converter

A simple Python application to convert YAML files to formatted PDF documents.

## Installation

1. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Basic usage:

```bash
python yaml2pdf.py input.yaml output.pdf
```

With A4 page size:

```bash
python yaml2pdf.py input.yaml output.pdf --page-size a4
```

### Options

- `input`: Path to the input YAML file (required)
- `output`: Path to the output PDF file (required)
- `--page-size`: Page size for the PDF, either 'letter' or 'a4' (default: letter)

## Example

Create a sample YAML file:

```yaml
# example.yaml
name: John Doe
age: 30
email: john.doe@example.com
address:
  street: 123 Main St
  city: New York
  zip: 10001
hobbies:
  - reading
  - coding
  - hiking
skills:
  - name: Python
    level: Expert
  - name: JavaScript
    level: Intermediate
```

Convert to PDF:

```bash
python yaml2pdf.py example.yaml example.pdf
```

## Features

- Clean, formatted output with proper indentation
- Supports nested YAML structures (dictionaries and lists)
- Customizable page sizes (Letter and A4)
- Bold keys for better readability
- Professional styling

## Requirements

- Python 3.6+
- PyYAML
- ReportLab
