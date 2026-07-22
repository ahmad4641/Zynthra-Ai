interface Props{
title:string;
value:string;
description:string;
}


export default function UsageCard({
title,
value,
description
}:Props){

return(

<div className="
p-6
rounded-3xl
bg-white/5
border
border-white/10
backdrop-blur-xl
hover:-translate-y-1
transition
">


<h3 className="
text-gray-400
text-sm
">

{title}

</h3>


<p className="
text-3xl
font-bold
mt-3
">

{value}

</p>


<p className="
text-gray-500
text-sm
mt-2
">

{description}

</p>


</div>

)

}
