"use client";

import { Handle, Position } from '@xyflow/react';
import { Play } from 'lucide-react';

export default function TriggerNode({ data }: { data: any }) {
  return (
    <div className="bg-gradient-to-b from-purple-900/40 to-purple-900/10 border border-purple-500/30 rounded-full shadow-xl shadow-purple-900/20 backdrop-blur-md px-6 py-3 flex items-center gap-3">
      <div className="p-2 bg-purple-500/20 rounded-full">
        <Play className="w-4 h-4 text-purple-400" />
      </div>
      <div>
        <h3 className="text-sm font-semibold text-purple-100">{data.label || 'Trigger'}</h3>
      </div>
      
      <Handle type="source" position={Position.Bottom} className="w-3 h-3 bg-purple-400 border-none" />
    </div>
  );
}
