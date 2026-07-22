interface Props{
title:string;
children:React.ReactNode;
}


export default function AuthCard({
title,
children
}:Props){


return(

<div className="
w-full
max-w-md
p-8
rounded-3xl
bg-white/5
border
border-white/10
backdrop-blur-xl
">


<h1 className="
text-3xl
font-bold
text-center
mb-8
">

{title}

</h1>


{children}


</div>

)

}
