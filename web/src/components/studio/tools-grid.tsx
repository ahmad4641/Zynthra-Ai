import ToolCard from "./tool-card";


const tools=[

{
title:"Image Generator",
description:"Create stunning AI images",
icon:"🎨"
},

{
title:"Video Generator",
description:"Generate AI videos",
icon:"🎬"
},

{
title:"Logo Generator",
description:"Create brand logos",
icon:"✨"
},

{
title:"Website Builder",
description:"Build websites using AI",
icon:"🌐"
},

{
title:"Presentation AI",
description:"Create presentations",
icon:"📊"
},

{
title:"Resume Builder",
description:"Build professional CV",
icon:"📄"
}

];



export default function ToolsGrid(){

return(

<div className="
grid
md:grid-cols-3
gap-6
">


{
tools.map(tool=>(

<ToolCard
key={tool.title}
{...tool}
/>

))
}


</div>

)

}
