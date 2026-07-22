import VideoPrompt from "@/components/video-generator/video-prompt";
import VideoControls from "@/components/video-generator/video-controls";
import MotionSelector from "@/components/video-generator/motion-selector";
import VideoPreview from "@/components/video-generator/video-preview";


export default function VideoGenerator(){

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

AI Video Generator

</h1>


<p className="
text-gray-400
mt-3
mb-10
">

Create cinematic AI videos with Zynthra AI.

</p>



<div className="
max-w-5xl
space-y-6
">


<VideoPrompt/>

<VideoControls/>

<MotionSelector/>


<button className="
w-full
py-4
rounded-2xl
bg-gradient-to-r
from-blue-500
to-purple-600
font-semibold
">

🎬 Generate Video

</button>


<VideoPreview/>


</div>


</main>

)

}
