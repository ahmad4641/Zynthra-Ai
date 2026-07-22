import AgentCard from "./agent-card";


const agents=[

{
name:"Research Agent",
description:"Find information and create reports",
icon:"🔍"
},

{
name:"Coding Agent",
description:"Build, debug and explain code",
icon:"💻"
},

{
name:"Marketing Agent",
description:"Create campaigns and strategies",
icon:"📢"
},

{
name:"Business Agent",
description:"Analyze business decisions",
icon:"📈"
},

{
name:"Teacher Agent",
description:"Explain topics and teach concepts",
icon:"🎓"
},

{
name:"Travel Agent",
description:"Plan trips and itineraries",
icon:"✈️"
}

];



export default function AgentsGrid(){

return(

<div className="
grid
md:grid-cols-3
gap-6
">


{
agents.map(agent=>(

<AgentCard

key={agent.name}

{...agent}

/>

))
}


</div>

)

}
