from pydantic import BaseModel
from typing import List, Optional
from datetime import date

class DischargeSummaryUpdate(BaseModel):
    """Schema for validating the inline edits on the Discharge Summary table"""
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    admission_date: Optional[date] = None
    discharge_date: Optional[date] = None
    department: Optional[str] = None
    status: Optional[str] = None

class DischargeDataRequest(BaseModel):
    """Schema for requesting specific clinical tabs (e.g., ["vitals", "medication"])"""
    selected_sections: List[str]