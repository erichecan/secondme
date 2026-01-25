import React from 'react';
import TaskCard from './TaskCard';

const KanbanColumn = ({ title, status, tasks, onSelectTask }) => {
    return (
        <div className="flex-1 min-w-[300px] bg-[#0a0a0a] rounded-xl border border-[#222] flex flex-col h-full overflow-hidden">
            <div className="p-4 border-b border-[#222] flex justify-between items-center">
                <h3 className="font-bold text-gray-300 uppercase tracking-wider text-sm">{title}</h3>
                <span className="text-xs bg-[#222] text-gray-500 px-2 py-0.5 rounded-full">{tasks.length}</span>
            </div>
            <div className="flex-1 overflow-y-auto p-4 space-y-4 custom-scrollbar">
                {tasks.map(task => (
                    <TaskCard key={task.id} item={task} onClick={onSelectTask} />
                ))}
            </div>
        </div>
    );
};

const TaskKanbanView = ({ items, onSelectTask }) => {
    const pending = items.filter(i => i.status === 'pending');
    const inProgress = items.filter(i => i.status === 'in_progress' || i.status === 'ACTIVE'); // Handle legacy active
    const done = items.filter(i => i.status === 'done');

    return (
        <div className="flex gap-6 h-full overflow-x-auto pb-4">
            <KanbanColumn title="To Do" status="pending" tasks={pending} onSelectTask={onSelectTask} />
            <KanbanColumn title="In Progress" status="in_progress" tasks={inProgress} onSelectTask={onSelectTask} />
            <KanbanColumn title="Done" status="done" tasks={done} onSelectTask={onSelectTask} />
        </div>
    );
};

export default TaskKanbanView;
