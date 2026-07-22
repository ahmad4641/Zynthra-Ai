const ratios=[
"1:1",
"16:9",
"9:16",
"4:3"
];


export default function RatioSelector(){

return(

<div className="
flex
gap-3
">


{
ratios.map(ratio=>(

<button

key={ratio}

className="
px-4
py-2
rounded-xl
bg-white/5
border
border-white/10
hover:bg-purple-500/20
"

>

{ratio}

</button>

))
}


</div>

)

}
