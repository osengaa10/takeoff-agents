import { BOMItem, ProjectInfo } from '../types/bom';

interface BOMTableProps {
  projectInfo: ProjectInfo;
  items: BOMItem[];
  confidenceScore: number;
}

export default function BOMTable({ projectInfo, items, confidenceScore }: BOMTableProps) {
  return (
    <div className="space-y-6">
      {/* Project Info */}
      {(projectInfo.title || projectInfo.drawing_number) && (
        <div className="bg-white rounded-lg shadow p-6">
          <h3 className="text-lg font-semibold mb-4 text-gray-900">Project Information</h3>
          <div className="grid grid-cols-2 md:grid-cols-3 gap-4 text-sm">
            {projectInfo.title && (
              <div>
                <span className="font-medium text-gray-700">Title:</span>
                <span className="ml-2 text-gray-900">{projectInfo.title}</span>
              </div>
            )}
            {projectInfo.drawing_number && (
              <div>
                <span className="font-medium text-gray-700">Drawing #:</span>
                <span className="ml-2 text-gray-900">{projectInfo.drawing_number}</span>
              </div>
            )}
            {projectInfo.scale && (
              <div>
                <span className="font-medium text-gray-700">Scale:</span>
                <span className="ml-2 text-gray-900">{projectInfo.scale}</span>
              </div>
            )}
            {projectInfo.date && (
              <div>
                <span className="font-medium text-gray-700">Date:</span>
                <span className="ml-2 text-gray-900">{projectInfo.date}</span>
              </div>
            )}
            {projectInfo.architect && (
              <div>
                <span className="font-medium text-gray-700">Architect:</span>
                <span className="ml-2 text-gray-900">{projectInfo.architect}</span>
              </div>
            )}
            {projectInfo.project_number && (
              <div>
                <span className="font-medium text-gray-700">Project #:</span>
                <span className="ml-2 text-gray-900">{projectInfo.project_number}</span>
              </div>
            )}
          </div>
          <div className="mt-4">
            <span className="font-medium text-gray-700">Confidence Score:</span>
            <span className={`ml-2 font-semibold ${
              confidenceScore >= 0.8 ? 'text-green-600' :
              confidenceScore >= 0.6 ? 'text-yellow-600' :
              'text-red-600'
            }`}>
              {(confidenceScore * 100).toFixed(0)}%
            </span>
          </div>
        </div>
      )}

      {/* BOM Table */}
      <div className="bg-white rounded-lg shadow overflow-hidden">
        <div className="px-6 py-4 border-b border-gray-200">
          <h3 className="text-lg font-semibold text-gray-900">
            Bill of Materials ({items.length} items)
          </h3>
        </div>

        <div className="overflow-x-auto">
          <table className="min-w-full divide-y divide-gray-200">
            <thead className="bg-gray-50">
              <tr>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                  Item #
                </th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                  Category
                </th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                  Description
                </th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                  Quantity
                </th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                  Unit
                </th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                  Specifications
                </th>
                <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">
                  Notes
                </th>
              </tr>
            </thead>
            <tbody className="bg-white divide-y divide-gray-200">
              {items.length === 0 ? (
                <tr>
                  <td colSpan={7} className="px-6 py-4 text-center text-sm text-gray-500">
                    No items found
                  </td>
                </tr>
              ) : (
                items.map((item, index) => (
                  <tr key={index} className="hover:bg-gray-50">
                    <td className="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900">
                      {item.item_number}
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                      {item.category}
                    </td>
                    <td className="px-6 py-4 text-sm text-gray-900">
                      {item.description}
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                      {item.quantity}
                    </td>
                    <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                      {item.unit}
                    </td>
                    <td className="px-6 py-4 text-sm text-gray-900">
                      {item.specifications || '-'}
                    </td>
                    <td className="px-6 py-4 text-sm text-gray-500">
                      {item.notes || '-'}
                    </td>
                  </tr>
                ))
              )}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
