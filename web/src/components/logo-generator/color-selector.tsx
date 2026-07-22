const colors=[
"Blue",
"Purple",
"Black",
"Gold",
"Green"
];


export default function ColorSelector(){

return(

<div className="
flex
gap-3
">


{
colors.map(color=>(

<button

key={color}

className="
px-4
py-2
rounded-xl
bg-white/5
border
border-white/10
"

>

{color}

</button>

))
}


</div>

)

}
