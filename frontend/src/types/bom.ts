export interface ProjectInfo {
  title?: string | null;
  drawing_number?: string | null;
  scale?: string | null;
  date?: string | null;
  architect?: string | null;
  project_number?: string | null;
}

export interface BOMItem {
  item_number: string;
  category: string;
  description: string;
  quantity: number;
  unit: string;
  specifications?: string | null;
  notes?: string | null;
  location?: string | null;
}

export interface BillOfMaterials {
  project_info: ProjectInfo;
  bill_of_materials: BOMItem[];
  notes: string[];
  confidence_score: number;
  diagram_type?: string | null;
}

export interface UploadResponse {
  file_id: string;
  filename: string;
  size_bytes: number;
  message: string;
}

export interface AnalyzeResponse {
  file_id: string;
  filename: string;
  bill_of_materials: BillOfMaterials;
  processing_time_seconds: number;
  success: boolean;
  error?: string | null;
}
