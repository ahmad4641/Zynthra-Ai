const projects=[
"Zynthra Website",
"Flutter ERP App",
"AI Assistant",
"Portfolio"
];


export default function RecentProjects(){

return(

<div>

<h2 className="
text-xl
font-semibold
mb-5
">

Recent Projects

</h2>


<div className="
grid
md:grid-cols-2
gap-4
">


{
projects.map(project=>(

<div
key={project}
className="
p-5
rounded-2xl
bg-white/5
border
border-white/10
"
>

{project}

</div>

))
}


</div>


</div>

)

}
