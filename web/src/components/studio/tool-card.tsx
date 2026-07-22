interface Props{
title:string;
description:string;
icon:string;
}


export default function ToolCard({
title,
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
text-4xl
mb-5
">

{icon}

</div>



<h3 className="
text-xl
font-semibold
">

{title}

</h3>


<p className="
text-gray-400
mt-2
text-sm
">

{description}

</p>



</div>

)

}
