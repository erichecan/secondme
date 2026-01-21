import { useCallback, useEffect, useState } from 'react';

export const useTTS = (language = 'en') => {
    const [voices, setVoices] = useState([]);
    const [isReady, setIsReady] = useState(false);

    useEffect(() => {
        const loadVoices = () => {
            const available = window.speechSynthesis.getVoices();
            setVoices(available);
            if (available.length > 0) setIsReady(true);
        };

        loadVoices();
        window.speechSynthesis.onvoiceschanged = loadVoices;

        return () => {
            window.speechSynthesis.onvoiceschanged = null;
        }
    }, []);

    const speak = useCallback((text, langOverride = null, slow = false) => {
        if (!text) return;

        // Stop excessive queuing
        window.speechSynthesis.cancel();

        const utterance = new SpeechSynthesisUtterance(text);
        const targetLang = langOverride || (language === 'zh' ? 'zh-CN' : 'en-US');

        utterance.lang = targetLang;
        utterance.rate = slow ? 0.7 : 1.0;
        utterance.pitch = 1.1; // Slightly higher pitch for "friendlier" voice

        // Try to find a good voice
        const voice = voices.find(v => v.lang.startsWith(targetLang) && !v.name.includes('Google'));
        if (voice) utterance.voice = voice;

        window.speechSynthesis.speak(utterance);
    }, [language, voices]);

    return { speak, isReady };
};
