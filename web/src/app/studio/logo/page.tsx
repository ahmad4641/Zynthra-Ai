import BrandInput from "@/components/logo-generator/brand-input";
import IndustrySelector from "@/components/logo-generator/industry-selector";
import LogoStyle from "@/components/logo-generator/logo-style";
import ColorSelector from "@/components/logo-generator/color-selector";
import LogoCard from "@/components/logo-generator/logo-card";


export default function LogoGenerator(){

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

AI Logo Generator

</h1>



<p className="
text-gray-400
mt-3
mb-10
">

Create professional brand identities with AI.

</p>



<div className="
max-w-5xl
space-y-6
">


<BrandInput/>

<IndustrySelector/>

<LogoStyle/>

<ColorSelector/>



<button className="
w-full
py-4
rounded-2xl
bg-gradient-to-r
from-blue-500
to-purple-600
font-semibold
">

✨ Generate Logo

</button>



<LogoCard/>


</div>


</main>

)

}
