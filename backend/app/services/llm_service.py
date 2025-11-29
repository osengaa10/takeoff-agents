import anthropic
from pathlib import Path
from app.config import get_settings

settings = get_settings()

class LLMService:
    """Service for interacting with Anthropic Claude API."""

    SYSTEM_PROMPT = """You are an expert architectural document analyzer specializing in extracting Bills of Materials (BOM) from architectural diagrams, blueprints, floor plans, and construction drawings.

Your task is to carefully analyze the provided PDF and extract all relevant information about materials, components, fixtures, and specifications.

Follow these guidelines:
1. Identify all components, materials, fixtures, and finishes visible in the diagram
2. Extract quantities wherever specified or countable
3. Note specifications, dimensions, or part numbers when visible
4. Categorize items logically (e.g., Structural, Electrical, Plumbing, HVAC, Fixtures, Finishes, Doors/Windows)
5. Extract project information from title blocks if present
6. Include location references when items are labeled with room numbers or grid references
7. If quantities are not explicitly stated, indicate this in the notes
8. Provide your confidence level in the extraction quality

Be thorough and precise. If information is unclear or ambiguous, note this in the item's notes field."""

    def __init__(self):
        self.client = anthropic.Anthropic(api_key=settings.anthropic_api_key)

    async def extract_bom(self, pdf_path: str) -> dict:
        """
        Extract bill of materials from a PDF using Claude's vision capabilities.

        Args:
            pdf_path: Path to the PDF file

        Returns:
            Dictionary containing the extracted BOM data
        """
        # Read PDF file and encode to base64
        import base64
        with open(pdf_path, 'rb') as f:
            pdf_data = f.read()
            pdf_base64 = base64.standard_b64encode(pdf_data).decode('utf-8')

        # Create the message with PDF document
        message = self.client.messages.create(
            model="claude-sonnet-4-5",
            max_tokens=16384,
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "document",
                            "source": {
                                "type": "base64",
                                "media_type": "application/pdf",
                                "data": pdf_base64,
                            },
                        },
                        {
                            "type": "text",
                            "text": """Please analyze this architectural diagram and extract a comprehensive bill of materials.

Return your response as a valid JSON object with the following structure:
{
  "project_info": {
    "title": "string or null",
    "drawing_number": "string or null",
    "scale": "string or null",
    "date": "string or null",
    "architect": "string or null",
    "project_number": "string or null"
  },
  "bill_of_materials": [
    {
      "item_number": "string (e.g., '1', '2', 'A1')",
      "category": "string (e.g., 'Structural', 'Electrical', 'Plumbing')",
      "description": "string (concise description)",
      "quantity": number (numeric value, use 1 if not specified),
      "unit": "string (e.g., 'EA', 'SF', 'LF', 'GAL')",
      "specifications": "string or null (brief)",
      "notes": "string or null (brief)",
      "location": "string or null"
    }
  ],
  "notes": ["array of strings with key observations"],
  "confidence_score": number (0.0 to 1.0),
  "diagram_type": "string or null (e.g., 'Floor Plan', 'Elevation', 'Detail')"
}

IMPORTANT: Keep descriptions concise to fit within output limits. Ensure the response is valid, complete JSON with no markdown formatting."""
                        }
                    ]
                }
            ],
            system=self.SYSTEM_PROMPT
        )

        # Extract the response content
        response_text = message.content[0].text

        # Parse JSON response
        import json
        import re
        try:
            # First, try to remove markdown code fences if present
            cleaned_text = response_text.strip()

            # Remove markdown code fences (```json ... ``` or ``` ... ```)
            if cleaned_text.startswith('```'):
                # Find the first newline after opening fence
                first_newline = cleaned_text.find('\n')
                if first_newline != -1:
                    cleaned_text = cleaned_text[first_newline + 1:]

                # Remove closing fence
                if cleaned_text.endswith('```'):
                    cleaned_text = cleaned_text[:-3].rstrip()

            # Try to find JSON in the response
            start_idx = cleaned_text.find('{')
            end_idx = cleaned_text.rfind('}') + 1

            if start_idx != -1 and end_idx > start_idx:
                json_str = cleaned_text[start_idx:end_idx]
                result = json.loads(json_str)
                return result
            else:
                # If no JSON found, try parsing the whole response
                return json.loads(cleaned_text)
        except json.JSONDecodeError as e:
            # Fallback: return a structured error response
            return {
                "project_info": {
                    "title": None,
                    "drawing_number": None,
                    "scale": None,
                    "date": None,
                    "architect": None,
                    "project_number": None
                },
                "bill_of_materials": [],
                "notes": [
                    "Error parsing Claude's response",
                    f"JSON decode error: {str(e)}",
                    f"Raw response: {response_text}"
                ],
                "confidence_score": 0.0,
                "diagram_type": None
            }
