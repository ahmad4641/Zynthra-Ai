export default function Waveform(){

return(

<div className="
flex
justify-center
gap-2
h-20
items-center
">


{
[1,2,3,4,5,6,7].map(i=>(

<div

key={i}

className="
w-2
h-10
rounded-full
bg-purple-500
animate-pulse
"

/>

))
}


</div>

)

}
