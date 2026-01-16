// SecondMe Dashboard Application

// Sample data (in production, this would load from YAML files)
const sampleData = {
    tasks: {
        p0: [
            { id: 'cra_001', title: 'CRA公司问题 - 跟进处理', quadrant: 'Q3', description: '税款足额补缴，简易办理确认' }
        ],
        p1: [
            { id: '001', title: '90天循环: 获取第一个付费诊断客户', quadrant: 'Q2', description: '在多伦多华人社区找到第一个愿意付费做诊断的小企业主' },
            { id: '002', title: '定义\'商业数字化诊断\'服务产品', quadrant: 'Q2', description: '明确诊断报告包含什么内容、定价、交付形式' },
            { id: 'smb_001', title: '中小企业服务 - AI脑图预约系统', quadrant: 'Q2', description: 'AI辅助、预约系统、流程管理' },
            { id: 'content_001', title: 'UGC变现策略 - 与客户合作', quadrant: 'Q2', description: 'Google ads、内容合作' },
            { id: 'apify_001', title: 'Apify 数据产品开发', quadrant: 'Q2', description: '数据采集和处理产品' }
        ],
        p2: [
            { id: '003', title: 'Execute first Sovereignty Slot session', quadrant: 'Q2', description: '执行第一个主权时间' },
            { id: 'visa_001', title: '公司 Visa 头号重要', quadrant: 'Q3', description: 'Visa续签问题处理' },
            { id: 'brand_001', title: '个人品牌锁定策略', quadrant: 'Q2', description: '每日viva内容' }
        ],
        p3: [
            { id: 'display', title: '买显示器', quadrant: 'Q4', description: '需要研究参数' },
            { id: 'comfyui', title: 'ComfyUI学习', quadrant: 'Q4', description: 'AI视频制作工具学习' },
            { id: 'meditation', title: '拜祥志 - 修行', quadrant: 'Q4', description: '每日修行实践' }
        ]
    },
    ideas: [
        { id: 'idea_001', content: 'AI 预约 SaaS for 美容/美甲/按摩行业', status: '待探索', created: '2026-01-12' },
        { id: 'idea_002', content: '无脸 YouTube 频道 (Fireship 风格)', status: '待探索', created: '2026-01-12' },
        { id: 'idea_003', content: '为多伦多华人小企业提供数字化诊断服务', status: '执行中', created: '2026-01-12' },
        { id: 'idea_004', content: 'UGC变现 - 与客户合作变成内容', status: '待探索', created: '2026-01-12' },
        { id: 'idea_005', content: '个人品牌的锁定策略', status: '待探索', created: '2026-01-12' }
    ],
    rules: {
        decision: [
            { id: 'R001', name: '现金牛判定', condition: '任务涉及客户/收入 + 短期', action: '归类 Q1' },
            { id: 'R002', name: '核心盘判定', condition: '任务涉及创业/IP/长期资产', action: '归类 Q2' },
            { id: 'R003', name: '生存战判定', condition: '紧急 + 防守性', action: '归类 Q3, P0' },
            { id: 'R004', name: '成长区判定', condition: '学习/健康/工具相关', action: '归类 Q4' },
            { id: 'R005', name: 'P0升级', condition: '影响力高 + 紧迫性极高', action: '自动升级 P0' }
        ],
        behavior: [
            { id: 'B001', name: '主权时间', condition: '每天固定1小时', action: '专注Q2任务' },
            { id: 'B002', name: '精力管理', condition: '消耗型任务', action: '安排在早上精力好时' },
            { id: 'B003', name: '依赖前置', condition: '有前置依赖的任务', action: '先解决依赖项' }
        ],
        automation: [
            { id: 'A001', name: '早间日报', condition: '7:00 AM', action: '运行 orchestrator.py' },
            { id: 'A002', name: '晚间反思', condition: '10:00 PM', action: '运行 evening_reflection.py' },
            { id: 'A003', name: '知识检查', condition: '每周日', action: '运行 gap_detector.py' }
        ]
    },
    diary: {
        date: '2026-01-12',
        observations: [
            '用户今天提到想做自主模式，说明他信任 AI 的判断能力',
            'CRA 问题是 P0，但用户没有主动提起，可能需要提醒',
            '用户在意系统的结构化，喜欢看到清晰的架构'
        ],
        decisions: [
            { decision: '将 CRA 问题升级为 P0', reason: '这是 Q3 生存战任务，不处理会有严重后果' },
            { decision: '从建议模式开始自主操作', reason: '让 AI 学习用户偏好' }
        ],
        learnings: [
            '核心目标: 1000w/4年 财富, 家庭修复, 女儿教育',
            '偏好: 结构化、系统化、自动化',
            '工具: Cursor, Apify, ComfyUI'
        ]
    },
    knowledge: {
        folders: [
            { name: '📁 frameworks', files: ['4-quadrant.md', '5d-evaluation.md', 'autonomous-mode.md'] },
            { name: '📁 standards', files: ['purchase-checklist.md'] },
            { name: '📁 context', files: ['identity.md'] }
        ]
    },
    flow: {
        energy: 70,
        hotspots: [
            { title: 'CRA 公司问题', hot: true },
            { title: '90天循环客户获取', hot: true },
            { title: '诊断产品定义', hot: false }
        ],
        stream: [
            { time: '00:42', content: '创建 Dashboard 页面' },
            { time: '00:26', content: '需要把数字分身系统做成完整框架' },
            { time: '00:21', content: '想让 AI 自主决策今天做什么' },
            { time: '00:14', content: '需要创建想法池和晚间反思' }
        ]
    }
};

