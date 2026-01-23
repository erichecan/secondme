import React, { useState, useEffect } from 'react';
import { Plus, Target, TrendingUp, AlertCircle, Loader2 } from 'lucide-react';

const SmallBetsView = ({ API_BASE, tasks = [] }) => {
    const [bets, setBets] = useState([]);
    const [loading, setLoading] = useState(true);
    const [showCreate, setShowCreate] = useState(false);
    const [newBetTitle, setNewBetTitle] = useState('');
    const [newBetDesc, setNewBetDesc] = useState('');

    const fetchBets = async () => {
        setLoading(true);
        try {
            const res = await fetch(`${API_BASE}/api/small-bets`);
            const data = await res.json();
            setBets(data.small_bets || []);
        } catch (err) {
            console.error(err);
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        fetchBets();
    }, []);

    const handleCreate = async (e) => {
        e.preventDefault();
        try {
            const res = await fetch(`${API_BASE}/api/small-bets`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ title: newBetTitle, description: newBetDesc })
            });
            if (res.ok) {
                setNewBetTitle('');
                setNewBetDesc('');
                setShowCreate(false);
                fetchBets();
            }
        } catch (err) {
            console.error(err);
        }
    };

    const updateStatus = async (id, status) => {
        try {
            await fetch(`${API_BASE}/api/small-bets/${id}`, {
                method: 'PATCH',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ status })
            });
            fetchBets();
        } catch (err) {
            console.error(err);
        }
    };

    const updateRevenue = async (id, currentRevenue) => {
        const val = prompt("Enter total revenue generated (¥):", currentRevenue);
        if (val === null) return;
        try {
            await fetch(`${API_BASE}/api/small-bets/${id}`, {
                method: 'PATCH',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ revenue_generated: parseInt(val) || 0 })
            });
            fetchBets();
        } catch (err) {
            console.error(err);
        }
    };

    const getStatusStyle = (status) => {
        switch (status) {
            case 'evaluating': return 'bg-blue-900/30 text-blue-400 border-blue-800';
            case 'validated': return 'bg-cyan-900/30 text-cyan-400 border-cyan-800';
            case 'building': return 'bg-yellow-900/30 text-yellow-400 border-yellow-800';
            case 'scaling': return 'bg-green-900/30 text-green-400 border-green-800';
            case 'killed': return 'bg-gray-900/30 text-gray-500 border-gray-800';
            default: return 'bg-gray-800 text-gray-400';
        }
    };

    return (
        <div className="space-y-8 pb-20">
            <div className="flex justify-between items-center bg-[#111] p-6 rounded-2xl border border-[#333]">
                <div>
                    <h3 className="text-xl font-bold text-white flex items-center gap-2">
                        <Target className="text-[#FFD700]" /> Small Bets Portfolio
                    </h3>
                    <p className="text-xs text-gray-500 mt-1 uppercase tracking-widest">Low Cost. High Leverage. Rapid Validation.</p>
                </div>
                <button
                    onClick={() => setShowCreate(!showCreate)}
                    className="bg-[#FFD700] text-black p-2 rounded-full hover:scale-105 transition-transform"
                >
                    <Plus size={24} />
                </button>
            </div>

            {showCreate && (
                <div className="bg-[#111] border border-yellow-500/30 p-6 rounded-2xl animate-in fade-in slide-in-from-top-4">
                    <form onSubmit={handleCreate} className="space-y-4">
                        <input
                            placeholder="Bet Name (e.g. SEO Automation Kit)"
                            className="w-full bg-black border border-[#333] p-3 rounded-lg text-white"
                            value={newBetTitle}
                            onChange={e => setNewBetTitle(e.target.value)}
                            required
                        />
                        <textarea
                            placeholder="Hypothesis: How will this make money? How will you test it?"
                            className="w-full bg-black border border-[#333] p-3 rounded-lg text-white h-24"
                            value={newBetDesc}
                            onChange={e => setNewBetDesc(e.target.value)}
                        />
                        <div className="flex justify-end gap-2">
                            <button type="button" onClick={() => setShowCreate(false)} className="px-4 py-2 text-gray-500">Cancel</button>
                            <button type="submit" className="bg-[#FFD700] text-black px-6 py-2 rounded-lg font-bold">Place Bet</button>
                        </div>
                    </form>
                </div>
            )}

            {loading ? (
                <div className="flex justify-center py-20"><Loader2 className="animate-spin text-[#FFD700]" size={40} /></div>
            ) : (
                <div className="grid grid-cols-1 gap-4">
                    {bets.map(bet => (
                        <div key={bet.id} className="bg-[#0a0a0a] border border-[#222] p-6 rounded-2xl hover:border-[#333] transition-colors group">
                            <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
                                <div className="flex-1">
                                    <div className="flex items-center gap-3 mb-2">
                                        <span className={`px-2 py-0.5 rounded text-[10px] font-bold uppercase border ${getStatusStyle(bet.status)}`}>
                                            {bet.status}
                                        </span>
                                        <h4 className="text-white font-bold text-lg">{bet.title}</h4>
                                    </div>
                                    <p className="text-gray-500 text-sm line-clamp-2 mb-4">{bet.description}</p>

                                    {/* Task Progress in Small Bets */}
                                    {(() => {
                                        const linkedTasks = tasks.filter(t => t.small_bet_id === bet.id);
                                        const doneTasks = linkedTasks.filter(t => t.status === 'done');
                                        if (linkedTasks.length === 0) return null;
                                        return (
                                            <div className="mb-4 max-w-xs">
                                                <div className="flex justify-between text-[10px] text-gray-400 mb-1 font-mono">
                                                    <span>Missions Progress</span>
                                                    <span>{doneTasks.length}/{linkedTasks.length}</span>
                                                </div>
                                                <div className="w-full h-1 bg-[#222] rounded-full overflow-hidden">
                                                    <div
                                                        className="h-full bg-[#FFD700] transition-all duration-500"
                                                        style={{ width: `${(doneTasks.length / linkedTasks.length) * 100}%` }}
                                                    ></div>
                                                </div>
                                            </div>
                                        );
                                    })()}

                                    <div className="flex gap-2 flex-wrap">
                                        {['evaluating', 'validated', 'building', 'scaling', 'killed'].map(s => (
                                            <button
                                                key={s}
                                                onClick={() => updateStatus(bet.id, s)}
                                                className={`text-[9px] px-2 py-1 rounded-full border transition-all ${bet.status === s ? 'bg-white/10 text-white' : 'text-gray-600 border-transparent hover:border-gray-800'}`}
                                            >
                                                {s.toUpperCase()}
                                            </button>
                                        ))}
                                    </div>
                                </div>

                                <div className="flex md:flex-col items-center md:items-end gap-4 border-t md:border-t-0 md:border-l border-[#222] pt-4 md:pt-0 md:pl-8">
                                    <div className="text-center md:text-right">
                                        <div className="text-[10px] text-gray-500 uppercase tracking-widest">Revenue</div>
                                        <div className="text-2xl font-black text-[#FFD700] cursor-pointer hover:scale-105 transition-transform" onClick={() => updateRevenue(bet.id, bet.revenue_generated)}>
                                            ¥{bet.revenue_generated.toLocaleString()}
                                        </div>
                                    </div>
                                    <button
                                        className="bg-[#222] text-gray-400 p-2 rounded-lg hover:text-white"
                                        onClick={() => updateRevenue(bet.id, bet.revenue_generated)}
                                    >
                                        <TrendingUp size={20} />
                                    </button>
                                </div>
                            </div>
                        </div>
                    ))}
                    {bets.length === 0 && !loading && (
                        <div className="text-center py-20 bg-[#0a0a0a] rounded-2xl border border-dashed border-[#333]">
                            <AlertCircle className="mx-auto text-gray-700 mb-4" size={48} />
                            <p className="text-gray-500">Zero active bets. Start small, bet early.</p>
                            <button onClick={() => setShowCreate(true)} className="text-[#FFD700] mt-4 font-bold">New Small Bet</button>
                        </div>
                    )}
                </div>
            )}
        </div>
    );
};

export default SmallBetsView;
