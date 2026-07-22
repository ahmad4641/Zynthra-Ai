const options=[
{
name:"Duration",
values:["5 sec","10 sec","30 sec"]
},
{
name:"Resolution",
values:["720p","1080p","4K"]
}
];


export default function VideoControls(){

return(

<div className="
grid
md:grid-cols-2
gap-5
">


{
options.map(option=>(

<div key={option.name}>


<label className="
text-gray-400
text-sm
">

{option.name}

</label>


<select className="
w-full
mt-2
bg-white/5
border
border-white/10
rounded-xl
px-4
py-3
">


{
option.values.map(value=>(

<option key={value}>

{value}

</option>

))
}


</select>


</div>

))
}


</div>

)

}
