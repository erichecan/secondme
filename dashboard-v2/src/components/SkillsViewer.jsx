import React, { useState, useEffect, useMemo } from 'react';
import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import { Search, Book, Terminal, Edit2, RotateCw, Check, X, AlertCircle } from 'lucide-react';

const API_BASE = window.location.hostname === 'localhost'
    ? 'http://localhost:8000'
    : 'https://secondme-brain-547318332290.us-central1.run.app';

const SkillsViewer = () => {
    const [skillsData, setSkillsData] = useState([]);
    const [selectedSkillId, setSelectedSkillId] = useState(null);
    const [searchTerm, setSearchTerm] = useState('');
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);
    const [regenerating, setRegenerating] = useState(false);

    // Editing State
    const [editingSkillId, setEditingSkillId] = useState(null);
    const [editAliasValue, setEditAliasValue] = useState("");

    const fetchSkills = async () => {
        setLoading(true);
        try {
            const res = await fetch(`${API_BASE}/api/skills`);
            const data = await res.json();
            setSkillsData(data.skills || []);
            if (!selectedSkillId && data.skills && data.skills.length > 0) {
                setSelectedSkillId(data.skills[0].id);
            }
        } catch (err) {
            console.error("Failed to fetch skills:", err);
            setError("Failed to load skills.");
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        fetchSkills();
    }, []);

    const handleRegenerate = async () => {
        setRegenerating(true);
        try {
            const res = await fetch(`${API_BASE}/api/skills/refresh`, { method: 'POST' });
            if (res.ok) {
                await fetchSkills();
            }
        } catch (err) {
            console.error("Regeneration failed:", err);
            alert("Failed to regenerate skills.");
        } finally {
            setRegenerating(false);
        }
    };

    const startEditing = (skill) => {
        setEditingSkillId(skill.id);
        setEditAliasValue(skill.alias || "");
    };

    const cancelEditing = () => {
        setEditingSkillId(null);
        setEditAliasValue("");
    };

    const saveAlias = async (skillId) => {
        try {
            const res = await fetch(`${API_BASE}/api/skills/${skillId}/alias`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ alias: editAliasValue })
            });
            if (res.ok) {
                // Optimistic update
                setSkillsData(prev => prev.map(s =>
                    s.id === skillId ? { ...s, alias: editAliasValue } : s
                ));
                setEditingSkillId(null);
            } else {
                alert("Failed to save alias.");
            }
        } catch (err) {
            console.error(err);
            alert("Error saving alias.");
        }
    };

    const filteredSkills = useMemo(() => {
        return skillsData.filter(skill =>
            skill.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
            (skill.description && skill.description.toLowerCase().includes(searchTerm.toLowerCase()))
        );
    }, [skillsData, searchTerm]);

    const selectedSkill = useMemo(() => {
        return skillsData.find(s => s.id === selectedSkillId) || null;
    }, [skillsData, selectedSkillId]);

    return (
        <div className="flex h-screen bg-gray-50 text-gray-900 font-sans overflow-hidden">
            {/* Sidebar */}
            <div className="w-96 border-r border-gray-200 bg-white flex flex-col shadow-sm z-10 flex-shrink-0">
                <div className="p-4 border-b border-gray-100 bg-gray-50/50">
                    <div className="flex items-center justify-between mb-2">
                        <h2 className="text-xl font-bold flex items-center gap-2 text-indigo-600">
                            <Terminal className="w-5 h-5" />
                            Agent Skills
                        </h2>
                        <button
                            onClick={handleRegenerate}
                            disabled={regenerating}
                            className="text-xs flex items-center gap-1 text-gray-500 hover:text-indigo-600 transition-colors"
                            title="Regenerate workflow aliases for new skills"
                        >
                            <RotateCw className={`w-3.5 h-3.5 ${regenerating ? 'animate-spin' : ''}`} />
                            {regenerating ? 'Syncing...' : 'Sync'}
                        </button>
                    </div>
                    <p className="text-xs text-gray-500">
                        {skillsData.length} skills installed. Manage slash commands below.
                    </p>
                </div>

                <div className="p-3">
                    <div className="relative">
                        <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 w-4 h-4 text-gray-400" />
                        <input
                            type="text"
                            placeholder="Search skills..."
                            className="w-full pl-9 pr-3 py-2 bg-white border border-gray-200 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-transparent transition-all shadow-sm"
                            value={searchTerm}
                            onChange={(e) => setSearchTerm(e.target.value)}
                        />
                    </div>
                </div>

                <div className="flex-1 overflow-y-auto p-2 space-y-1 scrollbar-thin scrollbar-thumb-gray-200">
                    {loading && (
                        <div className="text-center py-8 text-gray-400 text-sm animate-pulse">
                            Loading skills...
                        </div>
                    )}

                    {filteredSkills.map(skill => (
                        <div
                            key={skill.id}
                            className={`w-full text-left rounded-lg text-sm transition-all duration-200 group relative border ${selectedSkillId === skill.id
                                    ? 'bg-indigo-50 border-indigo-200 shadow-sm'
                                    : 'bg-white border-transparent hover:bg-gray-50 hover:border-gray-100'
                                }`}
                        >
                            {/* Card Content */}
                            <div
                                className="px-3 py-3 cursor-pointer"
                                onClick={() => setSelectedSkillId(skill.id)}
                            >
                                <div className="flex items-center justify-between mb-1">
                                    <span className={`font-medium ${selectedSkillId === skill.id ? 'text-indigo-700' : 'text-gray-700'}`}>
                                        {skill.name}
                                    </span>
                                </div>

                                {/* Alias Display / Edit Mode */}
                                <div className="flex items-center justify-between mt-1 h-6">
                                    {editingSkillId === skill.id ? (
                                        <div className="flex items-center gap-1 w-full" onClick={e => e.stopPropagation()}>
                                            <span className="text-gray-400 font-mono text-xs">/</span>
                                            <input
                                                type="text"
                                                className="flex-1 h-6 text-xs border border-indigo-300 rounded px-1 font-mono focus:outline-none focus:ring-1 focus:ring-indigo-500"
                                                value={editAliasValue}
                                                onChange={(e) => setEditAliasValue(e.target.value)}
                                                autoFocus
                                                onKeyDown={(e) => {
                                                    if (e.key === 'Enter') saveAlias(skill.id);
                                                    if (e.key === 'Escape') cancelEditing();
                                                }}
                                            />
                                            <button onClick={() => saveAlias(skill.id)} className="text-green-600 p-0.5 hover:bg-green-50 rounded"><Check size={14} /></button>
                                            <button onClick={cancelEditing} className="text-red-500 p-0.5 hover:bg-red-50 rounded"><X size={14} /></button>
                                        </div>
                                    ) : (
                                        <div className="flex items-center justify-between w-full">
                                            {skill.alias ? (
                                                <div className="flex items-center gap-1.5 bg-gray-100 px-1.5 py-0.5 rounded text-xs font-mono text-gray-600 border border-gray-200">
                                                    <Terminal size={10} className="text-gray-400" />
                                                    <span>/{skill.alias}</span>
                                                </div>
                                            ) : (
                                                <span className="text-[10px] text-gray-400 italic">No alias</span>
                                            )}

                                            <button
                                                onClick={(e) => {
                                                    e.stopPropagation();
                                                    startEditing(skill);
                                                }}
                                                className={`p-1 rounded text-gray-400 hover:text-indigo-600 hover:bg-indigo-50 transition-opacity ${selectedSkillId === skill.id ? 'opacity-100' : 'opacity-0 group-hover:opacity-100'}`}
                                                title="Edit Slash Command"
                                            >
                                                <Edit2 size={12} />
                                            </button>
                                        </div>
                                    )}
                                </div>
                            </div>
                        </div>
                    ))}

                    {!loading && filteredSkills.length === 0 && (
                        <div className="text-center py-8 text-gray-400 text-sm flex flex-col items-center">
                            <AlertCircle size={24} className="mb-2 opacity-20" />
                            No skills found
                        </div>
                    )}
                </div>
            </div>

            {/* Main Content */}
            <div className="flex-1 flex flex-col overflow-hidden bg-white">
                {selectedSkill ? (
                    <>
                        {/* Header */}
                        <div className="border-b border-gray-100 p-6 bg-white shrink-0">
                            <div className="flex items-start justify-between">
                                <div>
                                    <h1 className="text-2xl font-bold text-gray-900 mb-2">{selectedSkill.name}</h1>
                                    <p className="text-gray-600 text-sm max-w-2xl leading-relaxed">
                                        {selectedSkill.description || "No description provided."}
                                    </p>
                                </div>
                                <div className="text-right">
                                    <div className="bg-gray-50 px-3 py-1.5 rounded-md border border-gray-100 text-xs font-mono text-gray-500 truncate max-w-xs mb-2" title={selectedSkill.path}>
                                        {selectedSkill.id}
                                    </div>
                                    {selectedSkill.alias && (
                                        <div className="inline-flex items-center gap-2 px-3 py-1 bg-indigo-50 text-indigo-700 rounded-full text-sm font-medium border border-indigo-100">
                                            <Terminal size={14} />
                                            /{selectedSkill.alias}
                                        </div>
                                    )}
                                </div>
                            </div>
                        </div>

                        {/* Markdown Viewer */}
                        <div className="flex-1 overflow-y-auto p-8 max-w-5xl mx-auto w-full">
                            <div className="markdown-body prose prose-slate prose-indigo max-w-none">
                                <ReactMarkdown
                                    remarkPlugins={[remarkGfm]}
                                    components={{
                                        h1: ({ node, ...props }) => <h1 className="text-2xl font-bold mt-8 mb-4 border-b border-gray-100 pb-2 text-gray-900" {...props} />,
                                        h2: ({ node, ...props }) => <h2 className="text-xl font-bold mt-6 mb-3 text-gray-800" {...props} />,
                                        h3: ({ node, ...props }) => <h3 className="text-lg font-semibold mt-4 mb-2 text-gray-800" {...props} />,
                                        ul: ({ node, ...props }) => <ul className="list-disc pl-5 my-3 space-y-1 text-gray-700" {...props} />,
                                        ol: ({ node, ...props }) => <ol className="list-decimal pl-5 my-3 space-y-1 text-gray-700" {...props} />,
                                        li: ({ node, ...props }) => <li className="pl-1" {...props} />,
                                        a: ({ node, ...props }) => <a className="text-indigo-600 hover:text-indigo-800 underline decoration-indigo-200 hover:decoration-indigo-600 transition-colors" {...props} />,
                                        blockquote: ({ node, ...props }) => <blockquote className="border-l-4 border-indigo-200 pl-4 py-1 my-4 bg-gray-50 text-gray-600 italic rounded-r" {...props} />,
                                        code: ({ node, inline, className, children, ...props }) => {
                                            return inline ? (
                                                <code className="bg-gray-100 text-pink-600 px-1.5 py-0.5 rounded text-sm font-mono border border-gray-200" {...props}>
                                                    {children}
                                                </code>
                                            ) : (
                                                <div className="relative group my-4">
                                                    <pre className="bg-gray-900 text-gray-100 p-4 rounded-xl overflow-x-auto text-sm font-mono leading-relaxed shadow-lg ring-1 ring-gray-900/5" {...props}>
                                                        {children}
                                                    </pre>
                                                </div>
                                            )
                                        },
                                        table: ({ node, ...props }) => <div className="overflow-x-auto my-6 rounded-lg border border-gray-200 shadow-sm"><table className="min-w-full divide-y divide-gray-200" {...props} /></div>,
                                        thead: ({ node, ...props }) => <thead className="bg-gray-50" {...props} />,
                                        tbody: ({ node, ...props }) => <tbody className="bg-white divide-y divide-gray-200" {...props} />,
                                        tr: ({ node, ...props }) => <tr className="hover:bg-gray-50 transition-colors" {...props} />,
                                        th: ({ node, ...props }) => <th className="px-6 py-3 text-left text-xs font-semibold text-gray-500 uppercase tracking-wider" {...props} />,
                                        td: ({ node, ...props }) => <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-700" {...props} />,
                                        img: ({ node, ...props }) => <img className="rounded-lg shadow-md max-w-full my-4 border border-gray-100" {...props} />,
                                        p: ({ node, ...props }) => <p className="leading-7 text-gray-700 mb-4" {...props} />
                                    }}
                                >
                                    {selectedSkill.content}
                                </ReactMarkdown>
                            </div>
                        </div>
                    </>
                ) : (
                    <div className="flex-1 flex flex-col items-center justify-center text-gray-400">
                        <Book className="w-16 h-16 mb-4 opacity-20" />
                        <p className="text-lg">Select a skill to view documentation</p>
                    </div>
                )}
            </div>
        </div>
    );
};

export default SkillsViewer;
