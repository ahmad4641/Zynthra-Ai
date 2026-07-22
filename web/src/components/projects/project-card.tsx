interface Props{
name:string;
type:string;
updated:string;
}


export default function ProjectCard({
name,
type,
updated
}:Props){

return(

<div className="
p-6
rounded-3xl
bg-white/5
border
border-white/10
hover:bg-white/10
hover:-translate-y-1
transition
cursor-pointer
">


<div className="
w-12
h-12
rounded-xl
bg-gradient-to-br
from-blue-500
to-purple-600
flex
items-center
justify-center
font-bold
mb-5
">

{name[0]}

</div>


<h3 className="
text-xl
font-semibold
">

{name}

</h3>


<p className="
text-gray-400
text-sm
mt-2
">

{type}

</p>


<p className="
text-gray-500
text-xs
mt-4
">

Updated {updated}

</p>


</div>

)

}
