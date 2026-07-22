import ImageCard from "./image-card";


const images=[

{
title:"Futuristic AI City",
model:"Zynthra Vision"
},

{
title:"Luxury Brand Logo",
model:"DALL-E"
},

{
title:"Cyberpunk Character",
model:"Stable Diffusion"
},

{
title:"Modern Workspace",
model:"Flux AI"
}

];



export default function Gallery(){

return(

<section>


<h2 className="
text-2xl
font-semibold
mb-6
">

Generated Images

</h2>



<div className="
grid
md:grid-cols-2
lg:grid-cols-4
gap-6
">


{
images.map(image=>(

<ImageCard

key={image.title}

{...image}

/>

))
}


</div>


</section>

)

}
