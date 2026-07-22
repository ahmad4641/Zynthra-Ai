const styles=[
"Minimal",
"Luxury",
"Modern",
"3D",
"Futuristic",
"Gaming"
];


export default function LogoStyle(){

return(

<div className="
flex
flex-wrap
gap-3
">


{
styles.map(style=>(

<button

key={style}

className="
px-5
py-3
rounded-xl
bg-white/5
border
border-white/10
hover:bg-purple-500/20
"

>

{style}

</button>

))
}


</div>

)

}
