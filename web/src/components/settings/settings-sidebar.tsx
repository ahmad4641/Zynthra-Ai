const tabs=[
"Profile",
"Appearance",
"AI Models",
"Notifications",
"Security",
"API Keys",
"Billing"
];


export default function SettingsSidebar(){

return(

<div className="
w-64
space-y-2
">


{
tabs.map((tab,i)=>(

<div

key={tab}

className={`
px-4
py-3
rounded-xl
cursor-pointer
${i===0
?
"bg-white/10"
:
"hover:bg-white/5"
}
`}
>

{tab}

</div>

))
}


</div>

)

}
