"use client";

import Sidebar from "@/components/dashboard/sidebar";

export default function KnowledgeBasePage() {
  return (
    <div className="flex min-h-screen bg-[#070B14] text-white">
      <Sidebar />
      <main className="flex-1 p-8">
        <h1 className="text-3xl font-bold mb-2">Knowledge Base</h1>
        <p className="text-gray-400 mb-8">Upload documents and build your AI's long-term knowledge.</p>

        {/* Upload Section */}
        <div className="border-2 border-dashed border-white/10 rounded-2xl p-12 text-center hover:border-blue-500/30 transition-colors cursor-pointer mb-8">
          <div className="text-5xl mb-4">📄</div>
          <h3 className="text-lg font-semibold mb-2">Drop files here or click to upload</h3>
          <p className="text-gray-500 text-sm">Supports PDF, DOCX, TXT, CSV, MD — up to 50MB</p>
        </div>

        {/* Processed Documents */}
        <h2 className="text-xl font-semibold mb-4">Processed Documents</h2>
        <div className="grid md:grid-cols-3 gap-4">
          {['architecture.md', 'roadmap.pdf', 'api-docs.docx'].map((file) => (
            <div key={file} className="p-4 rounded-xl bg-white/5 border border-white/10 hover:border-blue-500/20 transition-colors">
              <div className="flex items-center gap-3 mb-3">
                <span className="text-2xl">📁</span>
                <span className="font-medium text-sm">{file}</span>
              </div>
              <div className="flex items-center gap-2">
                <div className="h-1.5 flex-1 rounded-full bg-white/10 overflow-hidden">
                  <div className="h-full w-full bg-gradient-to-r from-emerald-500 to-teal-400 rounded-full" />
                </div>
                <span className="text-xs text-emerald-400">Embedded</span>
              </div>
            </div>
          ))}
        </div>
      </main>
    </div>
  );
}
