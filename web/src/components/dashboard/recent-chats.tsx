const chats=[
"Create Flutter Application",
"Explain Python AI Model",
"Build SaaS Website",
"Analyze PDF Document"
];


export default function RecentChats(){

return(

<div>


<h2 className="
text-xl
font-semibold
mb-5
">

Recent Chats

</h2>



<div className="
space-y-3
">


{
chats.map(chat=>(

<div
key={chat}
className="
p-4
rounded-xl
bg-white/5
border
border-white/10
"
>

{chat}

</div>

))
}


</div>


</div>

)

}
