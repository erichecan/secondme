import React from 'react';
import { LayoutGrid, CheckSquare, Lightbulb, Settings, Book, Activity, Clock, Target, Terminal } from 'lucide-react';

const Sidebar = ({ activeTab, setActiveTab }) => {
    const menuItems = [
        { id: 'tasks', icon: <CheckSquare size={20} />, label: 'Tasks' },
        { id: 'small-bets', icon: <Target size={20} />, label: 'Small Bets' },
        { id: 'snoozed', icon: <Clock size={20} />, label: 'Snoozed' },
        { id: 'ideas', icon: <Lightbulb size={20} />, label: 'Ideas' },
        { id: 'knowledge', icon: <Book size={20} />, label: 'Knowledge' },
        { id: 'flow', icon: <Activity size={20} />, label: 'Flow' },
        { id: 'skills', icon: <Terminal size={20} />, label: 'Skills' },
        { id: 'settings', icon: <Settings size={20} />, label: 'Settings' },
    ];

    return (
        <div className="w-full md:w-64 h-20 md:h-full bg-[#0a0a0a] border-t md:border-r border-[#333] flex md:flex-col p-2 md:p-4 fixed bottom-0 md:relative z-40 md:z-auto order-last md:order-first">
            <div className="hidden md:flex items-center gap-3 px-2 mb-8 mt-2">
                <div className="w-8 h-8 rounded bg-[#FFD700] flex items-center justify-center text-black font-bold">
                    S
                </div>
                <h1 className="text-xl font-bold text-white tracking-wider">
                    SECOND<span className="text-[#FFD700]">ME</span>
                </h1>
            </div>

            <nav className="flex flex-1 md:flex-col justify-around md:justify-start md:space-y-2 w-full">
                {menuItems.map((item) => (
                    <button
                        key={item.id}
                        onClick={() => setActiveTab(item.id)}
                        className={`group flex md:w-full flex-col md:flex-row items-center gap-1 md:gap-3 px-2 md:px-4 py-2 md:py-3 rounded transition-all duration-200 ${activeTab === item.id
                            ? 'bg-[#FFD700] text-black font-bold shadow-[0_0_15px_rgba(255,215,0,0.3)]'
                            : 'text-gray-500 hover:text-[#FFD700] hover:bg-white/5'
                            }`}
                    >
                        {item.icon}
                        <span className="uppercase text-[10px] md:text-xs tracking-widest">{item.label}</span>
                    </button>
                ))}
            </nav>

            <div className="hidden md:block p-4 rounded border border-[#333] bg-[#111] mt-auto">
                <div className="text-[10px] text-gray-500 uppercase tracking-wider mb-2">Core Goal</div>
                <div className="text-sm font-bold text-[#FFD700]">💰 1000w / 4 Years</div>
                <div className="w-full h-1 bg-[#333] rounded-full mt-2 overflow-hidden">
                    <div className="w-[15%] h-full bg-[#FFD700]"></div>
                </div>
            </div>
        </div>
    );
};

export default Sidebar;
