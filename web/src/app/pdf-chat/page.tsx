import UploadBox from "@/components/pdf-chat/upload-box";
import DocumentCard from "@/components/pdf-chat/document-card";
import PDFChatBox from "@/components/pdf-chat/pdf-chat-box";
import SourcePanel from "@/components/pdf-chat/source-panel";


export default function PDFChat(){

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

AI PDF Chat

</h1>


<p className="
text-gray-400
mt-3
mb-10
">

Chat with your documents using AI.

</p>



<div className="
grid
lg:grid-cols-3
gap-6
">


<div className="space-y-6">

<UploadBox/>

<DocumentCard/>

<SourcePanel/>

</div>



<div className="
lg:col-span-2
">

<PDFChatBox/>

</div>


</div>


</main>

)

}
