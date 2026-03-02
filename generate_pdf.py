"""Attempt to generate a PDF from analysis_report.html.

Tries multiple methods in order: WeasyPrint, pdfkit (wkhtmltopdf). If neither
is available the script will report that PDF generation couldn't be completed.
"""
import os
import sys

ROOT = os.path.dirname(__file__)
HTML = os.path.join(ROOT, 'analysis_report.html')
OUT = os.path.join(ROOT, 'analysis_report.pdf')

if not os.path.exists(HTML):
    print('Source HTML not found:', HTML)
    sys.exit(2)

# Try WeasyPrint
try:
    from weasyprint import HTML as WHTML
    print('Using WeasyPrint to render PDF...')
    WHTML(HTML).write_pdf(OUT)
    print('Wrote PDF to', OUT)
    sys.exit(0)
except Exception as e:
    print('WeasyPrint not available or failed:', e)

# Try pdfkit (wkhtmltopdf)
try:
    import pdfkit
    print('Using pdfkit/wkhtmltopdf...')
    pdfkit.from_file(HTML, OUT)
    print('Wrote PDF to', OUT)
    sys.exit(0)
except Exception as e:
    print('pdfkit/wkhtmltopdf not available or failed:', e)

print('No supported PDF renderer is available in the environment.')
print('Options: pip install weasyprint (plus its dependencies) or install wkhtmltopdf and pdfkit.')
sys.exit(1)
