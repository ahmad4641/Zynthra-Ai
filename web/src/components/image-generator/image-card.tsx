interface Props{

title:string;
model:string;

}


export default function ImageCard({
title,
model
}:Props){

return(

<div className="
rounded-3xl
overflow-hidden
bg-white/5
border
border-white/10
group
">


<div className="
h-64
bg-gradient-to-br
from-blue-500/30
to-purple-600/30
flex
items-center
justify-center
text-6xl
">

🖼️

</div>



<div className="
p-5
space-y-3
">


<h3 className="
font-semibold
">

{title}

</h3>



<p className="
text-sm
text-gray-400
">

Model: {model}

</p>



<div className="
flex
gap-2
pt-3
">


<button className="
px-4
py-2
rounded-xl
bg-white/5
border
border-white/10
text-sm
">

Download

</button>



<button className="
px-4
py-2
rounded-xl
bg-purple-500/20
text-sm
">

Share

</button>


</div>


</div>


</div>

)

}
