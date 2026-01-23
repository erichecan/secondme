import React from 'react';
import { motion } from 'framer-motion';

const TaskCard = ({ item, onClick, onReparent, smallBets = [], allTasks = [], isSubtask = false }) => {
    // Map Small Bet ID to Title
    const project = smallBets.find(b => b.id === item.small_bet_id);

    // Check for sub-tasks if this is a parent
    const subtasks = allTasks.filter(t => String(t.parent_id) === String(item.id));
    const completedSubtasks = subtasks.filter(t => t.status === 'done');

    // Find parent title if this is a child
    const parent = item.parent_id ? allTasks.find(t => String(t.id) === String(item.parent_id)) : null;

    // Determine tags based on new intelligent fields or fallback to type
    const qMap = {
        'Q1_DO': 'Q1: 现金牛 (Cash Cow)',
        'Q2_PLAN': 'Q2: 核心事业 (Core Venture)',
        'Q3_DELEGATE': 'Q3: 生存与基石 (Survival)',
        'Q4_ELIMINATE': 'Q4: 个人成长 (Growth)'
    };
    const tags = [];

    if (item.priority) tags.push(item.priority); // P0, P1...
    if (item.quadrant) tags.push(qMap[item.quadrant] || item.quadrant); // Map Q1_DO -> Q1: Cash Cow

    if (!item.priority && !item.quadrant && item.type) tags.push(item.type);

    return (
        <motion.div
            layout
            initial={{ opacity: 0, scale: 0.9 }}
            animate={{ opacity: 1, scale: 1 }}
            exit={{ opacity: 0, scale: 0.9 }}
            whileHover={{ y: -4, borderColor: '#FFD700' }}
            onClick={() => onClick && onClick(item)}
            draggable="true"
            onDragStart={(e) => {
                e.dataTransfer.setData('taskId', item.id);
                e.currentTarget.style.opacity = '0.5';
            }}
            onDragEnd={(e) => {
                e.currentTarget.style.opacity = '1';
            }}
            onDragOver={(e) => {
                e.preventDefault();
                e.currentTarget.style.borderColor = '#FFD700';
            }}
            onDragLeave={(e) => {
                e.currentTarget.style.borderColor = '#333';
            }}
            onDrop={(e) => {
                e.preventDefault();
                e.currentTarget.style.borderColor = '#333';
                const draggedId = e.dataTransfer.getData('taskId');
                if (draggedId && String(draggedId) !== String(item.id)) {
                    onReparent && onReparent(draggedId, item.id);
                }
            }}
            className={`bg-[#111] border border-[#333] ${isSubtask ? 'p-3 scale-[0.98] -mt-2 ml-4' : 'p-4'} rounded-xl hover:shadow-[0_0_20px_rgba(255,215,0,0.1)] transition-all cursor-pointer group relative`}
        >
            {isSubtask && (
                <div className="absolute -left-4 top-1/2 w-4 h-[1px] bg-[#333]"></div>
            )}
            <div className="flex justify-between items-start mb-3">
                <div className="flex flex-wrap gap-2">
                    {project && (
                        <span className="text-[10px] bg-yellow-500 text-black px-1.5 py-0.5 rounded font-black uppercase tracking-tighter shadow-[0_0_10px_rgba(255,215,0,0.3)]">
                            {project.title}
                        </span>
                    )}
                    {tags.length > 0 ? tags.map((tag, i) => (
                        <span key={i} className={`text-[10px] uppercase font-bold px-2 py-0.5 rounded border ${tag === 'P0' ? 'bg-red-900/50 border-red-800 text-red-200' :
                            tag.startsWith('Q1') ? 'bg-amber-900/50 border-amber-800 text-amber-200' :
                                tag.startsWith('Q2') ? 'bg-blue-900/50 border-blue-800 text-blue-200' :
                                    'bg-[#222] border-[#444] text-gray-400'
                            }`}>
                            {tag}
                        </span>
                    )) : (
                        <span className="text-[10px] uppercase font-bold px-2 py-0.5 rounded border bg-[#222] border-[#444] text-gray-400">
                            {item.type || 'Item'}
                        </span>
                    )}
                </div>
                <span className="text-[10px] text-[#555] font-mono whitespace-nowrap">{item.timestamp || item.created_at || 'Recently'}</span>
            </div>

            {parent && (
                <div className="text-[9px] text-gray-600 uppercase tracking-widest mb-1 flex items-center gap-1">
                    <div className="w-2 h-[1px] bg-gray-800"></div> Sub-task of: {parent.title}
                </div>
            )}

            <h3 className="text-gray-100 font-medium leading-snug mb-2 group-hover:text-[#FFD700] transition-colors line-clamp-2">
                {item.content || item.title}
            </h3>

            {/* Sub-task Progress Bar */}
            {subtasks.length > 0 && (
                <div className="mb-3">
                    <div className="flex justify-between text-[9px] text-gray-500 mb-1">
                        <span>Progress</span>
                        <span>{completedSubtasks.length}/{subtasks.length}</span>
                    </div>
                    <div className="w-full h-1 bg-gray-900 rounded-full overflow-hidden">
                        <div
                            className="h-full bg-[#FFD700] transition-all duration-500"
                            style={{ width: `${(completedSubtasks.length / subtasks.length) * 100}%` }}
                        ></div>
                    </div>
                </div>
            )}

            {/* Show description preview if available */}
            {(item.desc || item.description) && (
                <p className="text-gray-500 text-xs line-clamp-2 mb-3">
                    {item.desc || item.description}
                </p>
            )}

            {item.source && (
                <div className="flex items-center justify-between mt-3">
                    <div className="flex items-center gap-1 text-[10px] text-[#444]">
                        <div className="w-1.5 h-1.5 rounded-full bg-[#333]"></div>
                        <span className="truncate max-w-[150px]">{item.source}</span>
                    </div>
                    {item.energy_type === 'Deep' && (
                        <span className="text-[10px] text-[#FFD700] flex items-center gap-1 font-bold animate-pulse">
                            ⚡ MONK MODE
                        </span>
                    )}
                </div>
            )}
            {!item.source && item.energy_type === 'Deep' && (
                <div className="flex justify-end mt-3">
                    <span className="text-[10px] text-[#FFD700] flex items-center gap-1 font-bold animate-pulse">
                        ⚡ MONK MODE
                    </span>
                </div>
            )}
        </motion.div>
    );
};

export default TaskCard;
