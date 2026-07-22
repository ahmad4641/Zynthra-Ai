interface Props{
label:string;
placeholder:string;
type?:string;
}


export default function InputField({
label,
placeholder,
type="text"
}:Props){

return(

<div className="space-y-2">


<label className="
text-sm
text-gray-300
">

{label}

</label>


<input

type={type}

placeholder={placeholder}

className="
w-full
px-5
py-4
rounded-2xl
bg-white/5
border
border-white/10
outline-none
focus:border-purple-500
transition
"

/>


</div>

)

}
