"use client";

import { useEffect } from "react";
import { useRouter } from "next/navigation";
import Sidebar from "@/components/dashboard/sidebar";
import Topbar from "@/components/dashboard/topbar";
import UsageCard from "@/components/dashboard/usage-card";
import QuickActions from "@/components/dashboard/quick-actions";
import RecentProjects from "@/components/dashboard/recent-projects";
import RecentChats from "@/components/dashboard/recent-chats";


export default function Dashboard(){

const router = useRouter();

useEffect(()=>{
  const token = localStorage.getItem("token");
  if(!token) router.push("/login");
}, []);

return(

<div className="
flex
min-h-screen
">


<Sidebar/>


<div className="
flex-1
">


<Topbar/>


<main className="
p-6
space-y-10
">


<div>

<h1 className="
text-4xl
font-bold
">

Welcome Ahmad 👋

</h1>


<p className="
text-gray-400
mt-2
">

Your AI workspace is ready.

</p>

</div>



<div className="
grid
md:grid-cols-4
gap-5
">


<UsageCard
title="AI Requests"
value="12.5K"
description="This month"
/>


<UsageCard
title="Projects"
value="24"
description="Created"
/>


<UsageCard
title="Files"
value="156"
description="Uploaded"
/>


<UsageCard
title="Tokens"
value="850K"
description="Used"
/>


</div>



<QuickActions/>


<RecentProjects/>


<RecentChats/>


</main>


</div>


</div>

)

}
