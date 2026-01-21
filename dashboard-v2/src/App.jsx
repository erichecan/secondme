import React, { useState, useEffect } from 'react';
import Sidebar from './components/Sidebar';
import TaskCard from './components/TaskCard';
import TaskListView from './components/TaskListView';
import TaskKanbanView from './components/TaskKanbanView';
import CreateTaskModal from './components/CreateTaskModal';
import TaskDetailModal from './components/TaskDetailModal';
import FlowSession from './components/FlowSession';
import KnowledgeView from './components/KnowledgeView';
import { Loader2, Plus, LayoutGrid, List, Kanban } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';

const App = () => {
  const [activeTab, setActiveTab] = useState(() => localStorage.getItem('secondme_active_tab') || 'ideas');

  useEffect(() => {
    localStorage.setItem('secondme_active_tab', activeTab);
  }, [activeTab]);
  const [viewMode, setViewMode] = useState('grid'); // grid, list, kanban
  const [items, setItems] = useState([]);
  const [loading, setLoading] = useState(false);

  // Cloud Brain URL
  const API_BASE = window.location.hostname === 'localhost'
    ? 'http://localhost:8000'
    : 'https://secondme-brain-547318332290.us-central1.run.app';

  // Modal States
  const [showCreateModal, setShowCreateModal] = useState(false);
  const [selectedTask, setSelectedTask] = useState(null);
  const [flowTask, setFlowTask] = useState(null);

  const fetchItems = async () => {
    // If activeTab is 'knowledge', we don't need to fetch standard items here, 
    // KnowledgeView handles its own fetching. But let's keeping consistent pattern if possible.
    // Actually, KnowledgeView self-fetches. So we can skip fetching if tab is knowledge.
    if (activeTab === 'knowledge' || activeTab === 'flow') {
      setItems([]);
      return;
    }

    setLoading(true);
    try {
      let endpoint = '';
      if (activeTab === 'tasks') {
        // For Kanban, we want to see 'Done' tasks too.
        if (viewMode === 'kanban') {
          endpoint = `${API_BASE}/api/tasks?status=all`;
        } else {
          endpoint = `${API_BASE}/api/tasks`; // Default: pending + in_progress
        }
      } else if (activeTab === 'snoozed') {
        endpoint = `${API_BASE}/api/tasks?status=snoozed`;
      } else {
        // Legacy fallback for ideas
        endpoint = `${API_BASE}/api/inbox/idea`;
      }

      const res = await fetch(endpoint);
      const data = await res.json();

      // Normalize data structure
      let fetchedItems = [];
      if (data.tasks) fetchedItems = data.tasks;
      else if (data.items) fetchedItems = data.items;

      setItems(fetchedItems || []);
    } catch (err) {
      console.error(err);
      setItems([]);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchItems();
  }, [activeTab, viewMode]);

  return (
    <div className="flex flex-col md:flex-row h-screen w-full bg-black overflow-hidden relative font-mono">
      {/* Background Grid */}
      <div className="absolute inset-0 bg-[linear-gradient(rgba(20,20,20,0.5)_1px,transparent_1px),linear-gradient(90deg,rgba(20,20,20,0.5)_1px,transparent_1px)] bg-[size:40px_40px] pointer-events-none" />

      <Sidebar activeTab={activeTab} setActiveTab={setActiveTab} />

      <main className="flex-1 h-full overflow-hidden flex flex-col relative z-10 mb-20 md:mb-0">
        <header className="h-16 md:h-20 px-4 md:px-8 flex items-center justify-between border-b border-[#333] bg-black/50 backdrop-blur-sm">
          <div className="flex flex-col">
            <h2 className="text-white text-sm md:text-lg font-bold uppercase tracking-widest leading-none">
              {activeTab}
            </h2>
            <p className="text-[#555] text-[10px] hidden sm:block">System Status: <span className="text-green-500">Online</span></p>
          </div>

          <div className="flex items-center gap-2 md:gap-4">
            {/* View Switcher */}
            {activeTab === 'tasks' && (
              <div className="hidden sm:flex bg-[#111] rounded-lg p-1 border border-[#333] mr-2">
                <button
                  onClick={() => setViewMode('grid')}
                  className={`p-1 md:p-1.5 rounded transition-all ${viewMode === 'grid' ? 'bg-[#333] text-white' : 'text-gray-500 hover:text-gray-300'}`}
                  title="Grid View"
                >
                  <LayoutGrid size={14} />
                </button>
                <button
                  onClick={() => setViewMode('list')}
                  className={`p-1 md:p-1.5 rounded transition-all ${viewMode === 'list' ? 'bg-[#333] text-white' : 'text-gray-500 hover:text-gray-300'}`}
                  title="List View"
                >
                  <List size={14} />
                </button>
                <button
                  onClick={() => setViewMode('kanban')}
                  className={`p-1 md:p-1.5 rounded transition-all ${viewMode === 'kanban' ? 'bg-[#333] text-white' : 'text-gray-500 hover:text-gray-300'}`}
                  title="Kanban Board"
                >
                  <Kanban size={14} />
                </button>
              </div>
            )}

            {/* Only show Create button for Tasks for now, valid for Ideas later too */}
            {(activeTab === 'tasks' || activeTab === 'ideas' || activeTab === 'snoozed') && (
              <button
                onClick={() => setShowCreateModal(true)}
                className="flex items-center gap-1 md:gap-2 bg-[#FFD700] text-black px-3 md:px-4 py-1.5 md:py-2 rounded text-xs md:text-sm font-bold hover:bg-[#ffed4a] transition-colors shadow-[0_0_15px_rgba(255,215,0,0.2)]"
              >
                <Plus size={14} />
                <span className="hidden xs:inline">Create</span>
              </button>
            )}

            <div className="w-8 h-8 md:w-10 md:h-10 rounded-full bg-[#222] border border-[#333] flex items-center justify-center text-gray-400 text-xs md:text-base">
              E
            </div>
          </div>
        </header>

        <div className="flex-1 overflow-y-auto p-4 md:p-8 custom-scrollbar">
          {loading ? (
            <div className="flex flex-col justify-center items-center h-64 text-[#FFD700]">
              <Loader2 className="animate-spin mb-2" size={32} />
              <span className="text-[10px] md:text-xs uppercase tracking-widest">Accessing Neural Core...</span>
            </div>
          ) : (
            <>
              {/* Placeholders for Future Modules */}
              {activeTab === 'flow' && (
                <div className="text-center py-20">
                  {/* Flow Tab Landing - Could show history or active flow button */}
                  <h3 className="text-2xl text-gray-500 font-light mb-2">Deep Work Engine</h3>
                  <p className="text-gray-600 mb-6">Select a task from "Tasks" to enter Flow Mode.</p>
                  <button onClick={() => setActiveTab('tasks')} className="text-[#FFD700] underline">Go to Tasks</button>
                </div>
              )}

              {activeTab === 'knowledge' && (
                <KnowledgeView />
              )}

              {/* Views */}
              {(activeTab === 'tasks' || activeTab === 'snoozed') && (
                <>
                  {viewMode === 'grid' && (
                    <AnimatePresence>
                      <motion.div layout className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                        {items.map((item, idx) => (
                          <TaskCard
                            key={item.id || idx}
                            item={item}
                            onClick={(task) => setSelectedTask(task)}
                          />
                        ))}
                      </motion.div>
                    </AnimatePresence>
                  )}
                  {viewMode === 'list' && (
                    <TaskListView items={items} onSelectTask={setSelectedTask} />
                  )}
                  {viewMode === 'kanban' && (
                    <div className="h-full">
                      <TaskKanbanView items={items} onSelectTask={setSelectedTask} />
                    </div>
                  )}
                </>
              )}

              {/* Ideas */}
              {activeTab === 'ideas' && (
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                  {items.map((item, idx) => (
                    <TaskCard
                      key={item.id || idx}
                      item={item}
                      onClick={(task) => setSelectedTask(task)}
                    />
                  ))}
                </div>
              )}
            </>
          )}
        </div>
      </main>

      {/* Modals */}
      {showCreateModal && (
        <CreateTaskModal
          onClose={() => setShowCreateModal(false)}
          onTaskCreated={fetchItems}
          defaultType={activeTab === 'ideas' ? 'idea' : 'task'}
        />
      )}

      {selectedTask && (
        <TaskDetailModal
          task={selectedTask}
          onClose={() => setSelectedTask(null)}
          onUpdate={fetchItems}
          onStartFlow={(task) => setFlowTask(task)}
        />
      )}

      {/* Flow Session Overlay */}
      {flowTask && (
        <FlowSession
          task={flowTask}
          onClose={() => setFlowTask(null)}
          API_BASE={API_BASE}
        />
      )}

    </div>
  );
};

export default App;
