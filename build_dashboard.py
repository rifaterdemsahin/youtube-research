import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BASE_DIR, 'videos.json'), 'r', encoding='utf-8') as f:
    videos_data = json.load(f)

videos_json_str = json.dumps(videos_data, ensure_ascii=False)

html_template = r"""<!DOCTYPE html>
<html lang="en" class="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>YouTube Video Research & Task Planner | Rifat Erdem Sahin</title>
  <!-- Tailwind CSS CDN -->
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {
      darkMode: 'class',
      theme: {
        extend: {
          colors: {
            brand: {
              50: '#f0f7ff',
              100: '#e0effe',
              500: '#3b82f6',
              600: '#2563eb',
              700: '#1d4ed8',
              800: '#1e40af',
              900: '#1e3a8a',
            },
            darkbg: '#0B0F17',
            darkcard: '#131B2A',
            darkborder: '#1E293B'
          }
        }
      }
    }
  </script>
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css" />
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap');
    body {
      font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    .custom-scrollbar::-webkit-scrollbar {
      width: 6px;
      height: 6px;
    }
    .custom-scrollbar::-webkit-scrollbar-track {
      background: rgba(15, 23, 42, 0.6);
    }
    .custom-scrollbar::-webkit-scrollbar-thumb {
      background: #334155;
      border-radius: 9999px;
    }
    .glass-panel {
      background: rgba(19, 27, 42, 0.85);
      backdrop-filter: blur(12px);
      border: 1px solid rgba(255, 255, 255, 0.08);
    }
  </style>
</head>
<body class="bg-[#0A0E17] text-slate-100 min-h-screen custom-scrollbar selection:bg-blue-500 selection:text-white">

  <!-- Top Navbar -->
  <header class="sticky top-0 z-40 border-b border-slate-800/80 bg-[#0A0E17]/90 backdrop-blur-md">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
      <div class="flex items-center space-x-3">
        <div class="w-10 h-10 rounded-xl bg-gradient-to-tr from-blue-600 to-indigo-500 flex items-center justify-center text-white shadow-lg shadow-blue-500/20">
          <i class="fa-brands fa-youtube text-xl"></i>
        </div>
        <div>
          <h1 class="font-bold text-lg leading-none text-white flex items-center gap-2">
            YouTube Research & Action Planner
            <span class="text-xs px-2 py-0.5 rounded-full bg-blue-500/10 text-blue-400 border border-blue-500/20">Key Vault Synced</span>
          </h1>
          <p class="text-xs text-slate-400 mt-1">Account: <span class="text-slate-200 font-medium">info@pexabo.com</span> • Rifat Erdem Sahin</p>
        </div>
      </div>

      <!-- Shared Menu Links -->
      <nav class="flex items-center space-x-2">
        <a href="index.html" class="px-3 py-1.5 rounded-lg text-xs font-semibold text-white bg-blue-600/30 border border-blue-500/40 flex items-center gap-1.5 transition-all">
          <i class="fa-solid fa-chart-pie text-blue-400"></i> <span class="hidden sm:inline">Research Dashboard</span>
        </a>
        <a href="ai-niche-bot.html" class="px-3 py-1.5 rounded-lg text-xs font-medium text-slate-300 hover:text-white hover:bg-slate-800/80 border border-transparent hover:border-slate-700 flex items-center gap-1.5 transition-all">
          <i class="fa-solid fa-bolt text-amber-400"></i> <span class="hidden sm:inline">AI Outliers</span>
        </a>
        <a href="future-of-work.html" class="px-3 py-1.5 rounded-lg text-xs font-medium text-slate-300 hover:text-white hover:bg-slate-800/80 border border-transparent hover:border-slate-700 flex items-center gap-1.5 transition-all">
          <i class="fa-solid fa-briefcase text-emerald-400"></i> Future of Work
        </a>
        <a href="https://github.com/rifaterdemsahin/youtube-research" target="_blank" class="px-2.5 py-1.5 rounded-lg text-xs font-medium text-slate-400 hover:text-slate-200 hover:bg-slate-800/60 flex items-center gap-1.5 transition-all">
          <i class="fa-brands fa-github text-slate-400"></i> <span class="hidden md:inline">GitHub</span>
        </a>
      </nav>

      <div class="flex items-center space-x-3">
        <button onclick="exportMarkdown()" class="px-3.5 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-semibold text-slate-200 border border-slate-700 flex items-center gap-2 transition-all hover:scale-105 active:scale-95 shadow-sm">
          <i class="fa-solid fa-file-arrow-down text-blue-400"></i> Export Action Plan
        </button>
        <button onclick="resetAllTasks()" class="px-3 py-1.5 rounded-lg bg-red-500/10 hover:bg-red-500/20 text-xs font-semibold text-red-400 border border-red-500/20 flex items-center gap-1.5 transition-all">
          <i class="fa-solid fa-rotate-left"></i> Reset
        </button>
      </div>
    </div>
  </header>

  <!-- Hero & Statistics Summary -->
  <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
    <div class="grid grid-cols-1 md:grid-cols-4 gap-4 mb-8">
      <!-- Stat 1: Total Videos -->
      <div class="glass-panel rounded-2xl p-5 border border-slate-800 hover:border-slate-700 transition-all">
        <div class="flex items-center justify-between">
          <span class="text-xs font-semibold uppercase tracking-wider text-slate-400">Total Videos</span>
          <div class="w-8 h-8 rounded-lg bg-blue-500/10 text-blue-400 flex items-center justify-center"><i class="fa-solid fa-video"></i></div>
        </div>
        <div class="text-3xl font-black mt-2 text-white" id="stat-total-videos">0</div>
        <p class="text-xs text-slate-400 mt-1 flex items-center gap-1"><i class="fa-solid fa-circle-check text-emerald-400"></i> Across 6 Playlists & Uploads</p>
      </div>

      <!-- Stat 2: Tasks Progress -->
      <div class="glass-panel rounded-2xl p-5 border border-slate-800 hover:border-slate-700 transition-all">
        <div class="flex items-center justify-between">
          <span class="text-xs font-semibold uppercase tracking-wider text-slate-400">Tasks Completed</span>
          <div class="w-8 h-8 rounded-lg bg-emerald-500/10 text-emerald-400 flex items-center justify-center"><i class="fa-solid fa-list-check"></i></div>
        </div>
        <div class="text-3xl font-black mt-2 text-emerald-400" id="stat-tasks-completed">0 / 0</div>
        <div class="w-full bg-slate-800 rounded-full h-1.5 mt-2.5 overflow-hidden">
          <div id="stat-progress-bar" class="bg-gradient-to-r from-blue-500 to-emerald-400 h-1.5 rounded-full transition-all duration-500" style="width: 0%"></div>
        </div>
      </div>

      <!-- Stat 3: Videos Completed -->
      <div class="glass-panel rounded-2xl p-5 border border-slate-800 hover:border-slate-700 transition-all">
        <div class="flex items-center justify-between">
          <span class="text-xs font-semibold uppercase tracking-wider text-slate-400">Videos Actioned</span>
          <div class="w-8 h-8 rounded-lg bg-indigo-500/10 text-indigo-400 flex items-center justify-center"><i class="fa-solid fa-square-check"></i></div>
        </div>
        <div class="text-3xl font-black mt-2 text-indigo-300" id="stat-videos-done">0 / 0</div>
        <p class="text-xs text-slate-400 mt-1">Marked as Done & Processed</p>
      </div>

      <!-- Stat 4: Azure Vault Status -->
      <div class="glass-panel rounded-2xl p-5 border border-slate-800 hover:border-slate-700 transition-all">
        <div class="flex items-center justify-between">
          <span class="text-xs font-semibold uppercase tracking-wider text-slate-400">Key Vault Source</span>
          <div class="w-8 h-8 rounded-lg bg-amber-500/10 text-amber-400 flex items-center justify-center"><i class="fa-solid fa-key"></i></div>
        </div>
        <div class="text-sm font-bold mt-2 text-slate-200 truncate">dp-kv-deliverypilot</div>
        <p class="text-xs text-slate-400 mt-1 flex items-center gap-1.5">
          <span class="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></span>
          <span>Google API Authenticated</span>
        </p>
      </div>
    </div>

    <!-- Filters & Search Bar -->
    <div class="glass-panel rounded-2xl p-4 border border-slate-800 mb-8">
      <div class="flex flex-col md:flex-row items-center justify-between gap-4">
        <!-- Search Input -->
        <div class="relative w-full md:w-80">
          <i class="fa-solid fa-magnifying-glass absolute left-3.5 top-1/2 -translate-y-1/2 text-slate-400 text-sm"></i>
          <input type="text" id="search-input" oninput="renderCards()" placeholder="Search title, tags, or topics..." 
                 class="w-full bg-slate-900 border border-slate-700/80 rounded-xl pl-10 pr-4 py-2 text-sm text-slate-200 placeholder-slate-500 focus:outline-none focus:border-blue-500 focus:ring-1 focus:ring-blue-500 transition-all" />
        </div>

        <!-- Category / Playlist Filter -->
        <div class="flex items-center gap-2 overflow-x-auto w-full md:w-auto pb-1 md:pb-0 custom-scrollbar" id="playlist-filters">
          <!-- Populated by JS -->
        </div>

        <!-- Status Filter -->
        <div class="flex items-center gap-1 bg-slate-900 p-1 rounded-xl border border-slate-800 self-stretch md:self-auto">
          <button onclick="setStatusFilter('all')" id="filter-status-all" class="status-btn px-3 py-1.5 rounded-lg text-xs font-semibold bg-blue-600 text-white transition-all">All</button>
          <button onclick="setStatusFilter('todo')" id="filter-status-todo" class="status-btn px-3 py-1.5 rounded-lg text-xs font-semibold text-slate-400 hover:text-slate-200 transition-all">To Watch</button>
          <button onclick="setStatusFilter('in_progress')" id="filter-status-in_progress" class="status-btn px-3 py-1.5 rounded-lg text-xs font-semibold text-slate-400 hover:text-slate-200 transition-all">In Progress</button>
          <button onclick="setStatusFilter('done')" id="filter-status-done" class="status-btn px-3 py-1.5 rounded-lg text-xs font-semibold text-slate-400 hover:text-slate-200 transition-all">Done</button>
        </div>
      </div>
    </div>

    <!-- Video & Task Cards Grid -->
    <div id="video-cards-container" class="grid grid-cols-1 lg:grid-cols-2 gap-6">
      <!-- Populated by JS -->
    </div>

    <!-- Empty State -->
    <div id="empty-state" class="hidden py-16 text-center">
      <div class="w-16 h-16 rounded-2xl bg-slate-800/80 mx-auto flex items-center justify-center text-slate-500 text-2xl mb-4">
        <i class="fa-solid fa-film"></i>
      </div>
      <h3 class="text-base font-bold text-slate-300">No matching videos found</h3>
      <p class="text-xs text-slate-500 mt-1">Try adjusting your search keywords or playlist filters.</p>
    </div>
  </main>

  <!-- Video Modal -->
  <div id="video-modal" class="fixed inset-0 z-50 bg-black/80 backdrop-blur-sm hidden items-center justify-center p-4">
    <div class="relative w-full max-w-4xl bg-slate-900 border border-slate-800 rounded-2xl overflow-hidden shadow-2xl">
      <div class="flex items-center justify-between p-4 border-b border-slate-800 bg-slate-950/50">
        <h3 id="modal-title" class="text-sm font-bold text-slate-200 truncate pr-4">Video Player</h3>
        <button onclick="closeModal()" class="w-8 h-8 rounded-lg bg-slate-800 text-slate-400 hover:text-white flex items-center justify-center transition-colors">
          <i class="fa-solid fa-xmark"></i>
        </button>
      </div>
      <div class="relative pb-[56.25%] h-0 bg-black">
        <iframe id="modal-iframe" class="absolute top-0 left-0 w-full h-full" src="" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
      </div>
    </div>
  </div>

  <script>
    const rawVideos = __VIDEOS_DATA__;
    const STORAGE_KEY = 'yt_research_tasks_v1';
    let currentPlaylistFilter = 'All';
    let currentStatusFilter = 'all';

    // Default Action Items generator for tech & AI videos
    function getDefaultTasks(video) {
      const title = video.title.toLowerCase();
      const tasks = [
        { id: 't1', text: 'Watch video & extract key takeaways / architecture concepts', done: false },
        { id: 't2', text: 'Identify practical application or code prototype to build', done: false },
        { id: 't3', text: 'Draft high-impact LinkedIn / Newsletter post summarizing insights', done: false }
      ];

      if (title.includes('claude') || title.includes('rag') || title.includes('copilot') || title.includes('agent')) {
        tasks.push({ id: 't4', text: 'Implement agentic workflow / MCP integration in test repo', done: false });
      }
      if (title.includes('cv') || title.includes('career') || title.includes('job') || title.includes('interview')) {
        tasks.push({ id: 't5', text: 'Integrate strategy into personal AI workflow & resume tooling', done: false });
      }
      if (title.includes('obsidian') || title.includes('notes') || title.includes('knowledge')) {
        tasks.push({ id: 't6', text: 'Sync insights into personal Knowledge Vault / Obsidian', done: false });
      }
      return tasks;
    }

    // Load state from local storage or initialize
    function loadState() {
      const saved = localStorage.getItem(STORAGE_KEY);
      if (saved) {
        try {
          return JSON.parse(saved);
        } catch (e) {
          console.error(e);
        }
      }

      // Initial state
      const initial = {};
      rawVideos.forEach(v => {
        initial[v.id] = {
          status: 'todo', // 'todo', 'in_progress', 'done'
          priority: 'medium', // 'high', 'medium', 'low'
          tasks: getDefaultTasks(v),
          notes: ''
        };
      });
      saveState(initial);
      return initial;
    }

    function saveState(state) {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    }

    let appState = loadState();

    // Helper: format duration ISO 8601 (PT10M30S)
    function formatDuration(isoStr) {
      if (!isoStr) return '';
      const match = isoStr.match(/PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?/);
      if (!match) return isoStr;
      const hours = parseInt(match[1] || 0);
      const minutes = parseInt(match[2] || 0);
      const seconds = parseInt(match[3] || 0);
      if (hours > 0) {
        return `${hours}h ${minutes}m`;
      }
      return `${minutes}m ${seconds}s`;
    }

    function initFilters() {
      const allPlaylists = new Set();
      rawVideos.forEach(v => {
        (v.playlists || []).forEach(p => allPlaylists.add(p));
      });

      const container = document.getElementById('playlist-filters');
      let html = `<button onclick="setPlaylistFilter('All')" class="playlist-btn px-3 py-1 rounded-lg text-xs font-semibold whitespace-nowrap bg-blue-600 text-white transition-all">All Playlists (${rawVideos.length})</button>`;
      
      allPlaylists.forEach(pl => {
        const count = rawVideos.filter(v => (v.playlists || []).includes(pl)).length;
        html += `<button onclick="setPlaylistFilter('${pl.replace(/'/g, "\\\\'")}')" class="playlist-btn px-3 py-1 rounded-lg text-xs font-semibold whitespace-nowrap bg-slate-800 text-slate-400 hover:text-slate-200 hover:bg-slate-700 transition-all">${pl} (${count})</button>`;
      });

      container.innerHTML = html;
    }

    function setPlaylistFilter(pl) {
      currentPlaylistFilter = pl;
      document.querySelectorAll('.playlist-btn').forEach(btn => {
        if (btn.innerText.startsWith(pl) || (pl === 'All' && btn.innerText.startsWith('All Playlists'))) {
          btn.className = 'playlist-btn px-3 py-1 rounded-lg text-xs font-semibold whitespace-nowrap bg-blue-600 text-white transition-all';
        } else {
          btn.className = 'playlist-btn px-3 py-1 rounded-lg text-xs font-semibold whitespace-nowrap bg-slate-800 text-slate-400 hover:text-slate-200 hover:bg-slate-700 transition-all';
        }
      });
      renderCards();
    }

    function setStatusFilter(status) {
      currentStatusFilter = status;
      ['all', 'todo', 'in_progress', 'done'].forEach(s => {
        const btn = document.getElementById(`filter-status-${s}`);
        if (s === status) {
          btn.className = 'status-btn px-3 py-1.5 rounded-lg text-xs font-semibold bg-blue-600 text-white transition-all';
        } else {
          btn.className = 'status-btn px-3 py-1.5 rounded-lg text-xs font-semibold text-slate-400 hover:text-slate-200 transition-all';
        }
      });
      renderCards();
    }

    function updateStats() {
      const totalVideos = rawVideos.length;
      let totalTasks = 0;
      let completedTasks = 0;
      let doneVideos = 0;

      rawVideos.forEach(v => {
        const vState = appState[v.id];
        if (vState) {
          if (vState.status === 'done') doneVideos++;
          (vState.tasks || []).forEach(t => {
            totalTasks++;
            if (t.done) completedTasks++;
          });
        }
      });

      document.getElementById('stat-total-videos').innerText = totalVideos;
      document.getElementById('stat-tasks-completed').innerText = `${completedTasks} / ${totalTasks}`;
      document.getElementById('stat-videos-done').innerText = `${doneVideos} / ${totalVideos}`;
      
      const pct = totalTasks > 0 ? Math.round((completedTasks / totalTasks) * 100) : 0;
      document.getElementById('stat-progress-bar').style.width = `${pct}%`;
    }

    function toggleTask(videoId, taskId) {
      const vState = appState[videoId];
      if (!vState) return;
      const task = vState.tasks.find(t => t.id === taskId);
      if (task) {
        task.done = !task.done;
        // Auto update status if all tasks done
        const allDone = vState.tasks.every(t => t.done);
        if (allDone && vState.status !== 'done') {
          vState.status = 'done';
        } else if (!allDone && vState.status === 'done') {
          vState.status = 'in_progress';
        }
        saveState(appState);
        updateStats();
        renderCards();
      }
    }

    function addCustomTask(videoId) {
      const input = document.getElementById(`new-task-input-${videoId}`);
      const text = input.value.trim();
      if (!text) return;
      const vState = appState[videoId];
      if (!vState) return;
      vState.tasks.push({
        id: 'cust_' + Date.now(),
        text: text,
        done: false
      });
      input.value = '';
      saveState(appState);
      updateStats();
      renderCards();
    }

    function deleteTask(videoId, taskId) {
      const vState = appState[videoId];
      if (!vState) return;
      vState.tasks = vState.tasks.filter(t => t.id !== taskId);
      saveState(appState);
      updateStats();
      renderCards();
    }

    function setVideoStatus(videoId, status) {
      if (!appState[videoId]) return;
      appState[videoId].status = status;
      if (status === 'done') {
        appState[videoId].tasks.forEach(t => t.done = true);
      }
      saveState(appState);
      updateStats();
      renderCards();
    }

    function setVideoPriority(videoId, priority) {
      if (!appState[videoId]) return;
      appState[videoId].priority = priority;
      saveState(appState);
      renderCards();
    }

    function updateNotes(videoId, value) {
      if (!appState[videoId]) return;
      appState[videoId].notes = value;
      saveState(appState);
    }

    function openModal(videoId, title) {
      document.getElementById('modal-title').innerText = title;
      document.getElementById('modal-iframe').src = `https://www.youtube.com/embed/${videoId}?autoplay=1`;
      document.getElementById('video-modal').classList.remove('hidden');
      document.getElementById('video-modal').classList.add('flex');
    }

    function closeModal() {
      document.getElementById('modal-iframe').src = '';
      document.getElementById('video-modal').classList.add('hidden');
      document.getElementById('video-modal').classList.remove('flex');
    }

    function resetAllTasks() {
      if (confirm('Are you sure you want to reset all tasks and progress to default?')) {
        localStorage.removeItem(STORAGE_KEY);
        appState = loadState();
        updateStats();
        renderCards();
      }
    }

    function exportMarkdown() {
      let md = `# YouTube Video Research & Action Plan\\n\\n`;
      md += `**Account:** info@pexabo.com (Rifat Erdem Sahin)\\n`;
      md += `**Total Videos:** ${rawVideos.length}\\n`;
      md += `**Generated:** ${new Date().toLocaleString()}\\n\\n`;
      md += `--- \\n\\n`;

      rawVideos.forEach((v, idx) => {
        const vState = appState[v.id] || { status: 'todo', priority: 'medium', tasks: [], notes: '' };
        const statusEmoji = vState.status === 'done' ? '✅ DONE' : vState.status === 'in_progress' ? '🔄 IN PROGRESS' : '⏳ TO DO';
        md += `### ${idx + 1}. ${v.title}\\n`;
        md += `- **URL:** ${v.url}\\n`;
        md += `- **Channel:** ${v.channelTitle || 'Rifat Erdem Sahin'} | **Views:** ${v.viewCount || 0}\\n`;
        md += `- **Playlists:** ${(v.playlists || []).join(', ')}\\n`;
        md += `- **Status:** ${statusEmoji} | **Priority:** ${vState.priority.toUpperCase()}\\n\\n`;
        
        md += `#### Tasks & Action Items:\\n`;
        vState.tasks.forEach(t => {
          md += `- [${t.done ? 'x' : ' '}] ${t.text}\\n`;
        });
        
        if (vState.notes && vState.notes.trim()) {
          md += `\\n**Notes / Takeaways:**\\n> ${vState.notes.replace(/\\n/g, '\\n> ')}\\n`;
        }
        md += `\\n---\\n\\n`;
      });

      const blob = new Blob([md], { type: 'text/markdown;charset=utf-8;' });
      const link = document.createElement('a');
      link.href = URL.createObjectURL(blob);
      link.download = `YouTube_Action_Plan_${new Date().toISOString().slice(0, 10)}.md`;
      link.click();
    }

    function renderCards() {
      const search = document.getElementById('search-input').value.toLowerCase().trim();
      const container = document.getElementById('video-cards-container');
      const emptyState = document.getElementById('empty-state');

      const filtered = rawVideos.filter(v => {
        // Playlist filter
        if (currentPlaylistFilter !== 'All') {
          if (!(v.playlists || []).includes(currentPlaylistFilter)) return false;
        }

        // Status filter
        const vState = appState[v.id] || { status: 'todo' };
        if (currentStatusFilter !== 'all') {
          if (vState.status !== currentStatusFilter) return false;
        }

        // Search filter
        if (search) {
          const matchTitle = v.title.toLowerCase().includes(search);
          const matchDesc = (v.description || '').toLowerCase().includes(search);
          const matchChannel = (v.channelTitle || '').toLowerCase().includes(search);
          const matchTags = (v.tags || []).some(t => t.toLowerCase().includes(search));
          if (!matchTitle && !matchDesc && !matchChannel && !matchTags) return false;
        }

        return true;
      });

      if (filtered.length === 0) {
        container.innerHTML = '';
        emptyState.classList.remove('hidden');
        return;
      }

      emptyState.classList.add('hidden');

      let html = '';
      filtered.forEach(v => {
        const vState = appState[v.id] || { status: 'todo', priority: 'medium', tasks: [], notes: '' };
        const durationFormatted = formatDuration(v.duration);
        const priorityColors = {
          high: 'bg-rose-500/10 text-rose-400 border-rose-500/30',
          medium: 'bg-amber-500/10 text-amber-400 border-amber-500/30',
          low: 'bg-slate-500/10 text-slate-400 border-slate-500/30'
        };

        const statusBadge = {
          todo: '<span class="px-2.5 py-1 rounded-full text-xs font-semibold bg-slate-800 text-slate-300 border border-slate-700">⏳ To Watch</span>',
          in_progress: '<span class="px-2.5 py-1 rounded-full text-xs font-semibold bg-blue-500/15 text-blue-400 border border-blue-500/30">⚡ In Progress</span>',
          done: '<span class="px-2.5 py-1 rounded-full text-xs font-semibold bg-emerald-500/15 text-emerald-400 border border-emerald-500/30">✅ Completed</span>'
        }[vState.status];

        html += `
        <div class="glass-panel rounded-2xl border border-slate-800/80 hover:border-slate-700 transition-all flex flex-col overflow-hidden shadow-xl">
          <!-- Card Header & Media Preview -->
          <div class="p-5 border-b border-slate-800/60">
            <div class="flex flex-col sm:flex-row gap-4 items-start">
              <!-- Thumbnail with Play Button -->
              <div class="relative group rounded-xl overflow-hidden flex-shrink-0 w-full sm:w-48 aspect-video bg-slate-950 border border-slate-800">
                <img src="${v.thumbnail}" alt="${v.title}" class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300" />
                <div class="absolute inset-0 bg-black/40 group-hover:bg-black/20 flex items-center justify-center transition-colors">
                  <button onclick="openModal('${v.id}', '${v.title.replace(/'/g, "\\\\'")}')" class="w-10 h-10 rounded-full bg-blue-600/90 text-white flex items-center justify-center shadow-lg group-hover:scale-110 active:scale-95 transition-transform">
                    <i class="fa-solid fa-play text-sm ml-0.5"></i>
                  </button>
                </div>
                ${durationFormatted ? `<span class="absolute bottom-1.5 right-1.5 px-1.5 py-0.5 rounded bg-black/80 text-[10px] font-mono text-slate-200">${durationFormatted}</span>` : ''}
              </div>

              <!-- Title & Meta -->
              <div class="flex-1 min-w-0">
                <div class="flex items-center gap-2 mb-1.5 flex-wrap">
                  ${statusBadge}
                  <span class="px-2 py-0.5 rounded-full text-[11px] font-medium border ${priorityColors[vState.priority]}">
                    ${vState.priority.toUpperCase()}
                  </span>
                  ${(v.playlists || []).map(p => `<span class="px-2 py-0.5 rounded-md text-[10px] font-medium bg-slate-800/80 text-slate-400 border border-slate-700/60 truncate max-w-[140px]">${p}</span>`).join('')}
                </div>

                <a href="${v.url}" target="_blank" class="font-bold text-base text-slate-100 hover:text-blue-400 transition-colors line-clamp-2 leading-snug">
                  ${v.title}
                </a>

                <div class="flex items-center gap-3 text-xs text-slate-400 mt-2">
                  <span class="flex items-center gap-1"><i class="fa-solid fa-user-circle text-blue-400"></i> ${v.channelTitle || 'Rifat Erdem Sahin'}</span>
                  <span class="flex items-center gap-1"><i class="fa-solid fa-eye text-slate-500"></i> ${parseInt(v.viewCount || 0).toLocaleString()} views</span>
                  <a href="${v.url}" target="_blank" class="text-blue-400 hover:underline flex items-center gap-1 ml-auto">
                    Watch on YouTube <i class="fa-solid fa-arrow-up-right-from-square text-[10px]"></i>
                  </a>
                </div>
              </div>
            </div>
          </div>

          <!-- Action Tasks Checklist -->
          <div class="p-5 flex-1 flex flex-col justify-between bg-slate-900/30">
            <div>
              <div class="flex items-center justify-between mb-3">
                <h4 class="text-xs font-bold uppercase tracking-wider text-slate-400 flex items-center gap-1.5">
                  <i class="fa-solid fa-list-check text-blue-400"></i> Action Items & Tasks
                </h4>
                <div class="flex items-center gap-2">
                  <!-- Status selector -->
                  <select onchange="setVideoStatus('${v.id}', this.value)" class="bg-slate-950 border border-slate-800 rounded-lg px-2 py-1 text-xs text-slate-300 focus:outline-none focus:border-blue-500">
                    <option value="todo" ${vState.status === 'todo' ? 'selected' : ''}>To Watch</option>
                    <option value="in_progress" ${vState.status === 'in_progress' ? 'selected' : ''}>In Progress</option>
                    <option value="done" ${vState.status === 'done' ? 'selected' : ''}>Done</option>
                  </select>

                  <!-- Priority selector -->
                  <select onchange="setVideoPriority('${v.id}', this.value)" class="bg-slate-950 border border-slate-800 rounded-lg px-2 py-1 text-xs text-slate-300 focus:outline-none focus:border-blue-500">
                    <option value="high" ${vState.priority === 'high' ? 'selected' : ''}>High Priority</option>
                    <option value="medium" ${vState.priority === 'medium' ? 'selected' : ''}>Medium Priority</option>
                    <option value="low" ${vState.priority === 'low' ? 'selected' : ''}>Low Priority</option>
                  </select>
                </div>
              </div>

              <!-- Task List items -->
              <div class="space-y-2">
                ${vState.tasks.map(t => `
                  <div class="flex items-start justify-between gap-2 p-2 rounded-xl bg-slate-950/60 border border-slate-800/60 hover:border-slate-700/80 transition-colors group">
                    <label class="flex items-start gap-2.5 cursor-pointer flex-1 min-w-0">
                      <input type="checkbox" ${t.done ? 'checked' : ''} onchange="toggleTask('${v.id}', '${t.id}')" 
                             class="mt-0.5 rounded border-slate-700 bg-slate-900 text-blue-600 focus:ring-blue-500 focus:ring-offset-slate-950 cursor-pointer" />
                      <span class="text-xs ${t.done ? 'line-through text-slate-500' : 'text-slate-300'} select-none leading-relaxed break-words">
                        ${t.text}
                      </span>
                    </label>
                    <button onclick="deleteTask('${v.id}', '${t.id}')" class="opacity-0 group-hover:opacity-100 text-slate-500 hover:text-rose-400 p-1 text-xs transition-opacity">
                      <i class="fa-solid fa-trash"></i>
                    </button>
                  </div>
                `).join('')}
              </div>

              <!-- Add Custom Task Form -->
              <div class="flex items-center gap-2 mt-3">
                <input type="text" id="new-task-input-${v.id}" placeholder="Add custom task or action item..." 
                       onkeydown="if(event.key === 'Enter') addCustomTask('${v.id}')"
                       class="flex-1 bg-slate-950 border border-slate-800 rounded-xl px-3 py-1.5 text-xs text-slate-300 placeholder-slate-600 focus:outline-none focus:border-blue-500" />
                <button onclick="addCustomTask('${v.id}')" class="px-3 py-1.5 rounded-xl bg-blue-600 hover:bg-blue-500 text-white text-xs font-semibold shadow-sm transition-all">
                  <i class="fa-solid fa-plus"></i> Add
                </button>
              </div>
            </div>

            <!-- Notes & Key Takeaways Area -->
            <div class="mt-4 pt-3 border-t border-slate-800/60">
              <div class="flex items-center justify-between mb-1.5">
                <span class="text-[11px] font-semibold text-slate-400 flex items-center gap-1"><i class="fa-regular fa-note-sticky text-amber-400"></i> Research Notes & Next Steps:</span>
                <span class="text-[10px] text-slate-600">Auto-saves locally</span>
              </div>
              <textarea rows="2" placeholder="Capture specific ideas, tools to install, code repos, or key takeaways..." 
                        oninput="updateNotes('${v.id}', this.value)"
                        class="w-full bg-slate-950/80 border border-slate-800 rounded-xl p-2.5 text-xs text-slate-200 placeholder-slate-600 focus:outline-none focus:border-blue-500 resize-none font-sans custom-scrollbar">${vState.notes || ''}</textarea>
            </div>
          </div>
        </div>
        `;
      });

      container.innerHTML = html;
    }

    // Initialize
    window.addEventListener('DOMContentLoaded', () => {
      initFilters();
      updateStats();
      renderCards();
    });
  </script>
</body>
</html>
"""

html_final = html_template.replace("__VIDEOS_DATA__", videos_json_str)

with open(os.path.join(BASE_DIR, 'index.html'), 'w', encoding='utf-8') as f:
    f.write(html_final)

print("Generated index.html successfully!")
