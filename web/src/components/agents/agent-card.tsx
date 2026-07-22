interface Props{

name:string;
description:string;
icon:string;

}


export default function AgentCard({
name,
description,
icon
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
text-5xl
mb-5
">

{icon}

</div>



<h3 className="
text-xl
font-semibold
">

{name}

</h3>



<p className="
text-gray-400
mt-2
text-sm
">

{description}

</p>



<button className="
mt-5
px-5
py-2
rounded-xl
bg-purple-500/20
">

Launch Agent

</button>


</div>

)

}
