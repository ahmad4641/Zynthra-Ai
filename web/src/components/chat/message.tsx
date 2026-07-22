import { useState } from "react";
import { ToolCallData } from "./chat-window";

interface Props{
  role:string;
  text:string;
  model?:string;
  tools?: ToolCallData[];
  onEdit?: (newText: string) => void;
}

export default function Message({
  role,
  text,
  model,
  tools,
  onEdit
}:Props){

  const [isEditing, setIsEditing] = useState(false);
  const [editText, setEditText] = useState(text);

  return(
    <div className={`
      p-5
      rounded-2xl
      max-w-3xl
      group
      ${role==="user"
        ? "ml-auto bg-gradient-to-br from-blue-600 to-indigo-700 shadow-lg shadow-blue-500/20"
        : "bg-white/5 border border-white/10 backdrop-blur-sm"
      }
    `}>
      <div className="flex justify-between items-start mb-3">
        <p className="text-sm font-medium opacity-80 flex items-center gap-2">
          {role}
          {role !== "user" && model && (
            <span className="text-[10px] uppercase tracking-wider bg-white/10 px-2 py-0.5 rounded-full text-gray-400 border border-white/5">
              {model}
            </span>
          )}
        </p>
        
        {role === "user" && onEdit && !isEditing && (
          <button 
            onClick={() => setIsEditing(true)}
            className="opacity-0 group-hover:opacity-100 transition-opacity text-xs bg-white/20 hover:bg-white/30 px-3 py-1 rounded-full shadow-sm"
          >
            Edit
          </button>
        )}
      </div>

      {isEditing ? (
        <div className="mt-2">
          <textarea 
            value={editText}
            onChange={(e) => setEditText(e.target.value)}
            className="w-full bg-black/30 border border-white/20 rounded-xl p-3 text-sm outline-none resize-none focus:border-blue-500/50 transition-colors"
            rows={3}
          />
          <div className="flex justify-end gap-2 mt-3">
            <button onClick={() => {setIsEditing(false); setEditText(text);}} className="text-xs px-4 py-2 rounded-full hover:bg-white/10 transition-colors">Cancel</button>
            <button onClick={() => {setIsEditing(false); onEdit(editText);}} className="text-xs px-4 py-2 rounded-full bg-white/20 hover:bg-white/30 transition-colors">Save & Submit</button>
          </div>
        </div>
      ) : (
        <div className="space-y-4">
          {tools && tools.length > 0 && (
            <div className="flex flex-col gap-2 mb-3">
              {tools.map((t, idx) => (
                <div key={idx} className="bg-black/40 border border-white/10 rounded-xl p-3 text-xs font-mono text-gray-300">
                  <div className="flex items-center gap-2 mb-1">
                    <div className="w-2 h-2 rounded-full bg-amber-500 animate-pulse" />
                    <span className="text-amber-400 font-semibold">{t.name}</span>
                  </div>
                  <div className="opacity-70 truncate">
                    Args: {t.arguments}
                  </div>
                  {t.result && (
                    <div className="mt-2 pt-2 border-t border-white/5 text-green-400 opacity-90 max-h-24 overflow-y-auto">
                      Result: {t.result}
                    </div>
                  )}
                </div>
              ))}
            </div>
          )}
          <p className="leading-relaxed text-[15px] whitespace-pre-wrap">{text}</p>
        </div>
      )}
    </div>
  )
}
