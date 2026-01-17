import React, { useState } from 'react';
import { X } from 'lucide-react';

const CreateTaskModal = ({ onClose, onTaskCreated, defaultType = 'task' }) => {
    const [type, setType] = useState(defaultType); // task, idea
    const [title, setTitle] = useState('');
    const [description, setDescription] = useState('');
    const [impact, setImpact] = useState('Medium');
    const [urgency, setUrgency] = useState('Medium');
    const [loading, setLoading] = useState(false);

    // Cloud Brain URL (Dynamically determines if local or cloud)
    const API_BASE = window.location.hostname === 'localhost'
        ? 'http://localhost:8000'
        : 'https://secondme-brain-547318332290.us-central1.run.app';

    const handleSubmit = async (e) => {
        e.preventDefault();
        setLoading(true);

        try {
            let endpoint = `${API_BASE}/api/tasks`;
            let body = { title, description, impact, urgency };

            if (type === 'idea') {
                endpoint = `${API_BASE}/api/capture`;
                body = { content: title, source: 'dashboard_manual', type: 'idea' };
                // Note: Ideas use 'content' not 'title'. We map title input to content.
            }

            const res = await fetch(endpoint, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(body)
            });

            if (res.ok) {
                onTaskCreated();
                onClose();
            } else {
                alert('Failed to create item');
            }
        } catch (err) {
            console.error(err);
            alert('Error creating item');
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="fixed inset-0 bg-black/80 backdrop-blur-sm z-50 flex items-center justify-center p-4">
            <div className="bg-[#111] border border-[#333] rounded-xl w-full max-w-lg p-6 relative shadow-2xl shadow-yellow-500/10">
                <button onClick={onClose} className="absolute top-4 right-4 text-gray-500 hover:text-white">
                    <X size={20} />
                </button>

                <h2 className="text-xl font-bold text-white mb-6 flex items-center gap-2">
                    <span className="text-[#FFD700]">⚡</span> New {type === 'task' ? 'Mission' : 'Idea'}
                </h2>

                {/* Type Switcher */}
                <div className="mb-6 flex bg-[#0a0a0a] rounded p-1 border border-[#333]">
                    <button
                        onClick={() => setType('idea')}
                        className={`flex-1 py-1 text-xs font-bold uppercase rounded ${type === 'idea' ? 'bg-[#333] text-white' : 'text-gray-500'}`}
                    >
                        Idea
                    </button>
                    <button
                        onClick={() => setType('task')}
                        className={`flex-1 py-1 text-xs font-bold uppercase rounded ${type === 'task' ? 'bg-[#333] text-white' : 'text-gray-500'}`}
                    >
                        Mission (Task)
                    </button>
                </div>

                <form onSubmit={handleSubmit} className="space-y-4">
                    <div>
                        <label className="block text-xs uppercase tracking-wider text-gray-500 mb-1">Title</label>
                        <input
                            type="text"
                            value={title}
                            onChange={(e) => setTitle(e.target.value)}
                            className="w-full bg-[#0a0a0a] border border-[#333] rounded p-2 text-white focus:border-[#FFD700] outline-none transition-colors"
                            placeholder="What needs to be done?"
                            required
                        />
                    </div>

                    <div>
                        <label className="block text-xs uppercase tracking-wider text-gray-500 mb-1">Details</label>
                        <textarea
                            value={description}
                            onChange={(e) => setDescription(e.target.value)}
                            className="w-full bg-[#0a0a0a] border border-[#333] rounded p-2 text-white h-24 focus:border-[#FFD700] outline-none transition-colors"
                            placeholder="Add context..."
                        />
                    </div>

                    <div className="grid grid-cols-2 gap-4">
                        {type === 'task' && (
                            <>
                                <div>
                                    <label className="block text-xs uppercase tracking-wider text-gray-500 mb-1">Impact</label>
                                    <select
                                        value={impact}
                                        onChange={(e) => setImpact(e.target.value)}
                                        className="w-full bg-[#0a0a0a] border border-[#333] rounded p-2 text-white outline-none focus:border-[#FFD700]"
                                    >
                                        <option value="High">High (Revenue/Goal)</option>
                                        <option value="Medium">Medium</option>
                                        <option value="Low">Low</option>
                                    </select>
                                </div>
                                <div>
                                    <label className="block text-xs uppercase tracking-wider text-gray-500 mb-1">Urgency</label>
                                    <select
                                        value={urgency}
                                        onChange={(e) => setUrgency(e.target.value)}
                                        className="w-full bg-[#0a0a0a] border border-[#333] rounded p-2 text-white outline-none focus:border-[#FFD700]"
                                    >
                                        <option value="High">High (Immediate)</option>
                                        <option value="Medium">Medium</option>
                                        <option value="Low">Low</option>
                                    </select>
                                </div>
                            </>
                        )}
                    </div>

                    <button
                        type="submit"
                        disabled={loading}
                        className="w-full bg-[#FFD700] text-black font-bold py-3 rounded mt-4 hover:bg-[#ffed4a] transition-colors disabled:opacity-50"
                    >
                        {loading ? 'Processing...' : (type === 'idea' ? 'Capture Idea' : 'Create Mission')}
                    </button>
                </form>
            </div>
        </div>
    );
};

export default CreateTaskModal;
