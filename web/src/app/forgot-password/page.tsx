import AuthCard from "@/components/auth/auth-card";
import InputField from "@/components/auth/input-field";


export default function ForgotPassword(){

return(

<main className="
min-h-screen
flex
items-center
justify-center
px-6
relative
overflow-hidden
">


<div className="
absolute
w-[500px]
h-[500px]
bg-purple-600/30
blur-[120px]
rounded-full
"/>



<AuthCard title="Reset Password">


<div className="
space-y-6
">


<p className="
text-center
text-gray-400
text-sm
">

Enter your email and we will send
a password reset link.

</p>



<InputField
label="Email"
placeholder="Enter your email"
/>



<button className="
w-full
py-4
rounded-2xl
bg-gradient-to-r
from-blue-500
to-purple-600
font-semibold
">

Send Reset Link

</button>



<p className="
text-center
text-sm
text-purple-400
cursor-pointer
">

Back to Login

</p>



</div>


</AuthCard>


</main>

)

}
