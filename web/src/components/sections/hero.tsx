import { Sparkles } from "lucide-react";


export default function Hero(){

return (

<section className="
relative
min-h-screen
flex
items-center
justify-center
overflow-hidden
px-6
">


<div className="
absolute
w-[500px]
h-[500px]
bg-purple-600/30
blur-[120px]
rounded-full
">

</div>



<div className="
relative
text-center
max-w-5xl
">


<div className="
inline-flex
items-center
gap-2
px-4
py-2
rounded-full
bg-white/5
border
border-white/10
text-sm
">

<Sparkles size={16}/>

The Future Of AI Workspace

</div>



<h1 className="
mt-8
text-5xl
md:text-7xl
font-bold
leading-tight
">

One Platform.
<br/>

<span className="
bg-gradient-to-r
from-blue-400
via-purple-500
to-cyan-400
bg-clip-text
text-transparent
">

Every AI Model.

</span>


</h1>



<p className="
mt-6
text-gray-400
text-lg
max-w-3xl
mx-auto
">

Access GPT, Claude, Gemini,
DeepSeek and open-source AI models
from one intelligent workspace.

</p>




<div className="
mt-10
flex
justify-center
gap-4
">


<button className="
px-8
py-4
rounded-full
bg-gradient-to-r
from-blue-500
to-purple-600
font-semibold
">

Start Free

</button>



<button className="
px-8
py-4
rounded-full
border
border-white/20
">

Watch Demo

</button>


</div>




<div className="
mt-16
grid
grid-cols-2
md:grid-cols-4
gap-4
">


{
[
"GPT-5",
"Claude",
"Gemini",
"DeepSeek"
].map((item)=>(

<div
key={item}
className="
p-5
rounded-2xl
bg-white/5
border
border-white/10
backdrop-blur-xl
hover:scale-105
transition
"
>

{item}

</div>

))
}


</div>


</div>


</section>

)

}
