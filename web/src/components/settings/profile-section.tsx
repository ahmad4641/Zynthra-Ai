export default function ProfileSection(){

return(

<div className="
p-6
rounded-3xl
bg-white/5
border
border-white/10
space-y-5
">


<div className="
flex
items-center
gap-5
">


<div className="
w-20
h-20
rounded-full
bg-gradient-to-br
from-blue-500
to-purple-600
flex
items-center
justify-center
text-2xl
font-bold
">

A

</div>


<button className="
px-5
py-2
rounded-xl
bg-white/5
border
border-white/10
">

Change Photo

</button>


</div>



<input

defaultValue="Muhammad Ahmad Shahzad"

className="
w-full
px-5
py-4
rounded-2xl
bg-white/5
border
border-white/10
outline-none
"

/>


<input

defaultValue="ahmadshahzad4641@gmail.com"

className="
w-full
px-5
py-4
rounded-2xl
bg-white/5
border
border-white/10
outline-none
"

/>


<button className="
px-6
py-3
rounded-xl
bg-gradient-to-r
from-blue-500
to-purple-600
font-semibold
">

Save Changes

</button>


</div>

)

}
