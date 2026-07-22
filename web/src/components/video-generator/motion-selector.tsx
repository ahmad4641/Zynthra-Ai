const motions=[
"Smooth",
"Cinematic",
"Dynamic",
"Realistic"
];


export default function MotionSelector(){

return(

<div className="
flex
gap-3
flex-wrap
">


{
motions.map(motion=>(

<button

key={motion}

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

{motion}

</button>

))
}


</div>

)

}
