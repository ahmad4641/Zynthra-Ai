"use client";

import React, { useState, useCallback } from 'react';
import {
  ReactFlow,
  MiniMap,
  Controls,
  Background,
  useNodesState,
  useEdgesState,
  addEdge,
  Connection,
  Edge,
  BackgroundVariant,
} from '@xyflow/react';
import '@xyflow/react/dist/style.css';

import AgentNode from '@/components/studio/AgentNode';
import ToolNode from '@/components/studio/ToolNode';
import TriggerNode from '@/components/studio/TriggerNode';

import Sidebar from '@/components/dashboard/sidebar';

const nodeTypes = {
  agent: AgentNode,
  tool: ToolNode,
  trigger: TriggerNode,
};

const initialNodes = [
  { id: '1', type: 'trigger', position: { x: 250, y: 50 }, data: { label: 'Manual Trigger' } },
  { id: '2', type: 'agent', position: { x: 200, y: 200 }, data: { label: 'Research Agent', model: 'gpt-4o', systemPrompt: 'Find the latest news about AI.' } },
  { id: '3', type: 'tool', position: { x: 500, y: 250 }, data: { label: 'Search', toolName: 'web_search' } },
];

const initialEdges = [
  { id: 'e1-2', source: '1', target: '2', animated: true, style: { stroke: '#8B5CF6' } },
  { id: 'e2-3', source: '2', target: '3', animated: true, style: { stroke: '#3B82F6' } },
];

export default function StudioPage() {
  const [nodes, setNodes, onNodesChange] = useNodesState(initialNodes);
  const [edges, setEdges, onEdgesChange] = useEdgesState(initialEdges);

  const onConnect = useCallback((params: Connection | Edge) => setEdges((eds) => addEdge({ ...params, animated: true, style: { stroke: '#8B5CF6' } }, eds)), [setEdges]);

  return (
    <div className="flex h-screen bg-[#070B14] text-white">
      <Sidebar />

      {/* Node Palette */}
      <aside className="w-56 border-r border-white/10 bg-white/[0.02] p-4 flex flex-col gap-4">
        <h2 className="text-sm font-bold text-gray-300 uppercase tracking-wider">Nodes</h2>
        <p className="text-[11px] text-gray-500">Drag onto the canvas to build workflows.</p>
        
        <div className="mt-4 space-y-3">
          <div className="p-3 border border-purple-500/30 rounded-xl bg-purple-500/10 text-sm cursor-grab hover:bg-purple-500/20 transition-colors">
            ▶️ Trigger
          </div>
          <div className="p-3 border border-blue-500/30 rounded-xl bg-blue-500/10 text-sm cursor-grab hover:bg-blue-500/20 transition-colors">
            🤖 AI Agent
          </div>
          <div className="p-3 border border-emerald-500/30 rounded-xl bg-emerald-500/10 text-sm cursor-grab hover:bg-emerald-500/20 transition-colors">
            🔧 MCP Tool
          </div>
        </div>
      </aside>

      {/* Canvas */}
      <main className="flex-1 relative">
        <ReactFlow
          nodes={nodes}
          edges={edges}
          onNodesChange={onNodesChange}
          onEdgesChange={onEdgesChange}
          onConnect={onConnect}
          nodeTypes={nodeTypes}
          fitView
          className="bg-[#070B14]"
        >
          <Background color="#ffffff" variant={BackgroundVariant.Dots} gap={16} size={1} className="opacity-10" />
          <Controls className="bg-white/10 border-white/20 fill-white text-white" />
        </ReactFlow>
        
        {/* Run Button */}
        <div className="absolute top-4 right-4 z-10">
          <button className="bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-500 hover:to-indigo-500 px-6 py-2 rounded-full font-semibold shadow-lg shadow-blue-500/20 transition-all active:scale-95">
            Run Workflow
          </button>
        </div>
      </main>
    </div>
  );
}
