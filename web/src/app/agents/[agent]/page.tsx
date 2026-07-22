import AgentProfile from "@/components/agent-workspace/agent-profile";
import ToolsPanel from "@/components/agent-workspace/tools-panel";
import MemoryPanel from "@/components/agent-workspace/memory-panel";
import AgentChat from "@/components/agent-workspace/agent-chat";


export default function AgentWorkspace(){

return(

<main className="
min-h-screen
bg-[#070B14]
p-8
">


<h1 className="
text-4xl
font-bold
mb-8
">

Agent Workspace

</h1>



<div className="
grid
lg:grid-cols-3
gap-6
">


<div className="space-y-6">

<AgentProfile/>

<ToolsPanel/>

<MemoryPanel/>

</div>



<div className="
lg:col-span-2
">

<AgentChat/>

</div>


</div>


</main>

)

}
