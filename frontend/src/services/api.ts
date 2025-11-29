import axios from 'axios';
import { UploadResponse, AnalyzeResponse } from '../types/bom';

const API_BASE_URL = 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const uploadPDF = async (file: File): Promise<UploadResponse> => {
  const formData = new FormData();
  formData.append('file', file);

  const response = await api.post<UploadResponse>('/api/upload', formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  });

  return response.data;
};

export const analyzePDF = async (fileId: string, filename: string): Promise<AnalyzeResponse> => {
  const response = await api.post<AnalyzeResponse>('/api/analyze', {
    file_id: fileId,
    filename: filename,
  });

  return response.data;
};

export const exportToCSV = (data: AnalyzeResponse): void => {
  const { bill_of_materials } = data.bill_of_materials;

  if (bill_of_materials.length === 0) {
    alert('No items to export');
    return;
  }

  // Create CSV header
  const headers = [
    'Item Number',
    'Category',
    'Description',
    'Quantity',
    'Unit',
    'Specifications',
    'Notes',
    'Location'
  ];

  // Create CSV rows
  const rows = bill_of_materials.map(item => [
    item.item_number,
    item.category,
    item.description,
    item.quantity.toString(),
    item.unit,
    item.specifications || '',
    item.notes || '',
    item.location || ''
  ]);

  // Combine headers and rows
  const csvContent = [
    headers.join(','),
    ...rows.map(row => row.map(cell => `"${cell}"`).join(','))
  ].join('\n');

  // Download file
  const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' });
  const link = document.createElement('a');
  const url = URL.createObjectURL(blob);

  link.setAttribute('href', url);
  link.setAttribute('download', `${data.filename.replace('.pdf', '')}_bom.csv`);
  link.style.visibility = 'hidden';
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
};

export const exportToJSON = (data: AnalyzeResponse): void => {
  const jsonContent = JSON.stringify(data.bill_of_materials, null, 2);
  const blob = new Blob([jsonContent], { type: 'application/json' });
  const link = document.createElement('a');
  const url = URL.createObjectURL(blob);

  link.setAttribute('href', url);
  link.setAttribute('download', `${data.filename.replace('.pdf', '')}_bom.json`);
  link.style.visibility = 'hidden';
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
};
