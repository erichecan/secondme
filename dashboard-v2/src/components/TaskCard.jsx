import React from 'react';
import { motion } from 'framer-motion';
import { Clock, Tag } from 'lucide-react';

const TaskCard = ({ task }) => {
    return (
        <motion.div
            layout
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className="group bg-[#111] border border-[#333] p-5 rounded hover:border-[#FFD700] hover:shadow-[0_0_20px_rgba(255,215,0,0.1)] transition-all cursor-pointer"
        >
            <div className="flex justify-between items-start mb-3">
                <h3 className="text-gray-200 font-medium group-hover:text-[#FFD700] transition-colors leading-relaxed">
                    {task.content || 'Untitled Task'}
                </h3>
                <span className="px-2 py-0.5 rounded text-[10px] uppercase font-bold bg-[#FFD700]/10 text-[#FFD700] border border-[#FFD700]/20">
                    {task.type || 'Task'}
                </span>
            </div>

            <div className="flex items-center gap-4 text-xs text-gray-600 mt-4 border-t border-[#222] pt-3">
                <div className="flex items-center gap-1">
                    <Clock size={12} />
                    <span>{task.timestamp?.split(' ')[1] || 'Today'}</span>
                </div>
                {task.source && (
                    <div className="flex items-center gap-1 max-w-[150px] truncate">
                        <Tag size={12} />
                        <span className="truncate">{task.source}</span>
                    </div>
                )}
            </div>
        </motion.div>
    );
};

export default TaskCard;
