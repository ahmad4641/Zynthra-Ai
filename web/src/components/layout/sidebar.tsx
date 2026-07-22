"use client";

import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { 
  LayoutDashboard, 
  MessageSquare, 
  BrainCircuit, 
  Database, 
  FolderGit2, 
  Mic, 
  Settings,
  Users,
  Wrench,
  FileText
} from 'lucide-react';

const MODULES = [
  { name: 'Dashboard', path: '/dashboard', icon: LayoutDashboard },
  { name: 'AI Agents', path: '/chat', icon: MessageSquare },
  { name: 'Workflow Studio', path: '/studio', icon: BrainCircuit },
  { name: 'Knowledge Base', path: '/knowledge', icon: Database },
  { name: 'File Intelligence', path: '/files', icon: FileText },
  { name: 'Tools & MCP', path: '/tools', icon: Wrench },
  { name: 'Voice AI', path: '/voice', icon: Mic },
  { name: 'Workspaces', path: '/projects', icon: FolderGit2 },
  { name: 'Enterprise', path: '/enterprise', icon: Users },
  { name: 'Settings', path: '/settings', icon: Settings },
];

export default function Sidebar() {
  const pathname = usePathname();

  return (
    <aside className="w-64 h-screen border-r border-white/10 bg-[#0A0E17] flex flex-col hidden md:flex">
      {/* Logo */}
      <div className="h-16 flex items-center px-6 border-b border-white/5">
        <div className="w-8 h-8 rounded bg-gradient-to-br from-blue-500 to-purple-600 flex items-center justify-center mr-3 shadow-lg shadow-blue-500/20">
          <span className="font-bold text-white">Z</span>
        </div>
        <span className="text-xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-white to-gray-400">
          Zynthra OS
        </span>
      </div>

      {/* Navigation */}
      <nav className="flex-1 overflow-y-auto py-4 px-3 space-y-1 custom-scrollbar">
        {MODULES.map((module) => {
          const isActive = pathname.startsWith(module.path);
          return (
            <Link
              key={module.path}
              href={module.path}
              className={`
                flex items-center px-3 py-2.5 rounded-xl transition-all duration-200 group
                ${isActive 
                  ? 'bg-blue-500/10 text-blue-400 font-medium' 
                  : 'text-gray-400 hover:bg-white/5 hover:text-gray-200'
                }
              `}
            >
              <module.icon className={`w-5 h-5 mr-3 ${isActive ? 'text-blue-400' : 'text-gray-500 group-hover:text-gray-300'}`} />
              {module.name}
              
              {isActive && (
                <div className="ml-auto w-1.5 h-1.5 rounded-full bg-blue-500 shadow-[0_0_8px_rgba(59,130,246,0.8)]" />
              )}
            </Link>
          );
        })}
      </nav>

      {/* User Profile */}
      <div className="p-4 border-t border-white/5">
        <div className="flex items-center p-2 rounded-xl bg-white/5 hover:bg-white/10 cursor-pointer transition-colors border border-white/5">
          <div className="w-8 h-8 rounded-full bg-gradient-to-r from-pink-500 to-orange-400" />
          <div className="ml-3">
            <p className="text-sm font-medium text-white">Admin User</p>
            <p className="text-xs text-gray-500">Zynthra Enterprise</p>
          </div>
        </div>
      </div>
    </aside>
  );
}
