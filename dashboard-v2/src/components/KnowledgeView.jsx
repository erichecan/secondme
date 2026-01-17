import React, { useState, useEffect } from 'react';
import { ExternalLink, Sparkles, Clock, Archive } from 'lucide-react';
import { motion } from 'framer-motion';

const KnowledgeView = () => {
    const [items, setItems] = useState([]);
    const [loading, setLoading] = useState(true);

    // Cloud Brain URL
    const API_BASE = window.location.hostname === 'localhost'
        ? 'http://localhost:8000'
        : 'https://secondme-brain-547318332290.us-central1.run.app';

    useEffect(() => {
        fetchItems();
    }, []);

    const fetchItems = async () => {
        try {
            const res = await fetch(`${API_BASE}/api/knowledge`);
            const data = await res.json();
            setItems(data.items || []);
        } catch (e) {
            console.error(e);
        } finally {
            setLoading(false);
        }
    };

    const processItem = async (id) => {
        // Optimistic Update
        setItems(prev => prev.map(item => item.id === id ? { ...item, _processing: true } : item));

        try {
            const res = await fetch(`${API_BASE}/api/knowledge/${id}/process`, { method: 'POST' });
            const data = await res.json();
            setItems(prev => prev.map(item =>
                item.id === id ? { ...item, status: 'processed', summary: data.summary, _processing: false } : item
            ));
        } catch (e) {
            alert("AI Processing Failed");
            setItems(prev => prev.map(item => item.id === id ? { ...item, _processing: false } : item));
        }
    };

    return (
        <div className="p-4">
            {/* Masonry Grid Simulation using CSS Columns */}
            <div className="columns-1 md:columns-2 lg:columns-3 xl:columns-4 gap-4 space-y-4">
                {items.map((item) => (
                    <motion.div
                        layout
                        key={item.id}
                        initial={{ opacity: 0, y: 20 }}
                        animate={{ opacity: 1, y: 0 }}
                        className="break-inside-avoid bg-[#111] border border-[#333] rounded-xl overflow-hidden hover:border-[#555] transition-colors group relative"
                    >
                        {/* Header / Source */}
                        <div className="p-4">
                            <div className="flex justify-between items-start mb-2">
                                <span className="text-[10px] text-gray-500 uppercase tracking-widest bg-[#222] px-2 py-0.5 rounded">
                                    {item.source || 'Web'}
                                </span>
                                <a href={item.content} target="_blank" rel="noopener noreferrer" className="text-gray-500 hover:text-white">
                                    <ExternalLink size={14} />
                                </a>
                            </div>

                            {/* Content (Link) */}
                            <h3 className="text-white font-medium text-sm leading-relaxed mb-3 line-clamp-3 hover:text-blue-400 cursor-pointer">
                                {item.content}
                            </h3>

                            {/* AI Summary Section */}
                            {item.status === 'processed' ? (
                                <div className="bg-blue-900/10 border border-blue-900/30 rounded p-3 text-xs text-blue-200 mt-2">
                                    <div className="flex items-center gap-1 mb-1 text-blue-400 font-bold">
                                        <Sparkles size={12} />
                                        AI Insight
                                    </div>
                                    <div className="whitespace-pre-wrap opacity-90">{item.summary || "Summary generated."}</div>
                                </div>
                            ) : (
                                <div className="mt-3 flex gap-2">
                                    <button
                                        onClick={() => processItem(item.id)}
                                        disabled={item._processing}
                                        className="flex-1 flex items-center justify-center gap-2 bg-[#222] hover:bg-[#333] text-gray-300 text-xs py-2 rounded transition-colors disabled:opacity-50"
                                    >
                                        {item._processing ? (
                                            <Sparkles size={14} className="animate-spin text-[#FFD700]" />
                                        ) : (
                                            <>
                                                <Sparkles size={14} className="text-[#FFD700]" />
                                                Analyze
                                            </>
                                        )}
                                    </button>
                                </div>
                            )}
                        </div>

                        {/* Footer */}
                        <div className="bg-[#0a0a0a] px-4 py-2 border-t border-[#222] flex justify-between items-center">
                            <span className="text-[10px] text-gray-600 flex items-center gap-1">
                                <Clock size={10} />
                                {new Date(item.timestamp || item.created_at).toLocaleDateString()}
                            </span>
                            <button className="text-gray-600 hover:text-red-500" title="Archive">
                                <Archive size={14} />
                            </button>
                        </div>

                    </motion.div>
                ))}
            </div>

            {items.length === 0 && !loading && (
                <div className="text-center py-20 text-gray-500">
                    <div className="mb-4">📭</div>
                    Reading Room is empty. <br />Save articles via Chrome Extension.
                </div>
            )}
        </div>
    );
};

export default KnowledgeView;
