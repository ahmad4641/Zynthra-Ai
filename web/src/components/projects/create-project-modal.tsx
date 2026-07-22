export default function CreateProjectModal(){

return(

<div className="
p-8
rounded-3xl
bg-white/5
border
border-white/10
backdrop-blur-xl
max-w-md
">


<h2 className="
text-2xl
font-bold
">

New Project

</h2>


<input

placeholder="Project name"

className="
w-full
mt-6
px-5
py-4
rounded-2xl
bg-white/5
border
border-white/10
outline-none
"

/>


<textarea

placeholder="Description"

className="
w-full
mt-4
h-28
px-5
py-4
rounded-2xl
bg-white/5
border
border-white/10
outline-none
resize-none
"

/>


<button className="
w-full
mt-6
py-4
rounded-2xl
bg-gradient-to-r
from-blue-500
to-purple-600
font-semibold
">

Create Project

</button>


</div>

)

}
