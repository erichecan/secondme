import { useState } from 'react';
import { Languages, Layers } from 'lucide-react';
import { useTTS } from './hooks/useTTS';
import { SelectionGrid } from './components/SelectionGrid';
import { SentenceStrip } from './components/SentenceStrip';
import { FlashCard } from './components/FlashCard';
import vocabData from './data/vocab.json';

function App() {
  const [language, setLanguage] = useState('en'); // 'en' | 'zh'
  const [mode, setMode] = useState('sentence'); // 'sentence' | 'flashcard'
  const [sentence, setSentence] = useState([]);

  const { speak } = useTTS(language);

  const handleSelect = (item) => {
    // Prevent duplicates if already in sentence? Or allow for "Eat Apple Apple"?
    // Let's allow duplicates for fun/emphasis
    setSentence([...sentence, item]);

    // Optional: Speak the selected word immediately
    speak(language === 'zh' ? item.textZh : item.textEn);
  };

  const handleRemove = (index) => {
    setSentence(sentence.filter((_, i) => i !== index));
  };

  const handleClear = () => {
    setSentence([]);
  };

  const handlePlay = () => {
    const text = sentence.map(item => language === 'zh' ? item.textZh : item.textEn).join(' ');
    speak(text);
  };

  const handleLanguageToggle = () => {
    setLanguage(prev => prev === 'en' ? 'zh' : 'en');
  };

  return (
    <div className="min-h-screen bg-audrey-bg flex flex-col items-center select-none font-sans pb-10">
      {/* Header / Config Bar */}
      <header className="w-full flex justify-between items-center p-4 max-w-3xl z-10">
        <div className="clay-card px-4 py-2 flex items-center gap-2 !border-2">
          <span className="text-3xl animate-bounce">🦜</span>
          <h1 className="text-2xl font-bold text-audrey-text hidden sm:block tracking-wide">
            Audrey's Bridge
          </h1>
        </div>

        <div className="flex gap-3">
          {/* Mode Switcher */}
          <button
            onClick={() => setMode(prev => prev === 'sentence' ? 'flashcard' : 'sentence')}
            className={`clay-btn-primary px-4 py-2 flex items-center gap-2 border-b-4
              ${mode === 'flashcard'
                ? 'bg-purple-400 border-purple-600'
                : 'bg-white text-gray-400 border-gray-200'}`}
          >
            <Layers size={20} />
            <span className="hidden sm:inline">Cards</span>
          </button>

          {/* Language Toggle */}
          <button
            onClick={handleLanguageToggle}
            className="clay-btn-primary bg-audrey-secondary border-audrey-secondary-dark px-4 py-2 flex items-center gap-2"
          >
            <Languages size={20} />
            {language === 'en' ? 'English' : '中文'}
          </button>
        </div>
      </header>

      {/* Main Content */}
      <main className="w-full flex-1 flex flex-col items-center max-w-5xl px-4">
        {mode === 'sentence' ? (
          <>
            <SentenceStrip
              sentence={sentence}
              onRemove={handleRemove}
              onPlay={handlePlay}
              onClear={handleClear}
              language={language}
            />
            <div className="h-4"></div>
            <SelectionGrid
              items={vocabData}
              onSelect={handleSelect}
              language={language}
            />
          </>
        ) : (
          <div className="w-full p-4 overflow-y-auto pb-20 animate-in fade-in slide-in-from-bottom-8 duration-500">
            <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-5 gap-6">
              {vocabData.map((item) => (
                <div key={item.id} className="flex justify-center">
                  <FlashCard
                    item={item}
                    language={language}
                    onPlay={(itm) => speak(language === 'zh' ? itm.textZh : itm.textEn)}
                  />
                </div>
              ))}
            </div>
          </div>
        )}
      </main>
    </div>
  );
}

export default App;
