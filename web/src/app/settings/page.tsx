import SettingsSidebar from "@/components/settings/settings-sidebar";
import ProfileSection from "@/components/settings/profile-section";
import ApiKeysSection from "@/components/settings/api-keys-section";


export default function Settings(){

return(

<main className="
min-h-screen
bg-[#070B14]
p-8
">


<h1 className="
text-4xl
font-bold
mb-10
">

Settings

</h1>


<div className="
flex
gap-10
">


<SettingsSidebar/>


<div className="
flex-1
space-y-6
max-w-2xl
">


<ProfileSection/>


<ApiKeysSection/>


</div>


</div>


</main>

)

}
