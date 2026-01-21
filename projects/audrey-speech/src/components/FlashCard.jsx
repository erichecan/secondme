import { useState } from 'react';
import { Volume2, RotateCcw } from 'lucide-react';

export function FlashCard({ item, language, onPlay }) {
    const [isFlipped, setIsFlipped] = useState(false);

    const handleFlip = () => {
        // If flipping to back (showing text), play audio
        if (!isFlipped) {
            onPlay(item);
        }
        setIsFlipped(!isFlipped);
    };

    return (
        <div
            className="group perspective-1000 w-full aspect-[3/4] cursor-pointer"
            onClick={handleFlip}
        >
            <div className={`relative w-full h-full duration-500 transform-style-3d transition-all ${isFlipped ? 'rotate-y-180' : ''}`}>

                {/* Front Face (Image Only + Hint) */}
                <div className="absolute w-full h-full backface-hidden clay-card !border-audrey-primary/20 flex flex-col items-center justify-center p-4 hover:scale-[1.02] transition-transform bg-gradient-to-br from-white to-orange-50">
                    <img
                        src={item.image}
                        alt="Flash Card"
                        className="w-32 h-32 sm:w-40 sm:h-40 object-contain drop-shadow-xl animate-in zoom-in duration-500"
                    />
                    <div className="absolute bottom-4 text-audrey-primary/60 text-sm font-bold flex items-center gap-1 bg-white/80 px-3 py-1 rounded-full">
                        <RotateCcw size={14} /> Tap to Flip
                    </div>
                </div>

                {/* Back Face (Text + Audio) */}
                <div className="absolute w-full h-full backface-hidden rotate-y-180 bg-white rounded-3xl border-4 border-audrey-secondary shadow-xl flex flex-col items-center justify-center p-4">
                    <img
                        src={item.image}
                        alt="Small Icon"
                        className="w-16 h-16 mb-6 opacity-80"
                    />

                    <h3 className="text-3xl font-heading font-bold text-audrey-text mb-2 text-center">
                        {language === 'zh' ? item.textZh : item.textEn}
                    </h3>

                    {/* Secondary Language Hint */}
                    <p className="text-gray-400 mb-6 font-bold text-lg">
                        {language === 'zh' ? item.textEn : item.textZh}
                    </p>

                    <div className="bg-audrey-secondary/10 p-4 rounded-full text-audrey-secondary animate-pulse">
                        <Volume2 size={32} />
                    </div>
                </div>
            </div>
        </div>
    );
}
