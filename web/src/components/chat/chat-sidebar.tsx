"use client";

import { useState } from "react";
import ChatSearch from "./chat-search";

const initialChats = [
  "Flutter App",
  "AI Website",
  "Python Assistant",
  "Marketing Plan"
];

export default function ChatSidebar() {
  const [search, setSearch] = useState("");
  
  const filteredChats = initialChats.filter(chat => 
    chat.toLowerCase().includes(search.toLowerCase())
  );

  return (
    <aside className="hidden md:flex w-72 border-r border-white/10 p-5 flex-col">
      <h2 className="text-xl font-bold mb-6">
        Zynthra AI
      </h2>

      <button className="bg-gradient-to-r from-blue-500 to-purple-600 py-3 rounded-xl mb-4 w-full text-center">
        + New Chat
      </button>

      <div className="mb-4">
        <ChatSearch value={search} onChange={setSearch} />
      </div>

      <div className="space-y-3 overflow-y-auto">
        {filteredChats.length > 0 ? (
          filteredChats.map(chat => (
            <div
              key={chat}
              className="p-3 rounded-xl bg-white/5 hover:bg-white/10 cursor-pointer"
            >
              {chat}
            </div>
          ))
        ) : (
          <div className="text-sm text-gray-500 text-center py-4">No chats found.</div>
        )}
      </div>
    </aside>
  );
}
