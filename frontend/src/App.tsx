import { useState } from 'react';
import FileUpload from './components/FileUpload';
import BOMTable from './components/BOMTable';
import { uploadPDF, analyzePDF, exportToCSV, exportToJSON } from './services/api';
import { AnalyzeResponse } from './types/bom';

function App() {
  const [isUploading, setIsUploading] = useState(false);
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [result, setResult] = useState<AnalyzeResponse | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [uploadedFileName, setUploadedFileName] = useState<string>('');

  const handleFileSelect = async (file: File) => {
    setError(null);
    setResult(null);
    setIsUploading(true);
    setUploadedFileName(file.name);

    try {
      // Upload the file
      const uploadResponse = await uploadPDF(file);
      console.log('Upload successful:', uploadResponse);

      // Immediately start analyzing
      setIsUploading(false);
      setIsAnalyzing(true);

      const analyzeResponse = await analyzePDF(uploadResponse.file_id, file.name);
      console.log('Analysis complete:', analyzeResponse);

      if (analyzeResponse.success) {
        setResult(analyzeResponse);
      } else {
        setError(analyzeResponse.error || 'Analysis failed');
      }
    } catch (err: any) {
      console.error('Error:', err);
      setError(err.response?.data?.detail || err.message || 'An error occurred');
    } finally {
      setIsUploading(false);
      setIsAnalyzing(false);
    }
  };

  const handleExportCSV = () => {
    if (result) {
      exportToCSV(result);
    }
  };

  const handleExportJSON = () => {
    if (result) {
      exportToJSON(result);
    }
  };

  const handleReset = () => {
    setResult(null);
    setError(null);
    setUploadedFileName('');
  };

  return (
    <div className="min-h-screen bg-gray-50 py-8 px-4 sm:px-6 lg:px-8">
      <div className="max-w-7xl mx-auto">
        {/* Header */}
        <div className="text-center mb-8">
          <h1 className="text-4xl font-bold text-gray-900 mb-2">
            Architectural BOM Extractor
          </h1>
          <p className="text-lg text-gray-600">
            Upload architectural PDF diagrams to automatically extract bill of materials
          </p>
        </div>

        {/* Upload Section */}
        {!result && !isAnalyzing && (
          <div className="max-w-2xl mx-auto">
            <FileUpload onFileSelect={handleFileSelect} isUploading={isUploading} />

            {error && (
              <div className="mt-4 bg-red-50 border border-red-200 rounded-lg p-4">
                <p className="text-sm text-red-800">
                  <span className="font-semibold">Error:</span> {error}
                </p>
              </div>
            )}
          </div>
        )}

        {/* Analyzing State */}
        {isAnalyzing && (
          <div className="max-w-2xl mx-auto text-center">
            <div className="bg-white rounded-lg shadow p-8">
              <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
              <p className="mt-4 text-lg font-medium text-gray-900">
                Analyzing {uploadedFileName}...
              </p>
              <p className="mt-2 text-sm text-gray-600">
                This may take 15-30 seconds depending on the complexity of the diagram
              </p>
            </div>
          </div>
        )}

        {/* Results Section */}
        {result && result.success && (
          <div className="space-y-6">
            {/* Action Bar */}
            <div className="bg-white rounded-lg shadow p-4 flex items-center justify-between">
              <div>
                <h2 className="text-lg font-semibold text-gray-900">
                  {result.filename}
                </h2>
                <p className="text-sm text-gray-600">
                  Processed in {result.processing_time_seconds.toFixed(2)} seconds
                </p>
              </div>
              <div className="flex gap-2">
                <button
                  onClick={handleExportCSV}
                  className="px-4 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 transition-colors"
                >
                  Export CSV
                </button>
                <button
                  onClick={handleExportJSON}
                  className="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors"
                >
                  Export JSON
                </button>
                <button
                  onClick={handleReset}
                  className="px-4 py-2 bg-gray-600 text-white rounded-lg hover:bg-gray-700 transition-colors"
                >
                  New Upload
                </button>
              </div>
            </div>

            {/* BOM Table */}
            <BOMTable
              projectInfo={result.bill_of_materials.project_info}
              items={result.bill_of_materials.bill_of_materials}
              confidenceScore={result.bill_of_materials.confidence_score}
            />

            {/* Notes */}
            {result.bill_of_materials.notes.length > 0 && (
              <div className="bg-yellow-50 border border-yellow-200 rounded-lg p-4">
                <h3 className="font-semibold text-yellow-900 mb-2">Notes:</h3>
                <ul className="list-disc list-inside space-y-1">
                  {result.bill_of_materials.notes.map((note, index) => (
                    <li key={index} className="text-sm text-yellow-800">
                      {note}
                    </li>
                  ))}
                </ul>
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
}

export default App;
