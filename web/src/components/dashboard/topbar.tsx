export default function Topbar(){

return(

<header className="
h-20
border-b
border-white/10
flex
items-center
justify-between
px-6
backdrop-blur-xl
">


<input

placeholder="Search..."

className="
bg-white/5
border
border-white/10
rounded-xl
px-5
py-3
outline-none
"

/>



<div className="
flex
items-center
gap-4
">


<button className="
px-4
py-2
rounded-xl
bg-white/5
border
border-white/10
">

GPT-5

</button>



<div className="
w-10
h-10
rounded-full
bg-gradient-to-br
from-blue-500
to-purple-600
flex
items-center
justify-center
font-bold
">

A

</div>


</div>


</header>

)

}
