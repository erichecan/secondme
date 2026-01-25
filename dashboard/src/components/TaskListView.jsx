import React from 'react';
import { Flag, Target, Loader2, Calendar, MoreHorizontal } from 'lucide-react';

const TaskListView = ({ items, onSelectTask }) => {
    if (!items || items.length === 0) return <div className="text-gray-500">No tasks found.</div>;

    return (
        <div className="w-full overflow-x-auto">
            <table className="w-full text-left border-collapse">
                <thead>
                    <tr className="border-b border-[#333] text-gray-500 text-xs uppercase tracking-wider">
                        <th className="p-4">Task</th>
                        <th className="p-4">Priority</th>
                        <th className="p-4">Status</th>
                        <th className="p-4">Quadrant</th>
                        <th className="p-4 text-right">Actions</th>
                    </tr>
                </thead>
                <tbody>
                    {items.map((task) => (
                        <tr
                            key={task.id}
                            onClick={() => onSelectTask(task)}
                            className="border-b border-[#222] hover:bg-[#111] cursor-pointer transition-colors group"
                        >
                            <td className="p-4 font-bold text-white max-w-md truncate">
                                {task.title}
                                <div className="text-xs text-gray-500 truncate font-normal mt-1">
                                    {task.desc ? task.desc.substring(0, 60) : 'No description'}...
                                </div>
                            </td>
                            <td className="p-4">
                                <span className={`text-xs px-2 py-0.5 rounded font-bold ${task.priority === 'P0' ? 'bg-red-900 text-red-100' :
                                        task.priority === 'P1' ? 'bg-orange-900 text-orange-100' :
                                            'bg-gray-800 text-gray-300'
                                    }`}>
                                    {task.priority || 'P?'}
                                </span>
                            </td>
                            <td className="p-4">
                                <span className={`text-xs px-2 py-0.5 rounded uppercase ${task.status === 'in_progress' ? 'bg-blue-900 text-blue-100' :
                                        task.status === 'done' ? 'bg-green-900 text-green-100' :
                                            'bg-gray-800 text-gray-400'
                                    }`}>
                                    {task.status}
                                </span>
                            </td>
                            <td className="p-4">
                                <span className="text-xs text-gray-400">{task.quadrant}</span>
                            </td>
                            <td className="p-4 text-right">
                                <button className="text-gray-500 hover:text-white opacity-0 group-hover:opacity-100 transition-opacity">
                                    <MoreHorizontal size={16} />
                                </button>
                            </td>
                        </tr>
                    ))}
                </tbody>
            </table>
        </div>
    );
};

export default TaskListView;
