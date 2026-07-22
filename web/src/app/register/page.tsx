import AuthCard from "@/components/auth/auth-card";
import InputField from "@/components/auth/input-field";
import SocialLogin from "@/components/auth/social-login";


export default function Register(){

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
bg-blue-600/30
blur-[120px]
rounded-full
">

</div>



<AuthCard title="Create Account">


<div className="
space-y-5
">


<SocialLogin/>



<div className="
flex
items-center
gap-4
text-gray-500
text-sm
">


<div className="
h-px
bg-white/10
flex-1
"/>

OR

<div className="
h-px
bg-white/10
flex-1
"/>


</div>




<InputField
label="Full Name"
placeholder="Muhammad Ahmad Shahzad"
/>



<InputField
label="Email"
placeholder="Enter your email"
/>



<InputField
label="Password"
placeholder="Create password"
type="password"
/>



<InputField
label="Confirm Password"
placeholder="Repeat password"
type="password"
/>




<label className="
flex
gap-3
items-center
text-sm
text-gray-400
">


<input type="checkbox"/>


I agree to Terms & Privacy Policy


</label>




<button className="
w-full
py-4
rounded-2xl
bg-gradient-to-r
from-blue-500
to-purple-600
font-semibold
">

Create Account

</button>




<p className="
text-center
text-gray-400
text-sm
mt-6
">


Already have an account?


<span className="
text-purple-400
ml-2
cursor-pointer
">

Login

</span>


</p>




</div>


</AuthCard>


</main>

)

}
