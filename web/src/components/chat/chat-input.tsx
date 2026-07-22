import FileUpload from "./file-upload";
import VoiceButton from "./voice-button";

export default function ChatInput(){

return(

<div className="
p-5
border-t
border-white/10
">


<div className="
flex
items-center
gap-3
bg-white/5
border
border-white/10
rounded-3xl
px-5
py-3
">


<FileUpload/>



<input

placeholder="Ask anything..."

className="
flex-1
bg-transparent
outline-none
"

/>



<VoiceButton/>



<button className="
w-10
h-10
rounded-full
bg-gradient-to-r
from-blue-500
to-purple-600
flex
items-center
justify-center
">

➤

</button>


</div>


</div>

)

}
