const actions=[
"Start AI Chat",
"Generate Image",
"Upload PDF",
"Create Project"
];


export default function QuickActions(){

return(

<div className="
grid
md:grid-cols-4
gap-4
">


{
actions.map(action=>(

<button
key={action}
className="
p-5
rounded-2xl
bg-white/5
border
border-white/10
hover:bg-white/10
transition
text-left
"
>

{action}

</button>

))
}


</div>

)

}