// DOM Elements
const navItems = document.querySelectorAll('.nav-item');
const panels = document.querySelectorAll('.panel');
const pageTitle = document.getElementById('pageTitle');
const currentDate = document.getElementById('currentDate');
const quickAddBtn = document.getElementById('quickAddBtn');
const quickAddModal = document.getElementById('quickAddModal');
const closeModal = document.getElementById('closeModal');
const cancelAdd = document.getElementById('cancelAdd');
const confirmAdd = document.getElementById('confirmAdd');
const tabs = document.querySelectorAll('.tab');
const quadrantBtns = document.querySelectorAll('.quadrant-btn');

// Web Capture Modal
const captureWebBtn = document.getElementById('captureWebBtn');
const webCaptureModal = document.getElementById('webCaptureModal');
const closeWebCapture = document.getElementById('closeWebCapture');
const cancelWebCapture = document.getElementById('cancelWebCapture');
const confirmWebCapture = document.getElementById('confirmWebCapture');

// Panel titles
const panelTitles = {
    tasks: '任务管理',
    ideas: '想法池',
    rules: '规则系统',
    diary: 'AI 日记',
    knowledge: '知识库',
    flow: 'Flow 状态'
};

// Initialize
function init() {
    setCurrentDate();
    loadTasks('all');
    loadIdeas();
    loadRules();
    loadDiary();
    loadKnowledge();
    loadFlow();
    setupEventListeners();
}

function setCurrentDate() {
    const now = new Date();
    const options = { year: 'numeric', month: 'long', day: 'numeric', weekday: 'long' };
    currentDate.textContent = now.toLocaleDateString('zh-CN', options);
}

