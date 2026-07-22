"use client";

import Sidebar from "@/components/dashboard/sidebar";

export default function FilesPage() {
  return (
    <div className="flex min-h-screen bg-[#070B14] text-white">
      <Sidebar />
      <main className="flex-1 p-8">
        <h1 className="text-3xl font-bold mb-2">File Intelligence</h1>
        <p className="text-gray-400 mb-8">AI-powered analysis of PDF, Word, Excel, Images, Audio & Video.</p>

        <div className="grid md:grid-cols-3 gap-5">
          {[
            { icon: '📄', name: 'PDF Analyzer', desc: 'Extract, summarize, and Q&A on PDFs', color: 'from-red-500/20 to-red-900/10', border: 'border-red-500/20' },
            { icon: '📝', name: 'Word / DOCX', desc: 'Parse and analyze Word documents', color: 'from-blue-500/20 to-blue-900/10', border: 'border-blue-500/20' },
            { icon: '📊', name: 'Excel / CSV', desc: 'Data analysis and chart generation', color: 'from-emerald-500/20 to-emerald-900/10', border: 'border-emerald-500/20' },
            { icon: '🖼️', name: 'Image OCR', desc: 'Extract text from images with Vision AI', color: 'from-purple-500/20 to-purple-900/10', border: 'border-purple-500/20' },
            { icon: '🎵', name: 'Audio STT', desc: 'Transcribe audio files to text', color: 'from-orange-500/20 to-orange-900/10', border: 'border-orange-500/20' },
            { icon: '🎬', name: 'Video Analysis', desc: 'Extract frames, audio and summarize', color: 'from-pink-500/20 to-pink-900/10', border: 'border-pink-500/20' },
          ].map((item) => (
            <div key={item.name} className={`p-6 rounded-2xl bg-gradient-to-b ${item.color} border ${item.border} hover:scale-[1.02] transition-all cursor-pointer`}>
              <div className="text-4xl mb-4">{item.icon}</div>
              <h3 className="text-lg font-semibold mb-1">{item.name}</h3>
              <p className="text-sm text-gray-400">{item.desc}</p>
            </div>
          ))}
        </div>
      </main>
    </div>
  );
}
