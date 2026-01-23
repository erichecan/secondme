import React, { useState } from 'react';
import { X, BrainCircuit, Loader2 } from 'lucide-react';

const CreateTaskModal = ({ onClose, onTaskCreated, defaultType = 'task' }) => {
    const [type, setType] = useState(defaultType); // task, idea
    const [title, setTitle] = useState('');
    const [description, setDescription] = useState('');
    const [energyType, setEnergyType] = useState(''); // Empty means AI decides
    const [smallBetId, setSmallBetId] = useState('');
    const [smallBets, setSmallBets] = useState([]);
    const [autoDecompose, setAutoDecompose] = useState(true);
    const [loading, setLoading] = useState(false);

    // Cloud Brain URL (Dynamically determines if local or cloud)
    const API_BASE = window.location.hostname === 'localhost'
        ? 'http://localhost:8000'
        : 'https://secondme-brain-547318332290.us-central1.run.app';

    React.useEffect(() => {
        const fetchBets = async () => {
            try {
                const res = await fetch(`${API_BASE}/api/small-bets`);
                const data = await res.json();
                setSmallBets(data.small_bets || []);
            } catch (err) {
                console.error("Failed to fetch small bets", err);
            }
        };
        fetchBets();
    }, [API_BASE]);

    const handleSubmit = async (e) => {
        e.preventDefault();
        setLoading(true);

        try {
            let endpoint = autoDecompose && type === 'task' ? `${API_BASE}/api/tasks/smart-create` : `${API_BASE}/api/tasks`;
            let body = {
                title,
                description,
                energy_type: energyType || null,
                small_bet_id: smallBetId ? parseInt(smallBetId) : null,
                auto_decompose: autoDecompose
            };

            if (type === 'idea') {
                endpoint = `${API_BASE}/api/capture`;
                body = { content: title, source: 'dashboard_manual', type: 'idea' };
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
        <div className="fixed inset-0 bg-black/80 backdrop-blur-sm z-50 flex items-end md:items-center justify-center p-0 md:p-4">
            <div className="bg-[#111] border-x border-t md:border border-[#333] rounded-t-2xl md:rounded-xl w-full max-w-lg p-6 relative shadow-2xl shadow-yellow-500/10 min-h-[60vh] md:min-h-0">
                <button onClick={onClose} className="absolute top-4 right-4 text-gray-500 hover:text-white p-2">
                    <X size={24} />
                </button>

                <h2 className="text-lg md:text-xl font-bold text-white mb-6 flex items-center gap-2">
                    <span className="text-[#FFD700]">⚡</span> New {type === 'task' ? 'Mission' : 'Idea'}
                </h2>

                {/* Type Switcher */}
                <div className="mb-6 flex bg-[#0a0a0a] rounded p-1 border border-[#333]">
                    <button
                        onClick={() => setType('idea')}
                        className={`flex-1 py-2 text-[10px] md:text-xs font-bold uppercase rounded transition-all ${type === 'idea' ? 'bg-[#333] text-white' : 'text-gray-500'}`}
                    >
                        Idea
                    </button>
                    <button
                        onClick={() => setType('task')}
                        className={`flex-1 py-2 text-[10px] md:text-xs font-bold uppercase rounded transition-all ${type === 'task' ? 'bg-[#333] text-white' : 'text-gray-500'}`}
                    >
                        Mission (Task)
                    </button>
                </div>

                <form onSubmit={handleSubmit} className="space-y-6">
                    <div>
                        <label className="block text-[10px] uppercase tracking-wider text-gray-500 mb-2">Title</label>
                        <input
                            type="text"
                            value={title}
                            autoFocus
                            onChange={(e) => setTitle(e.target.value)}
                            className="w-full bg-[#0a0a0a] border border-[#333] rounded-lg p-3 text-base md:text-sm text-white focus:border-[#FFD700] outline-none transition-colors"
                            placeholder={type === 'task' ? "What outcome do you want?" : "Quick thought..."}
                            required
                        />
                    </div>

                    <div>
                        <label className="block text-[10px] uppercase tracking-wider text-gray-500 mb-2">Details (Optional)</label>
                        <textarea
                            value={description}
                            onChange={(e) => setDescription(e.target.value)}
                            className="w-full bg-[#0a0a0a] border border-[#333] rounded-lg p-3 text-base md:text-sm text-white h-24 md:h-32 focus:border-[#FFD700] outline-none transition-colors"
                            placeholder="Add context to help the Brain helping you..."
                        />
                    </div>

                    {type === 'task' && (
                        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                            <div>
                                <label className="block text-[10px] uppercase tracking-wider text-gray-500 mb-2">Energy Requirement</label>
                                <select
                                    value={energyType}
                                    onChange={(e) => setEnergyType(e.target.value)}
                                    className="w-full bg-[#0a0a0a] border border-[#333] rounded-lg p-3 text-sm text-white focus:border-[#FFD700] outline-none transition-colors"
                                >
                                    <option value="">Auto-Detect (AI)</option>
                                    <option value="Deep">Deep (High Focus / Monk Mode)</option>
                                    <option value="Shallow">Shallow (Low Effort / Admin)</option>
                                </select>
                            </div>
                            <div>
                                <label className="block text-[10px] uppercase tracking-wider text-gray-500 mb-2">Target Project (Small Bet)</label>
                                <select
                                    value={smallBetId}
                                    onChange={(e) => setSmallBetId(e.target.value)}
                                    className="w-full bg-[#0a0a0a] border border-[#333] rounded-lg p-3 text-sm text-white focus:border-[#FFD700] outline-none transition-colors"
                                >
                                    <option value="">Standalone Task</option>
                                    {smallBets.map(bet => (
                                        <option key={bet.id} value={bet.id}>{bet.title}</option>
                                    ))}
                                </select>
                            </div>
                        </div>
                    )}

                    <div className="bg-[#1a1a1a] p-3 rounded-lg border border-gray-800 space-y-3">
                        <div className="flex items-center justify-between">
                            <label className="flex items-center gap-2 cursor-pointer group">
                                <input
                                    type="checkbox"
                                    checked={autoDecompose}
                                    onChange={(e) => setAutoDecompose(e.target.checked)}
                                    className="w-4 h-4 bg-black border-[#333] text-[#FFD700] rounded focus:ring-0"
                                />
                                <span className="text-[10px] uppercase font-bold text-gray-400 group-hover:text-[#FFD700] transition-colors">Smart Decomposition</span>
                            </label>
                            <span className="text-[10px] text-[#FFD700] animate-pulse">✨ AI Active</span>
                        </div>
                        <p className="text-[10px] text-gray-500 flex items-start gap-2">
                            <BrainCircuit size={14} className="text-[#FFD700] shrink-0 mt-0.5" />
                            <span>{autoDecompose ? "The Brain will break this into actionable 1-day missions." : "AI Priority & Quadrant evaluation active."}</span>
                        </p>
                    </div>

                    <button
                        type="submit"
                        disabled={loading}
                        className="w-full bg-[#FFD700] text-black font-black py-4 rounded-xl mt-4 hover:bg-[#ffed4a] transition-all disabled:opacity-50 flex items-center justify-center gap-2 active:scale-95 shadow-lg shadow-yellow-500/20"
                    >
                        {loading ? (
                            <>
                                <Loader2 className="animate-spin" size={18} />
                                <span className="text-sm">Consulting Strategy Brain...</span>
                            </>
                        ) : (
                            <span className="text-sm uppercase tracking-widest">{type === 'idea' ? 'Capture Idea' : 'Initiate Mission'}</span>
                        )}
                    </button>
                </form>
            </div>
        </div>
    );
};

export default CreateTaskModal;
