import AuthCard from "@/components/auth/auth-card";


export default function VerifyEmail(){

return(

<main className="
min-h-screen
flex
items-center
justify-center
px-6
">


<AuthCard title="Verify Email">


<div className="
space-y-6
text-center
">


<p className="
text-gray-400
">

Enter the 6 digit code sent
to your email.

</p>



<div className="
flex
justify-center
gap-3
">


{
[1,2,3,4,5,6].map((item)=>(

<input

key={item}

maxLength={1}

className="
w-12
h-14
rounded-xl
bg-white/5
border
border-white/10
text-center
text-xl
outline-none
focus:border-purple-500
"

/>

))

}


</div>




<button className="
w-full
py-4
rounded-2xl
bg-gradient-to-r
from-blue-500
to-purple-600
font-semibold
">

Verify Account

</button>




<p className="
text-sm
text-gray-400
">

Didn't receive code?

<span className="
text-purple-400
ml-2
cursor-pointer
">

Resend

</span>

</p>



</div>


</AuthCard>


</main>

)

}
