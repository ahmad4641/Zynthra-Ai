const models = [
  { label: "Auto", value: "auto" },
  { label: "GPT-4o", value: "gpt-4o" },
  { label: "Claude Sonnet", value: "claude-sonnet" },
  { label: "Gemini Pro", value: "gemini-pro" },
  { label: "Llama 3.1", value: "llama-3.1-405b" },
  { label: "DeepSeek v3", value: "deepseek-v3" }
];

interface Props {
  value: string;
  onChange: (val: string) => void;
}

export default function ModelSelector({ value, onChange }: Props) {
  return (
    <select 
      value={value}
      onChange={(e) => onChange(e.target.value)}
      className="
        bg-white/5
        border
        border-white/10
        rounded-xl
        px-4
        py-2
        outline-none
      "
    >
      {models.map(model => (
        <option key={model.value} value={model.value} className="bg-[#070B14]">
          {model.label}
        </option>
      ))}
    </select>
  )
}
