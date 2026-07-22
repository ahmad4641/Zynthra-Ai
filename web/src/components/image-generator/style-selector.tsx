const styles=[
"Realistic",
"Anime",
"Cyberpunk",
"3D Render",
"Minimal",
"Luxury"
];


export default function StyleSelector(){

return(

<select

className="
bg-white/5
border
border-white/10
rounded-xl
px-5
py-3
"

>


{
styles.map(style=>(

<option key={style}>

{style}

</option>

))
}


</select>

)

}
