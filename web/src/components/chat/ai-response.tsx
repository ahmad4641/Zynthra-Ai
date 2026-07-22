import CodeBlock from "./code-block";


export default function AIResponse(){

return(

<div className="
space-y-5
">


<div className="
p-6
rounded-3xl
bg-white/5
border
border-white/10
">

<p>

Here is your generated application structure:

</p>


</div>



<CodeBlock

code={`flutter create erp_app

cd erp_app

flutter run`}

/>


</div>

)

}
