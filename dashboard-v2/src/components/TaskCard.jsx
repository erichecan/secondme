import React from 'react';
import { motion } from 'framer-motion';

const TaskCard = ({ item, onClick }) => {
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
            className="bg-[#111] border border-[#333] p-4 rounded-xl hover:shadow-[0_0_20px_rgba(255,215,0,0.1)] transition-all cursor-pointer group"
        >
            <div className="flex justify-between items-start mb-3">
                <div className="flex gap-2">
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
                <span className="text-[10px] text-[#555] font-mono">{item.timestamp || item.created_at || 'Recently'}</span>
            </div>

            <h3 className="text-gray-100 font-medium leading-snug mb-2 group-hover:text-[#FFD700] transition-colors line-clamp-2">
                {item.content || item.title}
            </h3>

            {/* Show description preview if available */}
            {(item.desc || item.description) && (
                <p className="text-gray-500 text-xs line-clamp-2 mb-3">
                    {item.desc || item.description}
                </p>
            )}

            {item.source && (
                <div className="flex items-center gap-1 text-[10px] text-[#444]">
                    <div className="w-1.5 h-1.5 rounded-full bg-[#333]"></div>
                    <span className="truncate max-w-[150px]">{item.source}</span>
                </div>
            )}
        </motion.div>
    );
};

export default TaskCard;
