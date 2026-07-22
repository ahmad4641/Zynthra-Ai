"use client";

import Sidebar from "@/components/dashboard/sidebar";

const TOOLS = [
  { name: 'Web Search', provider: 'Built-in', status: 'active', icon: '🔍' },
  { name: 'Weather API', provider: 'OpenWeather', status: 'active', icon: '🌤️' },
  { name: 'GitHub', provider: 'MCP Server', status: 'active', icon: '🐙' },
  { name: 'PostgreSQL', provider: 'MCP Server', status: 'active', icon: '🐘' },
  { name: 'Google Drive', provider: 'MCP Server', status: 'pending', icon: '📁' },
  { name: 'Notion', provider: 'MCP Server', status: 'pending', icon: '📓' },
  { name: 'Slack', provider: 'MCP Server', status: 'pending', icon: '💬' },
  { name: 'Terminal', provider: 'Built-in', status: 'active', icon: '💻' },
  { name: 'Python Runner', provider: 'Built-in', status: 'active', icon: '🐍' },
  { name: 'PDF Reader', provider: 'Built-in', status: 'active', icon: '📄' },
  { name: 'Email (Gmail)', provider: 'OAuth', status: 'pending', icon: '✉️' },
  { name: 'Calendar', provider: 'OAuth', status: 'pending', icon: '📅' },
];

export default function ToolsPage() {
  return (
    <div className="flex min-h-screen bg-[#070B14] text-white">
      <Sidebar />
      <main className="flex-1 p-8">
        <div className="flex justify-between items-center mb-8">
          <div>
            <h1 className="text-3xl font-bold">Tools & MCP</h1>
            <p className="text-gray-400 mt-1">Manage AI tools, MCP servers, and external integrations.</p>
          </div>
          <button className="px-5 py-2.5 rounded-xl bg-gradient-to-r from-emerald-600 to-teal-600 font-semibold text-sm hover:from-emerald-500 hover:to-teal-500 transition-all active:scale-95">
            + Register Tool
          </button>
        </div>

        <div className="grid md:grid-cols-3 gap-4">
          {TOOLS.map((tool) => (
            <div key={tool.name} className="p-5 rounded-xl bg-white/5 border border-white/10 hover:border-white/20 transition-all group">
              <div className="flex items-center justify-between mb-3">
                <div className="flex items-center gap-3">
                  <span className="text-2xl">{tool.icon}</span>
                  <div>
                    <h3 className="font-semibold text-sm">{tool.name}</h3>
                    <p className="text-xs text-gray-500">{tool.provider}</p>
                  </div>
                </div>
                <span className={`text-xs px-2.5 py-1 rounded-full font-medium ${
                  tool.status === 'active' 
                    ? 'bg-emerald-500/20 text-emerald-400' 
                    : 'bg-yellow-500/20 text-yellow-400'
                }`}>
                  {tool.status === 'active' ? '● Active' : '○ Pending'}
                </span>
              </div>
            </div>
          ))}
        </div>
      </main>
    </div>
  );
}
