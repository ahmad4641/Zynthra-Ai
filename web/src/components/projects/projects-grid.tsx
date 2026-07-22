import ProjectCard from "./project-card";


const projects=[

{
name:"Zynthra Website",
type:"Next.js Web App",
updated:"2h ago"
},

{
name:"Flutter ERP",
type:"Mobile App",
updated:"1d ago"
},

{
name:"MindErase Research",
type:"Academic Paper",
updated:"3d ago"
},

{
name:"Al-Rehman Branding",
type:"Design System",
updated:"5d ago"
}

];



export default function ProjectsGrid(){

return(

<div className="
grid
md:grid-cols-3
gap-6
">


{
projects.map(project=>(

<ProjectCard

key={project.name}

{...project}

/>

))
}


</div>

)

}