function setupEventListeners() {
    // Navigation
    navItems.forEach(item => {
        item.addEventListener('click', (e) => {
            e.preventDefault();
            const panelId = item.dataset.panel;
            switchPanel(panelId);
        });
    });

    // Tabs
    tabs.forEach(tab => {
        tab.addEventListener('click', () => {
            tabs.forEach(t => t.classList.remove('active'));
            tab.classList.add('active');
            loadTasks(tab.dataset.priority);
        });
    });

    // Quick Add Modal
    quickAddBtn.addEventListener('click', () => openModal(quickAddModal));
    closeModal.addEventListener('click', () => closeModalFn(quickAddModal));
    cancelAdd.addEventListener('click', () => closeModalFn(quickAddModal));
    confirmAdd.addEventListener('click', handleQuickAdd);

    // Quadrant buttons
    quadrantBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            quadrantBtns.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
        });
    });

    // Web Capture Modal
    captureWebBtn.addEventListener('click', () => openModal(webCaptureModal));
    closeWebCapture.addEventListener('click', () => closeModalFn(webCaptureModal));
    cancelWebCapture.addEventListener('click', () => closeModalFn(webCaptureModal));
    confirmWebCapture.addEventListener('click', handleWebCapture);

    // Idea save
    document.getElementById('saveIdeaBtn').addEventListener('click', handleSaveIdea);

    // Keyboard shortcuts
    document.addEventListener('keydown', (e) => {
        if (e.metaKey && e.key === 'k') {
            e.preventDefault();
            openModal(quickAddModal);
        }
        if (e.key === 'Escape') {
            closeModalFn(quickAddModal);
            closeModalFn(webCaptureModal);
        }
    });
}

function switchPanel(panelId) {
    navItems.forEach(item => {
        item.classList.toggle('active', item.dataset.panel === panelId);
    });
    panels.forEach(panel => {
        panel.classList.toggle('active', panel.id === `${panelId}-panel`);
    });
    pageTitle.textContent = panelTitles[panelId];
}

function openModal(modal) {
    modal.classList.add('active');
}

function closeModalFn(modal) {
    modal.classList.remove('active');
}

function loadTasks(priority) {
    const taskList = document.getElementById('taskList');
    let tasks = [];

    if (priority === 'all') {
        tasks = [
            ...sampleData.tasks.p0.map(t => ({ ...t, priority: 'P0' })),
            ...sampleData.tasks.p1.map(t => ({ ...t, priority: 'P1' })),
            ...sampleData.tasks.p2.map(t => ({ ...t, priority: 'P2' })),
            ...sampleData.tasks.p3.map(t => ({ ...t, priority: 'P3' }))
        ];
    } else {
        const priorityKey = priority;
        tasks = sampleData.tasks[priorityKey]?.map(t => ({ ...t, priority: priority.toUpperCase() })) || [];
    }

    taskList.innerHTML = tasks.map(task => `
        <div class="task-item" data-id="${task.id}">
            <div class="task-checkbox"></div>
            <div class="task-content">
                <div class="task-title">${task.title}</div>
                <div class="task-meta">
                    <span class="task-badge ${task.priority.toLowerCase()}">${task.priority}</span>
                    <span class="task-badge ${task.quadrant.toLowerCase()}">${task.quadrant}</span>
                    <span>${task.description || ''}</span>
                </div>
            </div>
        </div>
    `).join('');
}

function loadIdeas() {
    const ideaList = document.getElementById('ideaList');
    ideaList.innerHTML = sampleData.ideas.map(idea => `
        <div class="idea-card" data-id="${idea.id}">
            <div class="idea-content">${idea.content}</div>
            <div class="idea-meta">
                <span class="idea-status ${idea.status === '执行中' ? 'active' : ''}">${idea.status}</span>
                <span>${idea.created}</span>
            </div>
        </div>
    `).join('');
}

function loadRules() {
    const decisionRules = document.getElementById('decisionRules');
    const behaviorRules = document.getElementById('behaviorRules');
    const automationRules = document.getElementById('automationRules');

    decisionRules.innerHTML = sampleData.rules.decision.map(rule => `
        <div class="rule-item">
            <strong>${rule.id}</strong>: ${rule.name}<br>
            <small>条件: ${rule.condition} → ${rule.action}</small>
        </div>
    `).join('');

    behaviorRules.innerHTML = sampleData.rules.behavior.map(rule => `
        <div class="rule-item">
            <strong>${rule.id}</strong>: ${rule.name}<br>
            <small>条件: ${rule.condition} → ${rule.action}</small>
        </div>
    `).join('');

    automationRules.innerHTML = sampleData.rules.automation.map(rule => `
        <div class="rule-item">
            <strong>${rule.id}</strong>: ${rule.name}<br>
            <small>触发: ${rule.condition} → ${rule.action}</small>
        </div>
    `).join('');
}

