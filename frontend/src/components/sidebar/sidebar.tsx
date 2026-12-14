import { useLocation } from "react-router-dom";
import type { ReactNode } from "react";
import type { LucideIcon } from "lucide-react";
import { Link } from "react-router-dom";
import { Home, Calendar } from "lucide-react";

type NavItem = {
    icon: LucideIcon
    link: string
    label: string
}


const mainNav: NavItem[] = [
    { icon: Home, link: '/', label: 'Home' },
    { icon: Calendar, link: '/event-schedule', label: 'Schedule' },
]



type SidebarProps = {
    children: ReactNode;
};

export default function Sidebar({ children }: SidebarProps) {
    const location = useLocation()

    return (
        <>
            <div className="w-full flex">
                <div className="h-screen px-4 py-4">
                    <div className="bg-white w-14 h-full rounded-full flex flex-col gap-8 px-2 py-6">
                        <div className="w-full flex flex-col gap-4">
                            {mainNav.map((nav, i) => {
                                const isActive = location.pathname == nav.link
                                const Icon = nav.icon

                                return (
                                    <Link className={`w-full flex gap-4 justify-center items-center text-center px-2 py-3 rounded-full ${isActive ? "bg-[#F3F0FF]" : "bg-white"}`} to={nav.link} key={i}>
                                        <Icon className={`w-4 h-4 ${isActive ? "text-[#551FFF]" : "text-gray-400"}`} />
                                    </Link>
                                )
                            })}
                        </div>
                    </div>
                </div>
                <div className="w-full">
                    {children}
                </div>
            </div>
        </>
    )
}
