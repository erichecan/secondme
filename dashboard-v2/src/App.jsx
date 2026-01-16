import React, { useState, useEffect } from 'react';
import Sidebar from './components/Sidebar';
import TaskCard from './components/TaskCard';
import { motion, AnimatePresence } from 'framer-motion';
import { Plus, RefreshCw, Loader2 } from 'lucide-react';

function App() {
  const [activeTab, setActiveTab] = useState('ideas');
  const [items, setItems] = useState([]);
  const [loading, setLoading] = useState(false);

  // Fetch data from local backend
  const fetchData = async () => {
    setLoading(true);
    try {
      let type = 'idea';
      if (activeTab === 'tasks') type = 'task';
      if (activeTab === 'knowledge') type = 'bookmark';

      // If we are on Flow or Settings, maybe we fetch distinct data or nothing for now
      if (activeTab === 'flow' || activeTab === 'settings') {
        // Temporarily show ideas for flow layout demo
        type = 'idea';
      }

      // Cloud Brain URL
      const API_BASE = "https://secondme-brain-547318332290.us-central1.run.app";
      const res = await fetch(`${API_BASE}/api/inbox/${type}`);
      const data = await res.json();
      setItems(data.items || []);
    } catch (err) {
      console.error("Failed to fetch", err);
      // Fallback for demo if server offline
      setItems([]);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    if (['tasks', 'ideas', 'knowledge'].includes(activeTab)) {
      fetchData();
    }
  }, [activeTab]);

  return (
    <div className="flex h-screen w-full bg-black overflow-hidden relative font-mono">
      {/* Background Grid */}
      <div className="absolute inset-0 bg-[linear-gradient(rgba(20,20,20,0.5)_1px,transparent_1px),linear-gradient(90deg,rgba(20,20,20,0.5)_1px,transparent_1px)] bg-[size:40px_40px] pointer-events-none" />

      {/* Sidebar */}
      <Sidebar activeTab={activeTab} setActiveTab={setActiveTab} />

      {/* Main Content */}
      <main className="flex-1 h-full overflow-hidden flex flex-col relative z-10">
        {/* Header */}
        <header className="h-20 px-8 flex items-center justify-between border-b border-[#333] bg-black/50 backdrop-blur-sm">
          <div>
            <h2 className="text-3xl font-black text-white uppercase tracking-tighter">{activeTab}</h2>
            <p className="text-xs text-[#666] uppercase tracking-widest mt-1">Local Brain Node: Active</p>
          </div>
          <div className="flex gap-3">
            <button
              onClick={fetchData}
              className="p-2 rounded border border-[#333] text-gray-400 hover:text-[#FFD700] hover:border-[#FFD700] transition-colors"
            >
              <RefreshCw size={20} className={loading ? "animate-spin" : ""} />
            </button>
            <button className="flex items-center gap-2 px-6 py-2 bg-[#FFD700] hover:bg-[#E5C100] text-black rounded transition-colors font-bold uppercase text-sm tracking-wider">
              <Plus size={18} />
              <span>Create</span>
            </button>
          </div>
        </header>

        {/* Content Scroll View */}
        <div className="flex-1 overflow-y-auto p-8 custom-scrollbar">
          {loading ? (
            <div className="flex flex-col justify-center items-center h-64 text-[#FFD700]">
              <Loader2 className="animate-spin mb-2" size={32} />
              <span className="text-xs uppercase tracking-widest">Accessing Neural Core...</span>
            </div>
          ) : (
            <motion.div
              layout
              className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6"
            >
              <AnimatePresence>
                {items.length > 0 ? (
                  items.map((item, idx) => (
                    <TaskCard key={idx} task={item} />
                  ))
                ) : (
                  <div className="col-span-full flex flex-col items-center justify-center text-gray-500 py-20">
                    <div className="w-16 h-16 rounded border-2 border-dashed border-[#333] flex items-center justify-center mb-4">
                      <Plus size={24} className="opacity-50" />
                    </div>
                    <p className="uppercase tracking-widest text-xs">No data stream</p>
                    <p className="text-[10px] mt-2 text-[#444]">Check backend connection: http://localhost:8000</p>
                  </div>
                )}
              </AnimatePresence>
            </motion.div>
          )}
        </div>
      </main>
    </div>
  );
}

export default App;
