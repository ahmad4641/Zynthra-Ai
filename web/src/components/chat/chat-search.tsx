interface Props {
  value: string;
  onChange: (val: string) => void;
}

export default function ChatSearch({ value, onChange }: Props){
  return(
    <input
      value={value}
      onChange={(e) => onChange(e.target.value)}
      placeholder="Search conversations..."
      className="
        w-full
        px-4
        py-3
        rounded-xl
        bg-white/5
        border
        border-white/10
        outline-none
      "
    />
  )
}
