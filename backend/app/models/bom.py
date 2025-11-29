from pydantic import BaseModel, Field
from typing import Optional

class ProjectInfo(BaseModel):
    """Project information extracted from the architectural diagram."""
    title: Optional[str] = None
    drawing_number: Optional[str] = None
    scale: Optional[str] = None
    date: Optional[str] = None
    architect: Optional[str] = None
    project_number: Optional[str] = None

class BOMItem(BaseModel):
    """A single item in the bill of materials."""
    item_number: str = Field(..., description="Sequential item number or reference")
    category: str = Field(..., description="Category (e.g., Structural, Electrical, Plumbing, Fixtures)")
    description: str = Field(..., description="Detailed description of the item")
    quantity: float = Field(..., description="Quantity of items", gt=0)
    unit: str = Field(..., description="Unit of measurement (e.g., EA, SF, LF, GAL)")
    specifications: Optional[str] = Field(None, description="Technical specifications or part numbers")
    notes: Optional[str] = Field(None, description="Additional notes or remarks")
    location: Optional[str] = Field(None, description="Location reference in the diagram")

class BillOfMaterials(BaseModel):
    """Complete bill of materials extracted from an architectural diagram."""
    project_info: ProjectInfo
    bill_of_materials: list[BOMItem] = Field(default_factory=list)
    notes: list[str] = Field(default_factory=list, description="General notes about the extraction")
    confidence_score: float = Field(
        default=0.0,
        ge=0.0,
        le=1.0,
        description="Confidence score of the extraction (0-1)"
    )
    diagram_type: Optional[str] = Field(None, description="Type of diagram (e.g., Floor Plan, Elevation, Detail)")
