import { X, Volume2 } from 'lucide-react';

export function SentenceStrip({ sentence, onRemove, onPlay, onClear, language }) {
    const isEmpty = sentence.length === 0;

    return (
        <div className="sticky top-0 z-50 w-full p-4 flex flex-col items-center gap-4 transition-all duration-300">
            {/* Strip Area */}
            <div
                className={`w-full max-w-3xl min-h-[120px] clay-card flex items-center p-3 gap-3 overflow-x-auto scrollbar-hide
          ${isEmpty ? 'justify-center border-dashed !border-audrey-secondary/30 bg-white/50' : 'bg-white'}`}
                onClick={isEmpty ? null : onPlay}
            >
                {isEmpty ? (
                    <span className="text-audrey-secondary/50 font-bold text-xl select-none animate-pulse">
                        {language === 'zh' ? '👆 点击下面选词' : '👆 Tap below to build'}
                    </span>
                ) : (
                    sentence.map((item, index) => (
                        <div
                            key={`${item.id}-${index}`}
                            className="relative group flex-shrink-0 animate-in fade-in zoom-in slide-in-from-bottom-2 duration-300"
                        >
                            <button
                                onClick={(e) => { e.stopPropagation(); onRemove(index); }}
                                className="absolute -top-3 -right-3 bg-red-400 text-white rounded-full p-1 opacity-0 group-hover:opacity-100 transition-opacity shadow-lg z-10 hover:scale-110"
                            >
                                <X size={14} />
                            </button>
                            <div className="flex flex-col items-center justify-center bg-white border-2 border-audrey-primary/20 rounded-2xl w-24 h-28 shadow-sm hover:scale-105 active:scale-95 transition-transform cursor-pointer pt-2">
                                <img
                                    src={item.image}
                                    alt={item.textEn}
                                    className="w-14 h-14 object-contain mb-1 drop-shadow-sm"
                                />
                                <span className="font-bold text-audrey-text text-sm bg-yellow-50 px-2 py-0.5 rounded-full mt-1 border border-yellow-100">
                                    {language === 'zh' ? item.textZh : item.textEn}
                                </span>
                            </div>
                        </div>
                    ))
                )}
            </div>

            {/* Controls */}
            {!isEmpty && (
                <div className="flex gap-4 animate-in fade-in slide-in-from-top-4 duration-300">
                    <button
                        onClick={onPlay}
                        className="clay-btn-primary bg-audrey-primary border-audrey-primary-dark text-white py-3 px-10 text-xl flex items-center gap-3 hover:brightness-110"
                    >
                        <Volume2 size={26} />
                        {language === 'zh' ? '播放' : 'Speak'}
                    </button>

                    <button
                        onClick={onClear}
                        className="clay-btn-primary bg-gray-200 border-gray-300 text-gray-500 py-3 px-6 hover:bg-gray-300"
                    >
                        <X size={24} />
                    </button>
                </div>
            )}
        </div>
    );
}
