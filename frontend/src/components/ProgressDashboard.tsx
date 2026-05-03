"use client";

export default function ProgressDashboard() {
  const mockTopics = [
    { name: "Python Basics", mastery: 0.85 },
    { name: "Data Structures", mastery: 0.62 },
    { name: "Algorithms", mastery: 0.45 },
    { name: "Machine Learning", mastery: 0.30 },
  ];

  return (
    <div className="bg-white rounded-xl shadow p-6">
      <h2 className="text-xl font-semibold mb-4">Knowledge Mastery</h2>
      <div className="space-y-4">
        {mockTopics.map((topic) => (
          <div key={topic.name}>
            <div className="flex justify-between text-sm mb-1">
              <span className="font-medium">{topic.name}</span>
              <span className="text-gray-500">
                {Math.round(topic.mastery * 100)}%
              </span>
            </div>
            <div className="h-3 bg-gray-200 rounded-full overflow-hidden">
              <div
                className="h-full bg-blue-600 rounded-full transition-all"
                style={{ width: `${topic.mastery * 100}%` }}
              />
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
