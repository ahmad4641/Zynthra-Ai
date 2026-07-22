"use client";

import { Handle, Position } from '@xyflow/react';
import { Wrench } from 'lucide-react';

export default function ToolNode({ data }: { data: any }) {
  return (
    <div className="bg-gradient-to-b from-emerald-900/40 to-emerald-900/10 border border-emerald-500/30 rounded-xl shadow-xl shadow-emerald-900/20 backdrop-blur-md min-w-[200px] overflow-hidden">
      <Handle type="target" position={Position.Left} className="w-3 h-3 bg-emerald-400 border-none" />
      
      <div className="px-4 py-3 flex items-center gap-3">
        <div className="p-2 bg-emerald-500/20 rounded-lg">
          <Wrench className="w-4 h-4 text-emerald-400" />
        </div>
        <div>
          <h3 className="text-sm font-semibold text-emerald-100">{data.label || 'Tool'}</h3>
          <p className="text-[10px] text-emerald-300 uppercase tracking-wider">{data.toolName || 'custom'}</p>
        </div>
      </div>

      <Handle type="source" position={Position.Right} className="w-3 h-3 bg-emerald-400 border-none" />
    </div>
  );
}
