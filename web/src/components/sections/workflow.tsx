const steps = [
  {
    number:"01",
    title:"User Request",
    description:"Ask anything. Write, code, research or create."
  },
  {
    number:"02",
    title:"AI Router",
    description:"Zynthra analyzes your request and selects the best model."
  },
  {
    number:"03",
    title:"Best AI Model",
    description:"GPT, Claude, Gemini or open models handle your task."
  },
  {
    number:"04",
    title:"Smart Response",
    description:"Receive accurate, optimized AI answers instantly."
  }
];


export default function Workflow(){

return(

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

How Zynthra AI
<br/>

<span className="
bg-gradient-to-r
from-blue-400
to-purple-500
bg-clip-text
text-transparent
">

Thinks

</span>

</h2>


<p className="
mt-5
text-gray-400
">

One intelligent router.
Multiple powerful AI models.

</p>

</div>



<div className="
grid
md:grid-cols-4
gap-6
">


{
steps.map((step,index)=>(


<div
key={step.number}
className="
relative
p-8
rounded-3xl
bg-white/5
border
border-white/10
backdrop-blur-xl
hover:-translate-y-2
transition
"
>


<div className="
text-5xl
font-bold
text-white/20
">

{step.number}

</div>



<h3 className="
mt-5
text-xl
font-semibold
">

{step.title}

</h3>



<p className="
mt-3
text-gray-400
text-sm
">

{step.description}

</p>



{
index !== steps.length-1 &&

<div className="
hidden
md:block
absolute
right-[-20px]
top-1/2
text-2xl
text-purple-400
">

→

</div>

}



</div>


))

}


</div>


</section>

)

}
