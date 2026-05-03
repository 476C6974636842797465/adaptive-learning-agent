"use client";
import { useState } from "react";
import ChatPanel from "@/components/ChatPanel";
import ProgressDashboard from "@/components/ProgressDashboard";

export default function Home() {
  const [activeTab, setActiveTab] = useState<"chat" | "progress">("chat");

  return (
    <div className="max-w-6xl mx-auto p-6">
      <header className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900">
          🧠 Adaptive Learning Agent
        </h1>
        <p className="text-gray-600 mt-2">
          Personalized AI tutoring that adapts to your learning style
        </p>
      </header>

      <nav className="flex gap-4 mb-6 border-b">
        {(["chat", "progress"] as const).map((tab) => (
          <button
            key={tab}
            onClick={() => setActiveTab(tab)}
            className={`pb-2 px-1 capitalize font-medium ${
              activeTab === tab
                ? "border-b-2 border-blue-600 text-blue-600"
                : "text-gray-500 hover:text-gray-700"
            }`}
          >
            {tab === "chat" ? "💬 Chat" : "📊 Progress"}
          </button>
        ))}
      </nav>

      {activeTab === "chat" ? <ChatPanel /> : <ProgressDashboard />}
    </div>
  );
}
