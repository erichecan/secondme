import React, { useState, useEffect } from 'react';
import Sidebar from './components/Sidebar';
import TaskCard from './components/TaskCard';
import TaskListView from './components/TaskListView';
import TaskKanbanView from './components/TaskKanbanView';
import CreateTaskModal from './components/CreateTaskModal';
import TaskDetailModal from './components/TaskDetailModal';
import FlowSession from './components/FlowSession';
import KnowledgeView from './components/KnowledgeView';
import SmallBetsView from './components/SmallBetsView';
import SkillsViewer from './components/SkillsViewer';
import { Loader2, Plus, LayoutGrid, List, Kanban, Target } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';

const App = () => {
  const [activeTab, setActiveTab] = useState(() => localStorage.getItem('secondme_active_tab') || 'ideas');

  useEffect(() => {
    localStorage.setItem('secondme_active_tab', activeTab);
  }, [activeTab]);

  const [viewMode, setViewMode] = useState('grid'); // grid, list, kanban
  const [items, setItems] = useState([]);
  const [smallBets, setSmallBets] = useState([]);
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
    if (activeTab === 'knowledge' || activeTab === 'flow' || activeTab === 'small-bets') {
      setItems([]);
      return;
    }

    setLoading(true);
    try {
      // 1. Fetch Small Bets for mapping
      const bRes = await fetch(`${API_BASE}/api/small-bets`);
      const bData = await bRes.json();
      setSmallBets(bData.small_bets || []);

      // 2. Fetch Tasks/Ideas
      let endpoint = '';
      if (activeTab === 'tasks') {
        endpoint = viewMode === 'kanban' ? `${API_BASE}/api/tasks?status=all` : `${API_BASE}/api/tasks`;
      } else if (activeTab === 'snoozed') {
        endpoint = `${API_BASE}/api/tasks?status=snoozed`;
      } else {
        endpoint = `${API_BASE}/api/inbox/idea`;
      }

      const res = await fetch(endpoint);
      const data = await res.json();
      setItems(data.tasks || data.items || []);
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

  const handleTaskReparent = async (taskId, newParentId) => {
    try {
      const res = await fetch(`${API_BASE}/api/tasks/${taskId}/status`, {
        method: 'PATCH',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ parent_id: newParentId })
      });
      if (res.ok) {
        fetchItems();
      }
    } catch (err) {
      console.error("Failed to reparent task:", err);
    }
  };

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

        {/* Energy Strategy Insight */}
        <div className="px-4 md:px-8 pt-4">
          {(() => {
            const hour = new Date().getHours();
            const isMorning = hour >= 6 && hour < 10;
            const isLateNight = hour >= 22 || hour < 2;

            const deepTasks = items.filter(t => t.energy_type === 'Deep' && t.status !== 'done');
            const shallowTasks = items.filter(t => t.energy_type === 'Shallow' && t.status !== 'done');

            if (isMorning) {
              return (
                <div className="bg-yellow-500/10 border border-yellow-500/20 p-4 rounded-xl flex items-center justify-between">
                  <div className="flex items-center gap-3">
                    <div className="bg-yellow-500 text-black p-2 rounded-lg animate-pulse">⚡</div>
                    <div>
                      <h3 className="text-yellow-500 font-bold text-sm uppercase tracking-wider">Monk Mode Active (Prime Time)</h3>
                      <p className="text-gray-400 text-xs mt-0.5">Focus on your {deepTasks.length} Deep Work missions. Sovereignty over morning hours is non-negotiable.</p>
                    </div>
                  </div>
                  {deepTasks.length > 0 && (
                    <button onClick={() => setSelectedTask(deepTasks[0])} className="hidden sm:block text-[10px] bg-yellow-500 text-black px-3 py-1.5 rounded font-black uppercase tracking-tighter">Enter Flow</button>
                  )}
                </div>
              );
            } else if (isLateNight) {
              return (
                <div className="bg-blue-500/10 border border-blue-500/20 p-4 rounded-xl flex items-center justify-between">
                  <div className="flex items-center gap-3">
                    <div className="bg-blue-500 text-white p-2 rounded-lg">🌙</div>
                    <div>
                      <h3 className="text-blue-400 font-bold text-sm uppercase tracking-wider">Evening Reflection / Shallow Operations</h3>
                      <p className="text-gray-400 text-xs mt-0.5">Energy is low. Batch your {shallowTasks.length} admin tasks or reflect on today's Small Bets.</p>
                    </div>
                  </div>
                </div>
              );
            }
            return null;
          })()}
        </div>

        <div className="flex-1 overflow-y-auto p-4 md:p-8 custom-scrollbar">
          {loading ? (
            <div className="flex flex-col justify-center items-center h-64 text-[#FFD700]">
              <Loader2 className="animate-spin mb-2" size={32} />
              <span className="text-[10px] md:text-xs uppercase tracking-widest">Accessing Neural Core...</span>
            </div>
          ) : (
            <>
              {activeTab === 'flow' && (
                <div className="text-center py-20">
                  <h3 className="text-2xl text-gray-500 font-light mb-2">Deep Work Engine</h3>
                  <p className="text-gray-600 mb-6">Select a task from "Tasks" to enter Flow Mode.</p>
                  <button onClick={() => setActiveTab('tasks')} className="text-[#FFD700] underline">Go to Tasks</button>
                </div>
              )}

              {activeTab === 'small-bets' && (
                <SmallBetsView API_BASE={API_BASE} tasks={items} />
              )}

              {activeTab === 'knowledge' && (
                <KnowledgeView />
              )}

              {activeTab === 'skills' && (
                <SkillsViewer />
              )}

              {(activeTab === 'tasks' || activeTab === 'snoozed') && (
                <>
                  {/* Nested Missions Hierarchy */}
                  <div className="space-y-8">
                    {/* Top Level Drop Zone */}
                    <div
                      onDragOver={(e) => {
                        e.preventDefault();
                        e.currentTarget.style.background = 'rgba(255, 215, 0, 0.05)';
                      }}
                      onDragLeave={(e) => {
                        e.currentTarget.style.background = 'transparent';
                      }}
                      onDrop={(e) => {
                        e.preventDefault();
                        e.currentTarget.style.background = 'transparent';
                        const draggedId = e.dataTransfer.getData('taskId');
                        if (draggedId) {
                          handleTaskReparent(draggedId, null);
                        }
                      }}
                      className="border-2 border-dashed border-[#222] rounded-xl p-4 text-center group hover:border-[#FFD700]/30 transition-all mb-4"
                    >
                      <p className="text-[10px] uppercase tracking-widest text-[#444] group-hover:text-[#FFD700]/50">Drop here to move to top-level</p>
                    </div>

                    {items.filter(i => !i.parent_id && i.status !== 'done').map((parent, idx) => {
                      const children = items.filter(child => String(child.parent_id) === String(parent.id) && child.status !== 'done');

                      return (
                        <div key={parent.id || idx} className="space-y-4">
                          {/* Parent Card */}
                          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                            <TaskCard
                              item={parent}
                              allTasks={items}
                              smallBets={smallBets}
                              onReparent={handleTaskReparent}
                              onClick={(task) => setSelectedTask(task)}
                            />
                          </div>

                          {/* Children Container */}
                          {children.length > 0 && (
                            <div className="pl-6 md:pl-10 space-y-4 border-l border-[#222] ml-4 md:ml-6 py-2">
                              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                                {children.map((child, cIdx) => (
                                  <TaskCard
                                    key={child.id || cIdx}
                                    item={child}
                                    allTasks={items}
                                    smallBets={smallBets}
                                    isSubtask={true}
                                    onReparent={handleTaskReparent}
                                    onClick={(task) => setSelectedTask(task)}
                                  />
                                ))}
                              </div>
                            </div>
                          )}
                        </div>
                      );
                    })}
                  </div>

                  {/* Completed Today Section */}
                  {items.filter(i => {
                    if (i.status !== 'done') return false;
                    if (!i.completed_at) return false;
                    const compDate = new Date(i.completed_at);
                    const now = new Date();
                    const isSameDay = compDate.toDateString() === now.toDateString();
                    const isLast24h = (now - compDate) < 24 * 60 * 60 * 1000;
                    return isSameDay || isLast24h;
                  }).length > 0 && (
                      <div className="mt-12 mb-20">
                        <h4 className="text-[10px] uppercase tracking-[0.2em] text-green-500/50 mb-4 flex items-center gap-2">
                          <span className="w-8 h-[1px] bg-green-500/20"></span> Completed Today
                        </h4>
                        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 opacity-60">
                          {items
                            .filter(i => {
                              if (i.status !== 'done') return false;
                              if (!i.completed_at) return false;
                              const compDate = new Date(i.completed_at);
                              const now = new Date();
                              const isSameDay = compDate.toDateString() === now.toDateString();
                              const isLast24h = (now - compDate) < 24 * 60 * 60 * 1000;
                              return isSameDay || isLast24h;
                            })
                            .map((item, idx) => (
                              <TaskCard
                                key={item.id || idx}
                                item={item}
                                smallBets={smallBets}
                                allTasks={items}
                                onClick={(task) => setSelectedTask(task)}
                              />
                            ))}
                        </div>
                      </div>
                    )}
                </>
              )}

              {/* Ideas Tab */}
              {activeTab === 'ideas' && (
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                  {items.map((item, idx) => (
                    <TaskCard
                      key={item.id || idx}
                      item={item}
                      smallBets={smallBets}
                      allTasks={items}
                      onClick={(task) => setSelectedTask(task)}
                    />
                  ))}
                </div>
              )}
            </>
          )}
        </div>
      </main>

      {/* Modals placed outside main for better layering */}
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
          allTasks={items}
          smallBets={smallBets}
          onClose={() => setSelectedTask(null)}
          onUpdate={fetchItems}
          onStartFlow={(task) => setFlowTask(task)}
        />
      )}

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
