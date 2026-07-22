import Logo from "../ui/logo";


export default function Navbar(){

return(

<nav className="
fixed
top-0
left-0
right-0
z-50
backdrop-blur-xl
border-b
border-white/10
">

<div className="
max-w-7xl
mx-auto
px-6
py-4
flex
justify-between
items-center
">


<Logo/>


<div className="
hidden
md:flex
gap-8
text-gray-300
">

<span>Features</span>
<span>Models</span>
<span>Pricing</span>
<span>Blog</span>


</div>


<button
className="
px-6
py-3
rounded-full
bg-gradient-to-r
from-blue-500
to-purple-600
font-semibold
"
>
Get Started
</button>


</div>


</nav>

)

}