function loadDiary() {
    const diaryEntries = document.getElementById('diaryEntries');
    const diary = sampleData.diary;

    diaryEntries.innerHTML = `
        <div class="diary-entry">
            <h3>📔 ${diary.date} AI 日记</h3>
            
            <div class="diary-section">
                <h4>👁️ 观察</h4>
                <ul>
                    ${diary.observations.map(o => `<li>• ${o}</li>`).join('')}
                </ul>
            </div>
            
            <div class="diary-section">
                <h4>🎯 决策</h4>
                <ul>
                    ${diary.decisions.map(d => `<li>• <strong>${d.decision}</strong><br><small>原因: ${d.reason}</small></li>`).join('')}
                </ul>
            </div>
            
            <div class="diary-section">
                <h4>📚 学习到的</h4>
                <ul>
                    ${diary.learnings.map(l => `<li>• ${l}</li>`).join('')}
                </ul>
            </div>
        </div>
    `;
}

function loadKnowledge() {
    const knowledgeTree = document.getElementById('knowledgeTree');

    knowledgeTree.innerHTML = sampleData.knowledge.folders.map(folder => `
        <div class="knowledge-folder">
            <div class="knowledge-folder-name">${folder.name}</div>
            <div class="knowledge-files">
                ${folder.files.map(file => `<div class="knowledge-file">📄 ${file}</div>`).join('')}
            </div>
        </div>
    `).join('');
}

function loadFlow() {
    const energyBar = document.querySelector('.energy-bar');
    const energyLabel = document.querySelector('.energy-label');
    const hotspotList = document.getElementById('hotspotList');
    const streamList = document.getElementById('streamList');

    const flow = sampleData.flow;

    energyBar.style.width = `${flow.energy}%`;
    const energyText = flow.energy >= 70 ? '精力充沛' : flow.energy >= 40 ? '中等精力' : '精力不足';
    energyLabel.textContent = `${energyText} (${flow.energy}%)`;

    hotspotList.innerHTML = flow.hotspots.map(h => `
        <div class="hotspot-item ${h.hot ? 'hot' : ''}">
            ${h.hot ? '🔥' : '⚡'} ${h.title}
        </div>
    `).join('');

    streamList.innerHTML = flow.stream.map(s => `
        <div class="stream-item">
            <span class="time">[${s.time}]</span> ${s.content}
        </div>
    `).join('');
}

function handleQuickAdd() {
    const type = document.getElementById('addType').value;
    const content = document.getElementById('addContent').value;
    const selectedQuadrant = document.querySelector('.quadrant-btn.active')?.dataset.q || 'Q2';

    if (!content.trim()) {
        alert('请输入内容');
        return;
    }

    // In production, this would save to YAML files
    console.log('Adding:', { type, content, quadrant: selectedQuadrant });
    alert(`已添加 ${type === 'task' ? '任务' : type === 'idea' ? '想法' : '笔记'}: ${content}`);

    // Clear and close
    document.getElementById('addContent').value = '';
    closeModalFn(quickAddModal);

    // Refresh
    if (type === 'task') loadTasks('all');
    if (type === 'idea') loadIdeas();
}

function handleSaveIdea() {
    const ideaInput = document.getElementById('ideaInput');
    const content = ideaInput.value.trim();

    if (!content) {
        alert('请输入想法内容');
        return;
    }

    // In production, this would save to YAML
    console.log('Saving idea:', content);
    alert(`想法已保存: ${content}`);

    ideaInput.value = '';
    loadIdeas();
}

function handleWebCapture() {
    const url = document.getElementById('webUrl').value.trim();
    const title = document.getElementById('webTitle').value.trim();

    if (!url) {
        alert('请输入网页 URL');
        return;
    }

    // In production, this would call a backend to scrape the URL
    console.log('Capturing:', { url, title });
    alert(`正在采集: ${url}\n\n注：完整功能需要后端支持`);

    document.getElementById('webUrl').value = '';
    document.getElementById('webTitle').value = '';
    closeModalFn(webCaptureModal);
}

// Initialize app
init();
