interface Props{

code:string;

}



export default function CodeBlock({
code
}:Props){

return(

<div className="
rounded-2xl
bg-black/40
border
border-white/10
overflow-hidden
">


<div className="
flex
justify-between
px-4
py-2
bg-white/5
text-sm
">

<span>
Code
</span>


<button>

Copy

</button>

</div>



<pre className="
p-5
overflow-x-auto
text-sm
text-gray-300
">

{code}

</pre>


</div>

)

}
