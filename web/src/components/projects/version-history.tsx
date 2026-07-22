const versions=[
{ label:"v1.3 — Landing page polish", time:"2h ago" },
{ label:"v1.2 — Added auth flow", time:"1d ago" },
{ label:"v1.1 — Initial dashboard", time:"3d ago" },
{ label:"v1.0 — Project created", time:"5d ago" }
];


export default function VersionHistory(){

return(

<div className="
p-6
rounded-3xl
bg-white/5
border
border-white/10
">


<h3 className="
font-semibold
mb-5
">

Version History

</h3>


<div className="
relative
pl-5
space-y-6
border-l
border-white/10
">


{
versions.map(v=>(

<div key={v.label} className="relative">


<div className="
absolute
-left-[26px]
top-1
w-3
h-3
rounded-full
bg-purple-500
"/>


<p className="text-sm">{v.label}</p>


<p className="
text-gray-500
text-xs
mt-1
">

{v.time}

</p>


</div>

))
}


</div>


</div>

)

}
