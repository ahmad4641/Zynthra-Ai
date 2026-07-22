const settings=[
"Voice Model",
"Language",
"Speed",
"Emotion"
];


export default function VoiceSettings(){

return(

<div className="
p-6
rounded-3xl
bg-white/5
border
border-white/10
">


<h3 className="
font-semibold
mb-4
">

Voice Settings

</h3>


{
settings.map(item=>(

<div
key={item}
className="
py-3
border-b
border-white/10
text-gray-300
">

{item}

</div>

))
}


</div>

)

}
