"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import AuthCard from "@/components/auth/auth-card";
import InputField from "@/components/auth/input-field";
import SocialLogin from "@/components/auth/social-login";
import { loginUser } from "@/lib/api";


export default function Login(){

const router = useRouter();
const [email, setEmail] = useState("");
const [password, setPassword] = useState("");
const [error, setError] = useState("");

async function handleLogin(){
  try{
    const data = await loginUser({ email, password });
    localStorage.setItem("token", data.access_token);
    router.push("/dashboard");
  }catch(err){
    setError("Invalid email or password");
  }
}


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


<AuthCard title="Welcome Back">

<div className="space-y-5">

<SocialLogin/>

<div className="
flex
items-center
gap-4
text-gray-500
text-sm
">

<div className="h-px bg-white/10 flex-1"/>
OR
<div className="h-px bg-white/10 flex-1"/>

</div>

<input
placeholder="Enter your email"
value={email}
onChange={(e)=>setEmail(e.target.value)}
className="
w-full
px-5
py-4
rounded-2xl
bg-white/5
border
border-white/10
outline-none
focus:border-purple-500
"
/>

<input
type="password"
placeholder="Enter password"
value={password}
onChange={(e)=>setPassword(e.target.value)}
className="
w-full
px-5
py-4
rounded-2xl
bg-white/5
border
border-white/10
outline-none
focus:border-purple-500
"
/>

{
error &&
<p className="text-red-400 text-sm">{error}</p>
}

<button
onClick={handleLogin}
className="
w-full
py-4
rounded-2xl
bg-gradient-to-r
from-blue-500
to-purple-600
font-semibold
mt-4
">

Login

</button>

<p className="text-center text-gray-400 text-sm mt-6">

Don't have an account?

<span
onClick={()=>router.push("/register")}
className="text-purple-400 ml-2 cursor-pointer">

Create Account

</span>

</p>

</div>

</AuthCard>

</main>

)

}
