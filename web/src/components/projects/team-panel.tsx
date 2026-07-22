const members=[
{ name:"Ahmad", role:"Owner" },
{ name:"Sara", role:"Editor" },
{ name:"Bilal", role:"Viewer" }
];


export default function TeamPanel(){

return(

<div className="
p-6
rounded-3xl
bg-white/5
border
border-white/10
">


<div className="
flex
justify-between
items-center
mb-5
">

<h3 className="font-semibold">

Team

</h3>


<button className="
text-sm
px-3
py-1
rounded-lg
bg-purple-500/20
">

+ Invite

</button>

</div>



<div className="space-y-3">


{
members.map(member=>(

<div

key={member.name}

className="
flex
justify-between
items-center
px-4
py-3
rounded-xl
bg-white/5
"

>


<div className="
flex
items-center
gap-3
">


<div className="
w-9
h-9
rounded-full
bg-gradient-to-br
from-blue-500
to-purple-600
flex
items-center
justify-center
text-sm
font-bold
">

{member.name[0]}

</div>


<span>{member.name}</span>


</div>



<span className="
text-gray-400
text-sm
">

{member.role}

</span>


</div>

))
}


</div>


</div>

)

}
