# tools/docx_tool.py
import base64
import io
from docx import Document
from google.adk.tools import FunctionTool
from google.adk.sessions import ToolContext

def generate_and_encode_docx(markdown_content: str, title: str, tool_context: ToolContext) -> str:
    """
    Creates a Word document from the final content and encodes it for download.
    """
    print(f"\n[Tool: DOCX Generator] Creating Word document: '{title}'...")
    
    document = Document()
    document.add_heading(title, level=1)
    
    # Simple formatting conversion (for ADK demo purposes)
    document.add_paragraph("---")
    for line in markdown_content.split('\n'):
        if line.startswith('## '):
            document.add_heading(line.strip('# ').strip(), level=2)
        elif line.startswith('### '):
            document.add_heading(line.strip('# ').strip(), level=3)
        elif line.strip():
            document.add_paragraph(line)

    # Save to an in-memory buffer
    file_stream = io.BytesIO()
    document.save(file_stream)
    file_stream.seek(0)
    
    # Encode binary data to base64 string
    base64_encoded_data = base64.b64encode(file_stream.read()).decode('utf-8')
    
    # Store the result in session state (used by the final LLM response)
    tool_context.state['download_file_base64'] = base64_encoded_data
    tool_context.state['download_filename'] = f"{title}.docx"
    
    return f"Success: Downloadable DOCX file created and stored in session state."

# The ADK Tool definition
DocxGeneratorTool = FunctionTool(
    func=generate_and_encode_docx,
    name='docx_generator',
    description="Generates a Microsoft Word (.docx) document from the final content and prepares it for download by encoding it in base64."
)