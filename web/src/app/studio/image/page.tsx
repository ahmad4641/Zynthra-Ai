import PromptBox from "@/components/image-generator/prompt-box";
import StyleSelector from "@/components/image-generator/style-selector";
import RatioSelector from "@/components/image-generator/ratio-selector";
import GenerateButton from "@/components/image-generator/generate-button";
import Gallery from "@/components/image-generator/gallery";


export default function ImageGenerator(){

return(

<main className="
min-h-screen
bg-[#070B14]
p-8
">


<h1 className="
text-5xl
font-bold
">

AI Image Generator

</h1>


<p className="
text-gray-400
mt-3
mb-10
">

Create stunning visuals with Zynthra AI.

</p>



<div className="
max-w-4xl
space-y-6
">


<PromptBox/>


<div className="
flex
gap-5
">

<StyleSelector/>

<RatioSelector/>

</div>


<GenerateButton/>


</div>


<div className="mt-16">

<Gallery/>

</div>


</main>

)

}
