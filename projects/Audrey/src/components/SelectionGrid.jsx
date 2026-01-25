export function SelectionGrid({ items, onSelect, language }) {
    // Group by category for better organization
    const grouped = {
        subject: items.filter(i => i.category === 'subject'),
        verb: items.filter(i => i.category === 'verb'),
        object: items.filter(i => i.category === 'object'),
    };

    const categories = [
        { key: 'subject', labelEn: 'People 👤', labelZh: '人物 👤', color: 'bg-blue-50 border-blue-200 text-blue-600' },
        { key: 'verb', labelEn: 'Actions ⚡️', labelZh: '动作 ⚡️', color: 'bg-green-50 border-green-200 text-green-600' },
        { key: 'object', labelEn: 'Things 🧸', labelZh: '物品 🧸', color: 'bg-orange-50 border-orange-200 text-orange-600' },
    ];

    return (
        <div className="w-full max-w-4xl p-4 flex flex-col gap-8 pb-32">
            {categories.map((cat, catIndex) => (
                <section
                    key={cat.key}
                    className="flex flex-col gap-3 animate-in fade-in slide-in-from-bottom-4 duration-500"
                    style={{ animationDelay: `${catIndex * 150}ms`, animationFillMode: 'both' }}
                >
                    <div className={`self-start px-4 py-1 rounded-full font-bold text-sm tracking-wide bg-white border-2 shadow-sm ${cat.color.replace('bg-', 'border-').split(' ')[1]} ${cat.color.split(' ')[2]} flex items-center gap-2`}>
                        {language === 'zh' ? cat.labelZh : cat.labelEn}
                    </div>

                    <div className="grid grid-cols-3 sm:grid-cols-4 md:grid-cols-5 gap-4">
                        {grouped[cat.key].map((item) => (
                            <button
                                key={item.id}
                                onClick={() => onSelect(item)}
                                className="clay-card aspect-square flex flex-col items-center justify-center p-2 hover:scale-105 active:scale-95 cursor-pointer relative overflow-hidden group"
                            >
                                {/* Background Decoration */}
                                <div className="absolute inset-0 bg-gradient-to-br from-white to-gray-50 opacity-50 z-0"></div>

                                <img
                                    src={item.image}
                                    alt={item.textEn}
                                    className="w-16 h-16 sm:w-20 sm:h-20 object-contain mb-2 z-10 transition-transform group-hover:rotate-6 duration-300 drop-shadow-md"
                                    loading="lazy"
                                />

                                <span className="font-bold text-gray-600 text-xs sm:text-sm z-10 bg-white/90 px-2 py-0.5 rounded-full backdrop-blur-sm shadow-sm border border-gray-100">
                                    {language === 'zh' ? item.textZh : item.textEn}
                                </span>
                            </button>
                        ))}
                    </div>
                </section>
            ))}
        </div>
    );
}
