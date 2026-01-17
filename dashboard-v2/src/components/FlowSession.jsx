import React, { useState, useEffect } from 'react';
import { X, Play, Square, Maximize2, Minimize2, CheckCircle, BrainCircuit } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';

const FlowSession = ({ task, onClose, API_BASE }) => {
    // Session State
    const [timeLeft, setTimeLeft] = useState(25 * 60); // 25 minutes default
    const [isActive, setIsActive] = useState(false);
    const [isPaused, setIsPaused] = useState(false);
    const [mode, setMode] = useState('setup'); // setup, focused, reflection

    // Zen Music State
    const [soundEnabled, setSoundEnabled] = useState(true);
    const [currentSound, setCurrentSound] = useState('rain'); // rain, cafe, off
    const initialVolume = 0.5;

    // Hardcoded Assets (Google Actions Public Domain)
    const SOUNDS = {
        rain: "https://actions.google.com/sounds/v1/weather/rain_heavy_loud.ogg",
        cafe: "https://actions.google.com/sounds/v1/ambiences/coffee_shop.ogg",
        off: null
    };

    // Core Values (Mock - normally fetched from L4)
    const coreValue = "Mastery & Sovereignty";

    // Timer Logic
    useEffect(() => {
        let interval = null;
        if (isActive && !isPaused && timeLeft > 0) {
            interval = setInterval(() => {
                setTimeLeft(timeLeft => timeLeft - 1);
            }, 1000);
        } else if (timeLeft === 0 && isActive) {
            // Timer finished
            setIsActive(false);
            setMode('reflection');
            // Play success sound?
        }
        return () => clearInterval(interval);
    }, [isActive, isPaused, timeLeft]);

    // Audio Logic
    useEffect(() => {
        const audio = document.getElementById('zen-audio');
        if (!audio) return;

        if (isActive && !isPaused && soundEnabled && currentSound !== 'off') {
            audio.volume = 0;
            audio.play().then(() => {
                // Fade In
                const fade = setInterval(() => {
                    if (audio.volume < initialVolume) {
                        audio.volume = Math.min(initialVolume, audio.volume + 0.05);
                    } else {
                        clearInterval(fade);
                    }
                }, 200);
            }).catch(e => console.log("Audio play failed:", e));
        } else {
            // Fade Out and Pause
            const fade = setInterval(() => {
                if (audio.volume > 0.05) {
                    audio.volume -= 0.05;
                } else {
                    audio.pause();
                    clearInterval(fade);
                }
            }, 100);
        }
    }, [isActive, isPaused, soundEnabled, currentSound]);

    const formatTime = (seconds) => {
        const mins = Math.floor(seconds / 60);
        const secs = seconds % 60;
        return `${mins.toString().padStart(2, '0')}:${secs.toString().padStart(2, '0')}`;
    };

    const startSession = () => {
        setMode('focused');
        setIsActive(true);
        setIsPaused(false);
        // Request Fullscreen
        document.documentElement.requestFullscreen().catch((e) => console.log(e));
    };

    const endSession = async () => {
        // Exit Fullscreen
        if (document.fullscreenElement) {
            document.exitFullscreen().catch((e) => console.log(e));
        }

        // Log session to backend
        const duration = Math.floor((25 * 60 - timeLeft) / 60); // Approximate
        if (duration > 0) {
            try {
                await fetch(`${API_BASE}/api/work-sessions`, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        task_id: task.id,
                        duration_minutes: duration,
                        notes: "Flow Session completed."
                    })
                });
            } catch (e) {
                console.error("Failed to log session", e);
            }
        }
        onClose();
    };

    return (
        <div className="fixed inset-0 z-[100] bg-black text-white flex flex-col items-center justify-center font-mono">
            {/* Background Ambience */}
            <div className="absolute inset-0 bg-[radial-gradient(circle_at_center,_var(--tw-gradient-stops))] from-blue-900/20 via-black to-black pointer-events-none" />

            {/* Audio Element */}
            <audio id="zen-audio" src={SOUNDS[currentSound]} loop />

            <AnimatePresence mode="wait">

                {/* SETUP MODE */}
                {mode === 'setup' && (
                    <motion.div
                        key="setup"
                        initial={{ opacity: 0, y: 20 }}
                        animate={{ opacity: 1, y: 0 }}
                        exit={{ opacity: 0, y: -20 }}
                        className="text-center max-w-2xl px-6 relative z-10"
                    >
                        <div className="mb-8">
                            <span className="text-[#FFD700] text-xs uppercase tracking-[0.3em]">Monk  Mode</span>
                        </div>

                        <h2 className="text-4xl font-bold mb-6 text-white">{task.title}</h2>
                        <p className="text-gray-400 mb-12 text-lg">
                            "Is this the highest leverage task you could be doing right now to serve
                            <span className="text-blue-400 mx-2">{coreValue}</span>?"
                        </p>

                        <div className="mb-8 flex justify-center gap-4">
                            <span className="text-gray-500 text-sm">Sonic Architecture:</span>
                            <button onClick={() => setCurrentSound('rain')} className={`text-xs ${currentSound === 'rain' ? 'text-blue-400' : 'text-gray-600'}`}>RAIN</button>
                            <button onClick={() => setCurrentSound('cafe')} className={`text-xs ${currentSound === 'cafe' ? 'text-yellow-400' : 'text-gray-600'}`}>CAFE</button>
                            <button onClick={() => setCurrentSound('off')} className={`text-xs ${currentSound === 'off' ? 'text-red-400' : 'text-gray-600'}`}>OFF</button>
                        </div>

                        <button
                            onClick={startSession}
                            className="bg-white text-black px-12 py-4 rounded-full font-bold text-xl hover:scale-105 transition-transform flex items-center gap-3 mx-auto shadow-[0_0_30px_rgba(255,255,255,0.3)]"
                        >
                            <BrainCircuit size={24} />
                            Enter Deep Flow
                        </button>

                        <button onClick={onClose} className="mt-8 text-gray-600 hover:text-gray-400 text-sm">
                            Changed my mind
                        </button>
                    </motion.div>
                )}

                {/* FOCUSED MODE */}
                {mode === 'focused' && (
                    <motion.div
                        key="focused"
                        initial={{ opacity: 0, scale: 0.9 }}
                        animate={{ opacity: 1, scale: 1 }}
                        className="text-center relative z-10"
                    >
                        <div className="text-[12rem] font-bold leading-none tracking-tighter text-[#333] select-none">
                            {formatTime(timeLeft)}
                        </div>

                        <div className="mt-8 text-2xl text-gray-500 font-light flex items-center justify-center gap-3">
                            <div className="w-2 h-2 bg-green-500 rounded-full animate-pulse" />
                            {task.title}
                        </div>

                        {/* Audio Indicator */}
                        {currentSound !== 'off' && isActive && !isPaused && (
                            <div className="absolute top-[-40px] left-1/2 -translate-x-1/2 text-gray-700 text-xs animate-pulse">
                                🔈 Playing: {currentSound.toUpperCase()}
                            </div>
                        )}

                        <div className="fixed bottom-12 left-0 right-0 flex justify-center gap-6 opacity-0 hover:opacity-100 transition-opacity duration-300">
                            <div className="absolute bottom-20 flex gap-4 bg-[#111] p-2 rounded-full border border-[#333]">
                                <button onClick={() => setCurrentSound('rain')} className={`p-2 rounded-full ${currentSound === 'rain' ? 'bg-blue-900/50 text-blue-400' : 'text-gray-500'}`}>🌧️</button>
                                <button onClick={() => setCurrentSound('cafe')} className={`p-2 rounded-full ${currentSound === 'cafe' ? 'bg-yellow-900/50 text-yellow-400' : 'text-gray-500'}`}>☕</button>
                            </div>

                            <button
                                onClick={() => setIsPaused(!isPaused)}
                                className="p-4 rounded-full bg-[#222] text-white hover:bg-[#333]"
                            >
                                {isPaused ? <Play size={24} /> : <span className="font-bold">PAUSE</span>}
                            </button>
                            <button
                                onClick={endSession}
                                className="p-4 rounded-full bg-red-900/30 text-red-500 hover:bg-red-900/50"
                            >
                                <Square size={24} />
                            </button>
                        </div>
                    </motion.div>
                )}

                {mode === 'reflection' && (
                    <motion.div
                        key="reflection"
                        initial={{ opacity: 0 }}
                        animate={{ opacity: 1 }}
                        className="text-center"
                    >
                        <CheckCircle size={64} className="text-green-500 mx-auto mb-6" />
                        <h2 className="text-3xl font-bold mb-4">Session Complete</h2>
                        <p className="text-gray-400 mb-8">Focus maintained. Dopamine Reset.</p>
                        <button
                            onClick={endSession}
                            className="bg-white text-black px-8 py-3 rounded-full font-bold"
                        >
                            Exit Monk Mode
                        </button>
                    </motion.div>
                )}

            </AnimatePresence>
        </div>
    );
};

export default FlowSession;
