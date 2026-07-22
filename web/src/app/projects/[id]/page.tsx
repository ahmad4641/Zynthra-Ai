import FilesPanel from "@/components/projects/files-panel";
import TeamPanel from "@/components/projects/team-panel";
import VersionHistory from "@/components/projects/version-history";


export default function ProjectWorkspace(){

return(

<main className="
min-h-screen
bg-[#070B14]
p-8
">


<div className="
flex
justify-between
items-center
mb-10
">


<div>

<h1 className="
text-4xl
font-bold
">

Zynthra Website

</h1>


<p className="
text-gray-400
mt-2
">

Next.js Web App • Active

</p>


</div>



<button className="
px-6
py-3
rounded-xl
bg-gradient-to-r
from-blue-500
to-purple-600
font-semibold
">

Open Chat

</button>


</div>



<div className="
grid
lg:grid-cols-3
gap-6
">


<FilesPanel/>


<TeamPanel/>


<VersionHistory/>


</div>


</main>

)

}
