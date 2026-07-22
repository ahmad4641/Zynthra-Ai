const files=[
"architecture.md",
"design-system.md",
"landing-page.tsx",
"database-schema.sql"
];


export default function FilesPanel(){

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

Files

</h3>


<div className="space-y-3">


{
files.map(file=>(

<div

key={file}

className="
flex
justify-between
items-center
px-4
py-3
rounded-xl
bg-white/5
hover:bg-white/10
cursor-pointer
"

>


<span>📄 {file}</span>


<span className="
text-gray-500
text-xs
">

2h ago

</span>


</div>

))
}


</div>


</div>

)

}
