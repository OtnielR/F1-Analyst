import { useLocation, Link } from "react-router-dom";
import type { ReactNode } from "react";
import type { LucideIcon } from "lucide-react";
import { Home, Calendar } from "lucide-react";

type NavItem = {
    icon: LucideIcon
    link: string
    label: string
    matchPrefixes?: string[]
}

const mainNav: NavItem[] = [
    { icon: Home, link: '/', label: 'Home' },
    {
        icon: Calendar,
        link: '/event-schedule',
        label: 'Schedule',
        matchPrefixes: ['/event-schedule', '/event-details', '/session-results'],
    },
]

type SidebarProps = {
    children: ReactNode;
};

export default function Sidebar({ children }: SidebarProps) {
    const location = useLocation()

    const isItemActive = (nav: NavItem) => {
        if (nav.matchPrefixes) {
            return nav.matchPrefixes.some((prefix) => location.pathname.startsWith(prefix))
        }
        return location.pathname === nav.link
    }

    return (
        <div className="min-h-screen w-full flex flex-col md:flex-row">
            {/* Mobile top bar / Desktop floating pill sidebar */}
            <aside className="px-3 pt-3 md:px-4 md:py-4 md:sticky md:top-0 md:h-screen shrink-0">
                <nav
                    aria-label="Main navigation"
                    className="bg-white border border-gray-100 shadow-xs w-full md:w-14 h-14 md:h-full rounded-full flex flex-row md:flex-col items-center justify-between md:justify-start gap-2 md:gap-8 px-4 md:px-2 md:py-6"
                >
                    <span className="text-xs font-bold tracking-wider text-[#551FFF] md:text-center select-none">
                        F1
                    </span>
                    <div className="flex flex-row md:flex-col gap-2 md:gap-3 md:w-full">
                        {mainNav.map((nav, i) => {
                            const isActive = isItemActive(nav)
                            const Icon = nav.icon

                            return (
                                <Link
                                    key={i}
                                    to={nav.link}
                                    title={nav.label}
                                    aria-label={nav.label}
                                    className={`flex gap-2 justify-center items-center px-3 py-2 md:w-full md:px-2 md:py-3 rounded-full transition-colors ${
                                        isActive
                                            ? "bg-[#F3F0FF] text-[#551FFF]"
                                            : "bg-white text-gray-400 hover:bg-gray-50 hover:text-gray-600"
                                    }`}
                                >
                                    <Icon className="w-4 h-4 shrink-0" />
                                    <span className="text-xs font-medium md:hidden">{nav.label}</span>
                                </Link>
                            )
                        })}
                    </div>
                </nav>
            </aside>
            <main className="flex-1 min-w-0">
                {children}
            </main>
        </div>
    )
}
