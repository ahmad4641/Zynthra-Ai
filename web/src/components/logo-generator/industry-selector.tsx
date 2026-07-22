const industries=[
"Technology",
"Restaurant",
"Fashion",
"Finance",
"Education",
"Healthcare"
];


export default function IndustrySelector(){

return(

<select

className="
w-full
px-5
py-4
rounded-2xl
bg-white/5
border
border-white/10
"

>


{
industries.map(item=>(

<option key={item}>

{item}

</option>

))
}


</select>

)

}
