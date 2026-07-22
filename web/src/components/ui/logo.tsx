export default function Logo(){
	return (
		<div className="flex items-center gap-3">
			<img
				src="/zynthra-logo.svg"
				alt="Zynthra"
				width={48}
				height={48}
				className="w-12 h-12"
			/>

			<span className="text-xl font-bold tracking-wide">Zynthra AI</span>
		</div>
	)

}
