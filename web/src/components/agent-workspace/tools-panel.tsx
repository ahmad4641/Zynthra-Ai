const tools=[
"Code Editor",
"Terminal",
"GitHub",
"File Reader",
"Browser"
];


export default function ToolsPanel(){

return(

<div className="
p-6
rounded-3xl
bg-white/5
border
border-white/10
">


<h3 className="
font-semibold
mb-4
">

Tools Access

</h3>


{

tools.map(tool=>(

<div
key={tool}
className="
py-3
border-b
border-white/10
text-gray-300
">

✓ {tool}

</div>

))

}


</div>

)

}
