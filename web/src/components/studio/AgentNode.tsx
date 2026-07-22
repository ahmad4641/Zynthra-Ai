"use client";

import { Handle, Position } from '@xyflow/react';
import { Cpu } from 'lucide-react';

export default function AgentNode({ data }: { data: any }) {
  return (
    <div className="bg-gradient-to-b from-blue-900/40 to-blue-900/10 border border-blue-500/30 rounded-xl shadow-xl shadow-blue-900/20 backdrop-blur-md min-w-[250px] overflow-hidden group">
      <Handle type="target" position={Position.Top} className="w-3 h-3 bg-blue-400 border-none" />
      
      <div className="bg-blue-500/20 px-4 py-3 flex items-center gap-3 border-b border-blue-500/30">
        <div className="p-2 bg-blue-500/20 rounded-lg">
          <Cpu className="w-4 h-4 text-blue-400" />
        </div>
        <div>
          <h3 className="text-sm font-semibold text-blue-100">{data.label || 'Agent'}</h3>
          <p className="text-[10px] text-blue-300 uppercase tracking-wider">{data.model || 'gpt-4o'}</p>
        </div>
      </div>
      
      <div className="p-4">
        <p className="text-xs text-gray-400 mb-2 font-semibold">System Prompt</p>
        <div className="text-xs text-gray-300 bg-black/40 rounded p-2 border border-white/5 line-clamp-3">
          {data.systemPrompt || "You are a helpful AI."}
        </div>
      </div>

      <Handle type="source" position={Position.Bottom} className="w-3 h-3 bg-blue-400 border-none" />
    </div>
  );
}
