"use client";

import { useState } from "react";
import ModelSelector from "./model-selector";
import Message from "./message";
import { streamMessage } from "@/lib/api";

export interface ToolCallData {
  name: string;
  arguments: string;
  result?: string;
}

export interface ChatMessage {
  role: string;
  text: string;
  model?: string;
  tools?: ToolCallData[];
}

export default function ChatWindow(){

  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [input, setInput] = useState("");
  const [chatId, setChatId] = useState<string | undefined>();
  const [loading, setLoading] = useState(false);
  const [selectedModel, setSelectedModel] = useState("auto");

  async function handleSend(overrideText?: string){
    const userText = overrideText || input.trim();
    if(!userText) return;

    if (!overrideText) {
      setMessages(prev => [...prev, { role: "user", text: userText }]);
      setInput("");
    }
    
    setLoading(true);
    
    // Add a placeholder message for the assistant
    setMessages(prev => [...prev, { role: "Zynthra AI", text: "", tools: [], model: selectedModel }]);

    try {
      await streamMessage({ message: userText, chat_id: chatId, model: selectedModel }, (event) => {
        setMessages(prev => {
          const newMessages = [...prev];
          const lastMsg = newMessages[newMessages.length - 1];

          if (event.type === "content_delta") {
            lastMsg.text += event.data;
          } else if (event.type === "tool_call") {
            if (!lastMsg.tools) lastMsg.tools = [];
            lastMsg.tools.push({ name: event.name, arguments: event.arguments });
          } else if (event.type === "tool_result") {
            if (lastMsg.tools) {
              const tool = lastMsg.tools.find(t => t.name === event.name);
              if (tool) tool.result = event.result;
            }
          }
          return newMessages;
        });
      });
    } catch(err) {
      setMessages(prev => {
        const newMessages = [...prev];
        const lastMsg = newMessages[newMessages.length - 1];
        lastMsg.text += "\n\n[Error: Connection interrupted]";
        return newMessages;
      });
    } finally {
      setLoading(false);
    }
  }

  async function handleEdit(index: number, newText: string) {
    // Truncate messages up to the edited one, then resend
    setMessages(prev => {
      const newMessages = prev.slice(0, index);
      newMessages.push({ role: "user", text: newText });
      return newMessages;
    });
    await handleSend(newText);
  }

  return(
    <section className="flex-1 flex flex-col h-screen">
      <header className="h-20 border-b border-white/10 flex items-center justify-between px-6 bg-white/5 backdrop-blur-md">
        <h1 className="font-semibold text-lg bg-clip-text text-transparent bg-gradient-to-r from-blue-400 to-purple-500">Zynthra AI Workspace</h1>
        <ModelSelector value={selectedModel} onChange={setSelectedModel} />
      </header>

      <div className="flex-1 overflow-y-auto p-6 space-y-6">
        {messages.map((m, i)=>(
          <Message 
            key={i} 
            role={m.role} 
            text={m.text} 
            model={m.model} 
            tools={m.tools}
            onEdit={m.role === "user" ? (newText) => handleEdit(i, newText) : undefined}
          />
        ))}

        {loading && messages.length > 0 && !messages[messages.length-1].text && (!messages[messages.length-1].tools || messages[messages.length-1].tools.length === 0) && (
          <div className="flex items-center gap-2 p-5 rounded-2xl bg-white/5 border border-white/10 w-fit text-gray-400">
            <span className="w-2 h-2 rounded-full bg-blue-500 animate-pulse"></span>
            <span className="w-2 h-2 rounded-full bg-purple-500 animate-pulse delay-75"></span>
            <span className="w-2 h-2 rounded-full bg-pink-500 animate-pulse delay-150"></span>
          </div>
        )}
      </div>

      <div className="p-5 border-t border-white/10 bg-[#070B14]">
        <div className="flex items-center gap-3 bg-white/5 border border-white/10 rounded-3xl px-6 py-4 shadow-xl shadow-blue-500/5 focus-within:border-blue-500/50 transition-colors">
          <input
            value={input}
            onChange={(e)=>setInput(e.target.value)}
            onKeyDown={(e)=>{ if(e.key==="Enter") handleSend(); }}
            placeholder="Ask anything or use an agent..."
            className="flex-1 bg-transparent outline-none placeholder:text-gray-600"
          />
          <button
            onClick={() => handleSend()}
            disabled={loading}
            className="w-10 h-10 rounded-full bg-gradient-to-r from-blue-500 to-purple-600 flex items-center justify-center hover:scale-105 transition-transform disabled:opacity-50"
          >
            ➤
          </button>
        </div>
      </div>
    </section>
  )
}
