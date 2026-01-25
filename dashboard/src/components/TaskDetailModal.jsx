import React, { useState } from 'react';
import { X, Calendar, Flag, Target, BrainCircuit, Loader2, Trash2, CheckCircle, Clock, Zap, ArrowUpCircle } from 'lucide-react';
import ConfirmationModal from './ConfirmationModal';

const QUADRANTS = [
    { value: 'Q1_DO', label: 'Q1: 现金牛 (Cash Cow)' },
    { value: 'Q2_PLAN', label: 'Q2: 核心事业 (Core Venture)' },
    { value: 'Q3_DELEGATE', label: 'Q3: 生存与基石 (Survival)' },
    { value: 'Q4_ELIMINATE', label: 'Q4: 个人成长 (Growth)' }
];

const TaskDetailModal = ({ task, onClose, onUpdate, onStartFlow, allTasks = [], smallBets = [] }) => {
    const project = smallBets.find(b => b.id === task.small_bet_id);
    const subtasks = allTasks.filter(t => t.parent_id === task.id);
    const completedSubtasks = subtasks.filter(t => t.status === 'done');

    // Find parent if this is a sub-task
    const parent = task.parent_id ? allTasks.find(t => t.id === task.parent_id) : null;
    const [enriching, setEnriching] = useState(false);
    const [isEditing, setIsEditing] = useState(false);
    const [editContent, setEditContent] = useState('');
    const [archivedContent, setArchivedContent] = useState('');
    const [editPriority, setEditPriority] = useState('P2');
    const [editQuadrant, setEditQuadrant] = useState('Q2_PLAN');
    const [confirmModal, setConfirmModal] = useState({ isOpen: false, title: '', message: '', onConfirm: () => { } });

    // Initialize Edit Content
    React.useEffect(() => {
        if (task) {
            // Logic to separate "Active" content from "History" (<details>)
            const fullContent = task.description || task.desc || task.content || "";
            // If it's an idea, task.content is the main thing.
            // If it's a task, description is the main thing.

            // Check for <details> tag to split
            const splitIndex = fullContent.indexOf('<details>');
            if (splitIndex !== -1) {
                setEditContent(fullContent.substring(0, splitIndex).trim());
                setArchivedContent(fullContent.substring(splitIndex));
            } else {
                setEditContent(fullContent);
                setArchivedContent('');
            }

            if (task.priority) setEditPriority(task.priority);
            if (task.quadrant) setEditQuadrant(task.quadrant);
        }
    }, [task]);

    if (!task) return null;

    // Helper to get Quadrant Name
    const getQuadrantName = (q) => {
        const map = {
            'Q1_DO': 'Q1: 现金牛 (Cash Cow)',
            'Q2_PLAN': 'Q2: 核心事业 (Core Venture)',
            'Q3_DELEGATE': 'Q3: 生存与基石 (Survival)',
            'Q4_ELIMINATE': 'Q4: 个人成长 (Growth)'
        };
        return map[q] || q;
    };



    // Helper to close specific modal
    const closeConfirm = () => setConfirmModal({ ...confirmModal, isOpen: false });

    const API_BASE = window.location.hostname === 'localhost' ? 'http://localhost:8000' : 'https://secondme-brain-547318332290.us-central1.run.app';
    const isIdea = task.type === 'idea' || task.type === 'bookmark';

    const handleSaveEdit = async () => {
        // Versioning Logic
        const timestamp = new Date().toLocaleString();

        let newDescription = editContent;

        // If we have old active content (that is different from current edit?), 
        // Wait, the user edited the *current active info*. 
        // The requirement is: "Edited content is NEW version, OLD content is collapsed".
        // So we need to store what WAS there before edit.
        // BUT `editContent` was initialized with what was there.
        // We actually need the *original* content before user started typing? No.

        // Correct Interpretation:
        // 1. User sees "Do X".
        // 2. User changes it to "Do X and Y".
        // 3. Result: 
        //    Active: "Do X and Y"
        //    Folded: "Do X" (Version ...)

        // So we need to keep `originalEditContent` in state?
        // Let's do that via a ref or just strictly use the `active` part from `task` prop?
        // `task` prop doesn't change until update.

        const originalFull = task.description || task.desc || task.content || "";
        const splitIndex = originalFull.indexOf('<details>');
        let originalActive = splitIndex !== -1 ? originalFull.substring(0, splitIndex).trim() : originalFull;

        // Only version if content actually changed
        if (editContent !== originalActive) {
            const historyBlock = `<details><summary>📜 Version ${timestamp}</summary>\n\n${originalActive}\n\n</details>`;

            // If there was already archived content, append it
            newDescription = `${editContent}\n\n${historyBlock}\n\n${archivedContent}`;
        }

        // API Call
        try {
            if (isIdea) {
                // Ideas use 'content' field
                await fetch(`${API_BASE}/api/inbox/${task.id}`, {
                    method: 'PATCH',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ content: newDescription })
                });
            } else {
                // Tasks use 'description' field
                await fetch(`${API_BASE}/api/tasks/${task.id}/status`, {
                    method: 'PATCH',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        description: newDescription,
                        priority: editPriority,
                        quadrant: editQuadrant
                    })
                });
            }
            if (onUpdate) onUpdate();
            setIsEditing(false);
            // We might want to close or just refresh? Let's stay open but refresh logic relies on parent props.
            // Closing is safer to ensure refresh. Or rely on parent `onUpdate` to refetch.
            // Refetching parent usually updates `task` prop? Not always.
            // Let's close modal for simplicity to ensure fresh state.
            onClose();
        } catch (e) {
            alert("Save failed");
        }
    };

    const handleAction = async (action, endpoint, method = 'POST', body = null) => {
        try {
            const res = await fetch(`${API_BASE}${endpoint}`, {
                method,
                headers: body ? { 'Content-Type': 'application/json' } : {},
                body: body ? JSON.stringify(body) : null
            });
            if (res.ok) {
                if (onUpdate) onUpdate();
                onClose();
            } else {
                alert(`${action} failed`);
            }
        } catch (e) {
            console.error(e);
            alert(`${action} error`);
        }
    };

    return (
        <>
            <ConfirmationModal
                isOpen={confirmModal.isOpen}
                onClose={closeConfirm}
                onConfirm={confirmModal.onConfirm}
                title={confirmModal.title}
                message={confirmModal.message}
                confirmText={confirmModal.confirmText || "Delete"}
                confirmColor={confirmModal.confirmColor}
            />

            <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/80 backdrop-blur-sm" onClick={onClose}>
                <div className="bg-[#111] border border-[#333] w-full max-w-2xl rounded-2xl overflow-hidden shadow-2xl relative" onClick={e => e.stopPropagation()}>

                    {/* Header */}
                    <div className="p-6 border-b border-[#222] flex justify-between items-start">
                        <div>
                            {project && (
                                <div className="flex items-center gap-2 mb-2">
                                    <span className="text-[10px] bg-yellow-500 text-black px-1.5 py-0.5 rounded font-black uppercase tracking-tighter">
                                        Project: {project.title}
                                    </span>
                                </div>
                            )}
                            {parent && (
                                <div className="text-[10px] text-gray-500 uppercase tracking-widest mb-1">
                                    Part of: {parent.title}
                                </div>
                            )}
                            <div className="flex items-center gap-3 mb-2">
                                <h2 className="text-2xl font-bold text-white">{task.title || (isIdea ? 'Idea' : 'Task')}</h2>
                                <button
                                    onClick={() => setIsEditing(!isEditing)}
                                    className="text-gray-500 hover:text-[#FFD700] transition-colors"
                                    title="Edit Content"
                                >
                                    <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M17 3a2.828 2.828 0 1 1 4 4L7.5 20.5 2 22l1.5-5.5L17 3z"></path></svg>
                                </button>
                            </div>
                            <div className="flex gap-2">
                                {!isIdea && (
                                    <>
                                        <div className="flex items-center gap-1 text-xs text-gray-400 bg-[#222] px-2 py-1 rounded">
                                            <Flag size={12} /> {task.priority || 'P?'}
                                        </div>
                                        <div className="flex items-center gap-1 text-xs text-gray-400 bg-[#222] px-2 py-1 rounded">
                                            <Target size={12} /> {getQuadrantName(task.quadrant) || 'Q?'}
                                        </div>
                                        {task.energy_type && (
                                            <div className="flex items-center gap-1 text-xs text-yellow-500/80 bg-yellow-500/10 px-2 py-1 rounded border border-yellow-500/20">
                                                <Zap size={12} /> {task.energy_type}
                                            </div>
                                        )}
                                    </>
                                )}
                            </div>
                        </div>
                        <button onClick={onClose} className="text-gray-500 hover:text-white transition-colors">
                            <X size={24} />
                        </button>
                    </div>

                    {/* Content */}
                    <div className="p-6 max-h-[60vh] overflow-y-auto custom-scrollbar">
                        {/* Consult Brain Section for Tasks */}


                        {isEditing ? (
                            <div className="flex flex-col gap-3">
                                {!isIdea && (
                                    <div className="flex gap-4 mb-2">
                                        <div className="flex flex-col gap-1">
                                            <label className="text-xs text-gray-500">Priority</label>
                                            <select
                                                value={editPriority}
                                                onChange={(e) => setEditPriority(e.target.value)}
                                                className="bg-[#222] text-gray-300 text-xs rounded px-2 py-1 border border-[#333] focus:border-[#FFD700] outline-none"
                                            >
                                                {['P0', 'P1', 'P2', 'P3'].map(p => <option key={p} value={p}>{p}</option>)}
                                            </select>
                                        </div>
                                        <div className="flex flex-col gap-1">
                                            <label className="text-xs text-gray-500">Quadrant</label>
                                            <select
                                                value={editQuadrant}
                                                onChange={(e) => setEditQuadrant(e.target.value)}
                                                className="bg-[#222] text-gray-300 text-xs rounded px-2 py-1 border border-[#333] focus:border-[#FFD700] outline-none"
                                            >
                                                {QUADRANTS.map(q => (
                                                    <option key={q.value} value={q.value}>{q.label}</option>
                                                ))}
                                            </select>
                                        </div>
                                    </div>
                                )}
                                <textarea
                                    className="w-full bg-[#111] border border-[#333] rounded p-3 text-gray-300 text-sm focus:outline-none focus:border-[#FFD700] min-h-[200px]"
                                    value={editContent}
                                    onChange={(e) => setEditContent(e.target.value)}
                                    placeholder="Edit detailed description..." // For ideas this is the content
                                />
                                <div className="flex justify-between items-center">
                                    <span className="text-[10px] text-gray-600 font-mono">v2.1</span>
                                    <div className="flex gap-2">
                                        <button
                                            onClick={() => setIsEditing(false)}
                                            className="px-3 py-1.5 text-xs text-gray-400 hover:text-white transition-colors"
                                        >
                                            Cancel
                                        </button>
                                        <button
                                            onClick={handleSaveEdit}
                                            className="px-3 py-1.5 text-xs bg-[#FFD700] text-black font-bold rounded hover:bg-[#ffed4a] transition-colors"
                                        >
                                            Save New Version
                                        </button>
                                    </div>
                                </div>
                            </div>
                        ) : (
                            <div className="space-y-6">
                                <div
                                    className="prose prose-invert prose-sm max-w-none text-gray-300 whitespace-pre-wrap"
                                    dangerouslySetInnerHTML={{ __html: task.description || task.desc || task.content || "No detailed description." }}
                                />

                                {subtasks.length > 0 && (
                                    <div className="mt-8 pt-6 border-t border-[#222]">
                                        <div className="flex justify-between items-center mb-4">
                                            <h4 className="text-[10px] uppercase font-bold text-gray-500 tracking-[0.2em]">Decomposed Missions</h4>
                                            <span className="text-[10px] text-gray-500 font-mono">{completedSubtasks.length}/{subtasks.length} Done</span>
                                        </div>
                                        <div className="w-full h-1 bg-[#222] rounded-full overflow-hidden mb-4">
                                            <div
                                                className="h-full bg-[#FFD700] transition-all duration-500"
                                                style={{ width: `${(completedSubtasks.length / subtasks.length) * 100}%` }}
                                            ></div>
                                        </div>
                                        <div className="space-y-2">
                                            {subtasks.map(st => (
                                                <div
                                                    key={st.id}
                                                    className={`p-3 rounded-lg border flex items-center justify-between transition-colors ${st.status === 'done' ? 'bg-green-900/10 border-green-900/20' : 'bg-[#1a1a1a] border-[#333] hover:border-[#444]'}`}
                                                >
                                                    <div className="flex items-center gap-3">
                                                        <div className={`w-2 h-2 rounded-full ${st.status === 'done' ? 'bg-green-500' : 'bg-gray-700'}`}></div>
                                                        <span className={`text-xs ${st.status === 'done' ? 'text-gray-500 line-through' : 'text-gray-300'}`}>{st.title}</span>
                                                    </div>
                                                    {st.energy_type && (
                                                        <span className="text-[9px] uppercase font-bold text-gray-600 border border-gray-800 px-1.5 py-0.5 rounded">
                                                            {st.energy_type}
                                                        </span>
                                                    )}
                                                </div>
                                            ))}
                                        </div>
                                    </div>
                                )}
                            </div>
                        )}
                    </div>

                    {/* Footer Actions */}
                    <div className="p-6 border-t border-[#222] flex justify-between items-center bg-[#0a0a0a]">
                        <div className="flex items-center gap-4">
                            {!isIdea && (
                                <button
                                    onClick={async () => {
                                        setEnriching(true);
                                        try {
                                            await fetch(`${API_BASE}/api/tasks/${task.id}/enrich`, { method: 'POST' });
                                            onClose();
                                            if (onUpdate) onUpdate();
                                        } catch (e) { alert("Brain connection failed"); }
                                        setEnriching(false);
                                    }}
                                    disabled={enriching}
                                    className="flex items-center gap-2 text-[#FFD700] text-sm hover:underline disabled:opacity-50"
                                    title="Consult Gemini 3 Pro"
                                >
                                    {enriching ? <Loader2 className="animate-spin" size={16} /> : <BrainCircuit size={20} />}
                                    <span className="hidden sm:inline">Consult Brain</span>
                                </button>
                            )}
                            <span className="text-xs text-gray-800 font-mono">#{task.id}</span>
                        </div>

                        <div className="flex gap-3">
                            <button
                                onClick={() => setConfirmModal({
                                    isOpen: true,
                                    title: "Delete Item?",
                                    message: "This action cannot be undone. It will be permanently removed from your memory.",
                                    confirmText: "Delete Forever",
                                    confirmColor: "bg-red-600",
                                    onConfirm: () => handleAction("Delete", isIdea ? `/api/inbox/${task.id}` : `/api/tasks/${task.id}`, 'DELETE')
                                })}
                                className="px-3 py-2 rounded text-sm hover:bg-red-900/20 text-red-500 border border-transparent hover:border-red-900/50 transition-colors"
                                title="Delete"
                            >
                                <Trash2 size={18} />
                            </button>

                            {!isIdea && (
                                <>
                                    <button
                                        onClick={() => handleAction("Snooze", `/api/tasks/${task.id}/status`, 'PATCH', { status: 'snoozed' })}
                                        className="px-3 py-2 rounded text-sm hover:bg-blue-900/20 text-blue-400 border border-transparent hover:border-blue-900/50 transition-colors"
                                        title="Snooze"
                                    >
                                        <Clock size={18} />
                                    </button>

                                    <button
                                        onClick={() => handleAction("Complete", `/api/tasks/${task.id}/status`, 'PATCH', { status: 'done' })}
                                        className="px-3 py-2 rounded text-sm hover:bg-green-900/20 text-green-400 border border-transparent hover:border-green-900/50 transition-colors"
                                        title="Complete"
                                    >
                                        <CheckCircle size={18} />
                                    </button>
                                </>
                            )}

                            {isIdea && (
                                <button
                                    onClick={() => setConfirmModal({
                                        isOpen: true,
                                        title: "Promote to Mission?",
                                        message: "This will convert the Idea into an active Mission in your Todo list.",
                                        confirmText: "Promote",
                                        confirmColor: "bg-yellow-600",
                                        onConfirm: () => handleAction("Promote", `/api/inbox/${task.id}/promote`, 'POST')
                                    })}
                                    className="px-4 py-2 bg-purple-600 text-white font-bold rounded text-sm hover:bg-purple-500 transition-colors flex items-center gap-2"
                                >
                                    <ArrowUpCircle size={16} />
                                    Promote to Task
                                </button>
                            )}

                            {!isIdea && (
                                <button
                                    onClick={() => {
                                        if (onStartFlow) {
                                            onStartFlow(task);
                                            onClose();
                                        } else {
                                            handleAction("Start", `/api/tasks/${task.id}/status`, 'PATCH', { status: 'in_progress' });
                                        }
                                    }}
                                    className="px-4 py-2 bg-[#FFD700] text-black font-bold rounded text-sm hover:bg-[#ffed4a] transition-colors ml-2 shadow-[0_0_10px_rgba(255,215,0,0.3)] flex items-center gap-2"
                                >
                                    <BrainCircuit size={16} />
                                    Start Mission
                                </button>
                            )}
                        </div>
                    </div>
                </div>
            </div>
        </>
    );
};

export default TaskDetailModal;
