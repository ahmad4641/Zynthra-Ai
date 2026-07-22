const models = [
  {
    name: "GPT",
    description: "Advanced reasoning, writing and general intelligence",
    color: "from-green-400 to-blue-500"
  },
  {
    name: "Claude",
    description: "Deep analysis, coding and long context tasks",
    color: "from-orange-400 to-red-500"
  },
  {
    name: "Gemini",
    description: "Multimodal AI for text, images and research",
    color: "from-blue-400 to-cyan-400"
  },
  {
    name: "DeepSeek",
    description: "Powerful coding and mathematical intelligence",
    color: "from-purple-400 to-pink-500"
  },
  {
    name: "Qwen",
    description: "Open source enterprise AI model",
    color: "from-indigo-400 to-purple-500"
  },
  {
    name: "Llama",
    description: "Open ecosystem AI models",
    color: "from-cyan-400 to-blue-500"
  }
];


export default function Models(){

return (

<section className="
py-24
px-6
max-w-7xl
mx-auto
">


<div className="
text-center
mb-16
">


<h2 className="
text-4xl
md:text-5xl
font-bold
">

Every Leading AI Model
<br/>

<span className="
bg-gradient-to-r
from-blue-400
to-purple-500
bg-clip-text
text-transparent
">

One Workspace

</span>

</h2>


<p className="
mt-5
text-gray-400
max-w-2xl
mx-auto
">

Switch between the world's best AI models
with intelligent routing.

</p>


</div>



<div className="
grid
md:grid-cols-3
gap-6
">


{
models.map((model)=>(


<div
key={model.name}
className="
group
relative
p-8
rounded-3xl
bg-white/5
border
border-white/10
backdrop-blur-xl
hover:-translate-y-2
transition-all
duration-300
overflow-hidden
">


<div className={`
absolute
inset-0
bg-gradient-to-br
${model.color}
opacity-0
group-hover:opacity-20
blur-xl
transition
`} />


<div className="
relative
">


<div className="
w-14
h-14
rounded-2xl
bg-white/10
flex
items-center
justify-center
text-xl
font-bold
mb-6
">

{model.name[0]}

</div>


<h3 className="
text-2xl
font-semibold
">

{model.name}

</h3>


<p className="
mt-3
text-gray-400
">

{model.description}

</p>


</div>


</div>


))

}


</div>


</section>

)

}
