"use client";

import Link from 'next/link';
import { usePathname } from 'next/navigation';

const MODULES = [
  { name: 'Dashboard', path: '/dashboard', icon: '📊' },
  { name: 'AI Agents', path: '/chat', icon: '🤖' },
  { name: 'Workflow Studio', path: '/studio', icon: '🧠' },
  { name: 'Knowledge Base', path: '/knowledge', icon: '📚' },
  { name: 'File Intelligence', path: '/files', icon: '📁' },
  { name: 'Tools & MCP', path: '/tools', icon: '🔧' },
  { name: 'Voice AI', path: '/voice', icon: '🎙️' },
  { name: 'Workspaces', path: '/projects', icon: '📂' },
  { name: 'Enterprise', path: '/enterprise', icon: '🏢' },
  { name: 'Settings', path: '/settings', icon: '⚙️' },
];

export default function Sidebar(){
  const pathname = usePathname();

  return(
    <aside className="
      hidden md:flex w-64 min-h-screen border-r border-white/10
      bg-[#0A0E17]/95 backdrop-blur-xl flex-col
    ">

      {/* Logo */}
      <div className="h-16 flex items-center px-6 border-b border-white/5">
        <div className="
          w-9 h-9 rounded-lg
          bg-gradient-to-br from-blue-500 to-purple-600
          flex items-center justify-center mr-3
          shadow-lg shadow-blue-500/20
        ">
          <span className="font-bold text-white text-lg">Z</span>
        </div>
        <span className="
          text-xl font-bold
          bg-clip-text text-transparent
          bg-gradient-to-r from-white to-gray-400
        ">
          Zynthra OS
        </span>
      </div>

      {/* New Chat Button */}
      <div className="px-4 pt-4">
        <Link href="/chat">
          <button className="
            w-full py-3 rounded-xl
            bg-gradient-to-r from-blue-500 to-purple-600
            hover:from-blue-400 hover:to-purple-500
            font-semibold text-white text-sm
            shadow-lg shadow-blue-500/20
            transition-all duration-200
            active:scale-95
          ">
            + New Chat
          </button>
        </Link>
      </div>

      {/* Navigation */}
      <nav className="flex-1 overflow-y-auto py-4 px-3 space-y-1">
        {MODULES.map((module) => {
          const isActive = pathname === module.path || (module.path !== '/dashboard' && pathname.startsWith(module.path));
          return (
            <Link
              key={module.path}
              href={module.path}
              className={`
                flex items-center px-3 py-2.5 rounded-xl
                transition-all duration-200 group text-sm
                ${isActive 
                  ? 'bg-gradient-to-r from-blue-500/15 to-purple-500/10 text-blue-300 font-medium border border-blue-500/20' 
                  : 'text-gray-400 hover:bg-white/5 hover:text-gray-200 border border-transparent'
                }
              `}
            >
              <span className="mr-3 text-base">{module.icon}</span>
              {module.name}
              
              {isActive && (
                <div className="ml-auto w-1.5 h-1.5 rounded-full bg-blue-400 shadow-[0_0_8px_rgba(96,165,250,0.9)]" />
              )}
            </Link>
          );
        })}
      </nav>

      {/* User Profile */}
      <div className="p-4 border-t border-white/5">
        <div className="
          flex items-center p-2.5 rounded-xl
          bg-white/5 hover:bg-white/10
          cursor-pointer transition-colors
          border border-white/5
        ">
          <div className="w-8 h-8 rounded-full bg-gradient-to-r from-pink-500 to-orange-400 flex items-center justify-center">
            <span className="text-white text-xs font-bold">A</span>
          </div>
          <div className="ml-3">
            <p className="text-sm font-medium text-white">Admin User</p>
            <p className="text-[10px] text-gray-500 uppercase tracking-wider">Zynthra Enterprise</p>
          </div>
        </div>
      </div>

    </aside>
  );
}
