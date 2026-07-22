import VoiceRecorder from "@/components/voice-ai/voice-recorder";
import Waveform from "@/components/voice-ai/waveform";
import TranscriptBox from "@/components/voice-ai/transcript-box";
import VoiceSettings from "@/components/voice-ai/voice-settings";


export default function VoiceAI(){

return(

<main className="
min-h-screen
bg-[#070B14]
p-8
">


<h1 className="
text-5xl
font-bold
">

Voice AI

</h1>


<p className="
text-gray-400
mt-3
mb-10
">

Talk naturally with Zynthra AI.

</p>



<div className="
grid
lg:grid-cols-3
gap-6
">


<div className="space-y-6">

<VoiceRecorder/>

<Waveform/>

<VoiceSettings/>

</div>



<div className="
lg:col-span-2
">

<TranscriptBox/>


</div>


</div>


</main>

)

}
