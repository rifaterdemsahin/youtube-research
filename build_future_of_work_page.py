#!/usr/bin/env python3
"""
Builds future-of-work.html presenting Future of Work & AI outlier findings.
Top 10 outliers placed prominently at the top, followed by pattern analysis,
actionable video ideas, and full interactive data explorer.
"""

import json
import os
import glob

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Find newest future of work long json
fow_files = sorted(glob.glob(os.path.join(BASE_DIR, 'future_of_work_long_*.json')))

fow_data = []
if fow_files:
    with open(fow_files[-1], 'r', encoding='utf-8') as f:
        fow_data = json.load(f).get('results', [])

# Curate top 10 English future of work outliers
non_en_channels = {'Alerte IA', 'Mishkat By SM', 'Fresher Ki Naukri', 'WeLe', 'The Second Act Clips', 'Waphire'}

curated_10 = []
analyses = {
    "What Will Pay Bills When AI Takes Your Job? | Elon Musk": {
        "why": "Deep personal cash-flow anxiety hook ('pay bills') combined with high-profile authority ('Elon Musk') on universal basic income and displacement.",
        "spike_type": "Universal Financial Anxiety Spike (45.2x vs channel avg)",
        "theme": "Macro Economics & Universal Basic Income"
    },
    "I Tried to Fail an AI Job Interview by Speaking Gibberish": {
        "why": "Adversarial humor targeting hated automated AI recruiter screening bots (HireVue style). Millions of job-seekers crave this catharsis.",
        "spike_type": "Viral Cathartic Test (91.4x vs channel avg)",
        "theme": "AI Hiring Bots & Interview Hacks"
    },
    "Oyster’s Hadi Moussa on AI, Hiring and the Future of Work": {
        "why": "Insightful executive perspective on global distributed teams, AI-augmented cross-border hiring, and future workforce architecture.",
        "spike_type": "Executive Long-form Teardown (0.5x vs channel avg)",
        "theme": "Global Remote Workforce & AI"
    },
    "Microsoft's CEO Just Explained the Future of Software Engineering": {
        "why": "Satya Nadella explaining GitHub Copilot Workspace, agentic coding, and developer transition from syntax writing to system architecture.",
        "spike_type": "Authority Industry Vision Outlier (76.2x vs channel avg)",
        "theme": "Developer & Engineering Careers"
    },
    "Anthropic Revealed Which Jobs AI Will Replace First In 2027": {
        "why": "Year anchor ('2027') paired with frontier lab authority ('Anthropic') creates urgent insider credibility on cognitive automation schedules.",
        "spike_type": "Insider Research Forecast Spike (34.3x vs channel avg)",
        "theme": "Cognitive Replacement Timelines"
    },
    "The AI Job Interviewer Everyone Is Breaking": {
        "why": "Practical technical breakdown of candidate prompt injections and semantic bypasses against automated HR screening engines.",
        "spike_type": "Defensive Counter-Tactic Outlier (10.4x vs channel avg)",
        "theme": "AI Gatekeepers & Prompt Injection"
    },
    "How Fast Will AI Replace Your Job?": {
        "why": "Data-heavy occupational breakdown comparing routine vs non-routine labor. Channel achieved multiple outliers on this exact topic.",
        "spike_type": "Repeat Outlier Channel (7.4x vs channel avg)",
        "theme": "Occupational Displacement Modeling"
    },
    "The AI Layoff Trap: If AI takes our jobs, who buys stuff?": {
        "why": "Engaging macroeconomic paradox: the Henry Ford wage cycle vs corporate AI automation. Highly shareable across LinkedIn and Reddit.",
        "spike_type": "Repeat Outlier Channel (12.2x vs channel avg)",
        "theme": "The Consumption & Layoff Trap"
    },
    "Crossworknet | AI Workforce Core Values for the Future of Work": {
        "why": "Ethical and operational framework for human-in-the-loop hybrid AI workforces. Micro-channel breakout.",
        "spike_type": "Micro-Channel Breakout (1.0x vs channel avg)",
        "theme": "Human-AI Hybrid Operating Model"
    },
    "Which Type of Work Will AI Replace First?": {
        "why": "Sober, non-hype comparison of physical vs cognitive vs interpersonal roles. Second major outlier from Sal Explains.",
        "spike_type": "Repeat Outlier Channel (3.3x vs channel avg)",
        "theme": "Task & Skill Decomposition"
    }
}

for r in fow_data:
    if r['channel'] in non_en_channels:
        continue
    if any(w in r['title'].lower() for w in ['khatam', 'naukri', 'karega', 'aap ki', 'hindi', 'urdu', 'la nouvelle']):
        continue
    detail = analyses.get(r['title'], {
        "why": "Engaging analysis of AI automation, workforce disruption, or future career survival.",
        "spike_type": f"{'One-off Spike' if (r.get('vs_channel_avg') or 0) > 10 else 'Channel on the Rise'} ({r.get('vs_channel_avg')}x vs avg)",
        "theme": "Future of Work & Careers"
    })
    curated_10.append({**r, **detail})
    if len(curated_10) == 10:
        break

curated_json = json.dumps(curated_10, ensure_ascii=False)
fow_json = json.dumps(fow_data, ensure_ascii=False)

html = r"""<!DOCTYPE html>
<html lang="en" class="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Future of Work & AI: Outlier Scout | YouTube Research</title>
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
            },
            darkbg: '#0A0E17',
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
    body { font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif; }
    .custom-scrollbar::-webkit-scrollbar { width: 6px; height: 6px; }
    .custom-scrollbar::-webkit-scrollbar-track { background: rgba(15, 23, 42, 0.6); }
    .custom-scrollbar::-webkit-scrollbar-thumb { background: #334155; border-radius: 9999px; }
    .glow-card:hover {
      box-shadow: 0 0 25px -5px rgba(16, 185, 129, 0.25);
      border-color: rgba(16, 185, 129, 0.4);
    }
  </style>
</head>
<body class="bg-[#0A0E17] text-slate-100 min-h-screen custom-scrollbar selection:bg-emerald-500 selection:text-white">

  <!-- Shared Top Navigation Header -->
  <header class="sticky top-0 z-40 border-b border-slate-800/80 bg-[#0A0E17]/90 backdrop-blur-md">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
      <div class="flex items-center space-x-3">
        <div class="w-10 h-10 rounded-xl bg-gradient-to-tr from-emerald-500 to-teal-500 flex items-center justify-center text-white shadow-lg shadow-emerald-500/20">
          <i class="fa-solid fa-briefcase text-lg"></i>
        </div>
        <div>
          <h1 class="font-bold text-lg leading-none text-white flex items-center gap-2">
            Future of Work & AI Scout
            <span class="text-xs px-2 py-0.5 rounded-full bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">Workforce Focus</span>
          </h1>
          <p class="text-xs text-slate-400 mt-1">Jobs, Labor Markets, Career Displacement & Agentic Organizations</p>
        </div>
      </div>

      <!-- Shared Menu Links -->
      <nav class="flex items-center space-x-2">
        <a href="index.html" class="px-3 py-1.5 rounded-lg text-xs font-medium text-slate-300 hover:text-white hover:bg-slate-800/80 border border-transparent hover:border-slate-700 flex items-center gap-1.5 transition-all">
          <i class="fa-solid fa-chart-pie text-blue-400"></i> <span class="hidden sm:inline">Research Dashboard</span>
        </a>
        <a href="ai-niche-bot.html" class="px-3 py-1.5 rounded-lg text-xs font-medium text-slate-300 hover:text-white hover:bg-slate-800/80 border border-transparent hover:border-slate-700 flex items-center gap-1.5 transition-all">
          <i class="fa-solid fa-bolt text-amber-400"></i> <span class="hidden sm:inline">AI Outliers</span>
        </a>
        <a href="future-of-work.html" class="px-3 py-1.5 rounded-lg text-xs font-semibold text-white bg-emerald-500/20 border border-emerald-500/40 flex items-center gap-1.5 transition-all">
          <i class="fa-solid fa-briefcase text-emerald-400"></i> Future of Work
        </a>
        <a href="https://github.com/rifaterdemsahin/youtube-research" target="_blank" class="px-2.5 py-1.5 rounded-lg text-xs font-medium text-slate-400 hover:text-slate-200 hover:bg-slate-800/60 flex items-center gap-1.5 transition-all">
          <i class="fa-brands fa-github text-slate-400"></i> <span class="hidden md:inline">GitHub</span>
        </a>
      </nav>
    </div>
  </header>

  <!-- Main Container -->
  <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 space-y-10">

    <!-- TOP SECTION: Executive Findings Summary -->
    <section class="space-y-6">
      <div class="relative overflow-hidden rounded-2xl border border-slate-800 bg-gradient-to-r from-slate-900 via-slate-900/90 to-emerald-950/30 p-6 md:p-8 shadow-2xl">
        <div class="absolute -right-10 -bottom-10 w-64 h-64 bg-emerald-500/10 rounded-full blur-3xl pointer-events-none"></div>
        <div class="relative z-10 flex flex-col md:flex-row md:items-center justify-between gap-6">
          <div>
            <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-500/10 border border-emerald-500/20 text-emerald-300 text-xs font-semibold uppercase tracking-wider mb-3">
              <i class="fa-solid fa-circle-check text-[10px]"></i> Future of Work & AI Edition
            </div>
            <h2 class="text-2xl md:text-3xl font-extrabold text-white tracking-tight">
              Top 10 Future of Work Outliers: AI Jobs, Hiring Bots & Macro Shifts
            </h2>
            <p class="text-slate-300 text-sm mt-2 max-w-3xl leading-relaxed">
              Targeted scout analysis of videos where views outpaced subscriber counts by <strong>58x to 494x</strong>. Focus: AI career anxiety, automated HR screening, white-collar displacement, and the rise of 1-person agentic companies.
            </p>
          </div>
          <div class="flex flex-wrap items-center gap-3">
            <a href="future-of-work-ai-report.md" target="_blank" class="px-4 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-xs font-semibold text-slate-200 border border-slate-700 flex items-center gap-2 shadow-sm transition-all hover:scale-105">
              <i class="fa-solid fa-file-lines text-emerald-400"></i> Read Markdown Report
            </a>
          </div>
        </div>

        <!-- Metrics Grid -->
        <div class="grid grid-cols-2 sm:grid-cols-4 gap-4 mt-8 pt-6 border-t border-slate-800/80">
          <div class="p-3.5 rounded-xl bg-slate-800/40 border border-slate-800">
            <p class="text-xs text-slate-400 font-medium">Top Outlier Factor</p>
            <p class="text-2xl font-black text-emerald-400 mt-1">493.8x</p>
            <p class="text-[11px] text-slate-500 mt-0.5">What Will Pay Bills | Elon Musk</p>
          </div>
          <div class="p-3.5 rounded-xl bg-slate-800/40 border border-slate-800">
            <p class="text-xs text-slate-400 font-medium">Top 10 Average Factor</p>
            <p class="text-2xl font-black text-teal-400 mt-1">260.6x</p>
            <p class="text-[11px] text-slate-500 mt-0.5">Across verified Future of Work niche</p>
          </div>
          <div class="p-3.5 rounded-xl bg-slate-800/40 border border-slate-800">
            <p class="text-xs text-slate-400 font-medium">Repeat Outlier Channels</p>
            <p class="text-2xl font-black text-blue-400 mt-1">Sal Explains & Distilled AI</p>
            <p class="text-[11px] text-slate-500 mt-0.5">Multiple breakout videos per channel</p>
          </div>
          <div class="p-3.5 rounded-xl bg-slate-800/40 border border-slate-800">
            <p class="text-xs text-slate-400 font-medium">Dominant Emotion</p>
            <p class="text-2xl font-black text-amber-400 mt-1">Financial Cash Flow</p>
            <p class="text-[11px] text-slate-500 mt-0.5">Bills, rent & interview screening</p>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION: THE TOP 10 FINDINGS PLACED ON TOP -->
    <section class="space-y-6">
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <div class="flex items-center gap-2">
            <span class="w-2.5 h-2.5 rounded-full bg-emerald-400 animate-pulse"></span>
            <h3 class="text-xl font-bold text-white tracking-tight">Top 10 Future of Work Outliers Ranked</h3>
          </div>
          <p class="text-xs text-slate-400 mt-1">Ranked by Views-to-Subscriber Outlier Factor. Sourced directly from YouTube Data API v3 collector dataset.</p>
        </div>
      </div>

      <!-- Top 10 Cards Grid -->
      <div id="top10FowGrid" class="space-y-4">
        <!-- Rendered by JavaScript -->
      </div>
    </section>

    <!-- SECTION: CROSS-LIST PATTERN INTELLIGENCE -->
    <section class="space-y-6 pt-4 border-t border-slate-800">
      <div>
        <h3 class="text-xl font-bold text-white tracking-tight flex items-center gap-2">
          <i class="fa-solid fa-microscope text-emerald-400"></i> Future of Work Narrative Drivers
        </h3>
        <p class="text-xs text-slate-400 mt-1">The emotional catalysts and structural angles that make videos about AI and careers go viral.</p>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-3 gap-5">
        <!-- Pattern 1 -->
        <div class="p-5 rounded-2xl bg-slate-900/60 border border-slate-800/80 space-y-3">
          <div class="w-9 h-9 rounded-lg bg-emerald-500/10 text-emerald-400 flex items-center justify-center font-bold text-base">
            <i class="fa-solid fa-sack-dollar"></i>
          </div>
          <h4 class="font-bold text-slate-200 text-sm">Personal Survival Over Tech Jargon</h4>
          <p class="text-xs text-slate-400 leading-relaxed">
            The highest performing videos avoid dry algorithmic benchmarks and directly tackle <strong>personal financial survival</strong> ("What Will Pay Bills When AI Takes Your Job?"). Viewers care about cash flow, rent, mortgages, and salary protection.
          </p>
        </div>

        <!-- Pattern 2 -->
        <div class="p-5 rounded-2xl bg-slate-900/60 border border-slate-800/80 space-y-3">
          <div class="w-9 h-9 rounded-lg bg-teal-500/10 text-teal-400 flex items-center justify-center font-bold text-base">
            <i class="fa-solid fa-user-ninja"></i>
          </div>
          <h4 class="font-bold text-slate-200 text-sm">Adversarial HR Bot Counter-Tactics</h4>
          <p class="text-xs text-slate-400 leading-relaxed">
            Job seekers feel dehumanized by automated video interviews (HireVue style) and robotic resume screening. Videos that <strong>hack, test, or mock AI interviewers</strong> (Tyler vs AI: 2.8M views on 6k subs) achieve massive viral engagement and comment debate.
          </p>
        </div>

        <!-- Pattern 3 -->
        <div class="p-5 rounded-2xl bg-slate-900/60 border border-slate-800/80 space-y-3">
          <div class="w-9 h-9 rounded-lg bg-blue-500/10 text-blue-400 flex items-center justify-center font-bold text-base">
            <i class="fa-solid fa-calendar-check"></i>
          </div>
          <h4 class="font-bold text-slate-200 text-sm">Year Anchors & Specificity</h4>
          <p class="text-xs text-slate-400 leading-relaxed">
            Titles citing <strong>specific dates</strong> ("Which Jobs AI Will Replace First In 2027", "Future of Work 2026") vastly outperform vague "future" titles. Specificity creates urgent FOMO and forces viewers to click to verify their personal risk profile.
          </p>
        </div>
      </div>
    </section>

    <!-- SECTION: 5 ACTIONABLE VIDEO IDEAS -->
    <section class="space-y-6 pt-4 border-t border-slate-800">
      <div>
        <h3 class="text-xl font-bold text-white tracking-tight flex items-center gap-2">
          <i class="fa-solid fa-lightbulb text-emerald-400"></i> 5 Actionable Future of Work Video Ideas
        </h3>
        <p class="text-xs text-slate-400 mt-1">High-converting video concepts designed specifically for Rifat Erdem Sahin's channel.</p>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <!-- Idea 1 -->
        <div class="p-5 rounded-2xl bg-slate-900/70 border border-slate-800 hover:border-emerald-500/40 transition-all space-y-3">
          <div class="flex items-center justify-between">
            <span class="text-xs font-bold px-2.5 py-1 rounded-full bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">Idea #1 • Adversarial HR</span>
            <span class="text-[11px] text-slate-400">Tied to: <strong>Tyler vs AI (459x)</strong></span>
          </div>
          <h4 class="text-base font-bold text-white">"I Put 10 Resumes Through Real AI Recruiters: Here’s How to Rank #1"</h4>
          <p class="text-xs text-slate-300 leading-relaxed">
            <strong>Hook:</strong> Show side-by-side screening results of automated applicant tracking systems. Test invisible keywords, prompt injections, and formatting tricks to show candidates how to ethically beat the hiring bots.
          </p>
          <div class="text-[11px] text-slate-400 bg-slate-800/40 p-2.5 rounded-lg border border-slate-800">
            🎯 <strong>Target Format:</strong> 8–10 mins • High actionable value for active tech job seekers.
          </div>
        </div>

        <!-- Idea 2 -->
        <div class="p-5 rounded-2xl bg-slate-900/70 border border-slate-800 hover:border-blue-500/40 transition-all space-y-3">
          <div class="flex items-center justify-between">
            <span class="text-xs font-bold px-2.5 py-1 rounded-full bg-blue-500/10 text-blue-400 border border-blue-500/20">Idea #2 • Tech Careers</span>
            <span class="text-[11px] text-slate-400">Tied to: <strong>Tech For Geeks / Satya Nadella (337x)</strong></span>
          </div>
          <h4 class="text-base font-bold text-white">"Satya Nadella & Anthropic Just Revealed the 3 Safe Developer Skills for 2027"</h4>
          <p class="text-xs text-slate-300 leading-relaxed">
            <strong>Hook:</strong> Cut through the 'coding is dead' hysteria. Break down Satya Nadella's vision of agent orchestration and why domain modeling, system architecture, and verification are becoming 10x more valuable than writing raw syntax.
          </p>
          <div class="text-[11px] text-slate-400 bg-slate-800/40 p-2.5 rounded-lg border border-slate-800">
            🎯 <strong>Target Format:</strong> 11 mins • Authoritative roadmap for developers and engineers.
          </div>
        </div>

        <!-- Idea 3 -->
        <div class="p-5 rounded-2xl bg-slate-900/70 border border-slate-800 hover:border-teal-500/40 transition-all space-y-3">
          <div class="flex items-center justify-between">
            <span class="text-xs font-bold px-2.5 py-1 rounded-full bg-teal-500/10 text-teal-400 border border-teal-500/20">Idea #3 • Solo Founder Swarms</span>
            <span class="text-[11px] text-slate-400">Tied to: <strong>G A T E D (494x) & Oyster (446x)</strong></span>
          </div>
          <h4 class="text-base font-bold text-white">"How 1 Person with AI Agents Does the Work of a 10-Person Company in 2026"</h4>
          <p class="text-xs text-slate-300 leading-relaxed">
            <strong>Hook:</strong> Demonstrate a complete operational infrastructure (customer research, content engine, sales outreach, code deployment) run by a single founder using orchestrated autonomous agents.
          </p>
          <div class="text-[11px] text-slate-400 bg-slate-800/40 p-2.5 rounded-lg border border-slate-800">
            🎯 <strong>Target Format:</strong> 13 mins • Practical live architecture demonstration.
          </div>
        </div>

        <!-- Idea 4 -->
        <div class="p-5 rounded-2xl bg-slate-900/70 border border-slate-800 hover:border-purple-500/40 transition-all space-y-3">
          <div class="flex items-center justify-between">
            <span class="text-xs font-bold px-2.5 py-1 rounded-full bg-purple-500/10 text-purple-400 border border-purple-500/20">Idea #4 • Macro Paradox</span>
            <span class="text-[11px] text-slate-400">Tied to: <strong>Distilled AI (77x)</strong></span>
          </div>
          <h4 class="text-base font-bold text-white">"The Trillion-Dollar AI Flaw: If Nobody Has a Job, Who Buys the Software?"</h4>
          <p class="text-xs text-slate-300 leading-relaxed">
            <strong>Hook:</strong> Illustrate the economic paradox when enterprises aggressively lay off workers to buy AI software that sells products to now-unemployed consumers. Explain why human compensation structures must evolve.
          </p>
          <div class="text-[11px] text-slate-400 bg-slate-800/40 p-2.5 rounded-lg border border-slate-800">
            🎯 <strong>Target Format:</strong> 6 mins • Clean animated explainer with universal appeal.
          </div>
        </div>

        <!-- Idea 5 -->
        <div class="p-5 rounded-2xl bg-slate-900/70 border border-slate-800 hover:border-amber-500/40 transition-all space-y-3 md:col-span-2">
          <div class="flex items-center justify-between">
            <span class="text-xs font-bold px-2.5 py-1 rounded-full bg-amber-500/10 text-amber-400 border border-amber-500/20">Idea #5 • Upbeat Counter-Narrative</span>
            <span class="text-[11px] text-slate-400">Tied to: <strong>Sal Explains (130x & 58x) & Husting With Monica (45x)</strong></span>
          </div>
          <h4 class="text-base font-bold text-white">"5 High-Paying Jobs AI Will Make Unstoppable (Not Replace) by 2028"</h4>
          <p class="text-xs text-slate-300 leading-relaxed">
            <strong>Hook:</strong> Invert the doom-and-gloom cycle. Identify the exact careers where human legal accountability, physical world complexity, and cross-functional negotiation make AI an income multiplier instead of a competitor.
          </p>
          <div class="text-[11px] text-slate-400 bg-slate-800/40 p-2.5 rounded-lg border border-slate-800">
            🎯 <strong>Target Format:</strong> 12 mins • Data-backed career survival guide.
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION: FULL DATASET EXPLORER -->
    <section class="space-y-6 pt-4 border-t border-slate-800">
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <h3 class="text-xl font-bold text-white tracking-tight flex items-center gap-2">
            <i class="fa-solid fa-database text-teal-400"></i> Future of Work Outlier Dataset (74 Videos)
          </h3>
          <p class="text-xs text-slate-400 mt-1">Explore all detected Future of Work & AI outliers with instant search, sorting, and metrics.</p>
        </div>
      </div>

      <!-- Search & Filters -->
      <div class="flex flex-col sm:flex-row gap-3">
        <div class="relative flex-1">
          <i class="fa-solid fa-magnifying-glass absolute left-3.5 top-3 text-slate-500 text-xs"></i>
          <input type="text" id="fowSearchInput" oninput="filterFowDataset()" placeholder="Search titles, channels, topics..." class="w-full pl-9 pr-4 py-2 rounded-xl bg-slate-900/80 border border-slate-800 text-xs text-slate-200 placeholder-slate-500 focus:outline-none focus:border-emerald-500 transition-colors" />
        </div>
        <select id="fowSortSelect" onchange="filterFowDataset()" class="px-3 py-2 rounded-xl bg-slate-900/80 border border-slate-800 text-xs text-slate-200 focus:outline-none focus:border-emerald-500">
          <option value="factor_desc">Sort: Outlier Factor (High to Low)</option>
          <option value="views_desc">Sort: Total Views</option>
          <option value="vpd_desc">Sort: Views Per Day</option>
          <option value="subs_asc">Sort: Smallest Channel Subs</option>
        </select>
      </div>

      <!-- Table Container -->
      <div class="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900/40">
        <table class="w-full text-left border-collapse text-xs">
          <thead>
            <tr class="border-b border-slate-800 bg-slate-900/80 text-slate-400 font-semibold uppercase text-[10px] tracking-wider">
              <th class="py-3 px-4">Rank / Factor</th>
              <th class="py-3 px-4">Title & URL</th>
              <th class="py-3 px-4">Channel</th>
              <th class="py-3 px-4">Views</th>
              <th class="py-3 px-4">Subs</th>
              <th class="py-3 px-4">Velocity</th>
              <th class="py-3 px-4">vs Avg</th>
              <th class="py-3 px-4">Duration</th>
            </tr>
          </thead>
          <tbody id="fowTableBody" class="divide-y divide-slate-800/60 text-slate-300">
            <!-- Rendered by JavaScript -->
          </tbody>
        </table>
      </div>
    </section>

  </main>

  <footer class="mt-16 border-t border-slate-800/80 py-8 text-center text-xs text-slate-500">
    <p>Future of Work & AI Scout • YouTube Research System for <a href="https://github.com/rifaterdemsahin" class="text-slate-400 hover:text-white underline">Rifat Erdem Sahin</a></p>
    <p class="mt-1">Generated via YouTube Data API v3 & Azure Key Vault Credentials</p>
  </footer>

  <!-- Data & Logic Scripts -->
  <script>
    const TOP_10_FOW = __TOP_10_FOW__;
    const FOW_DATA = __FOW_DATA__;

    function renderFowTop10() {
      const container = document.getElementById('top10FowGrid');
      container.innerHTML = TOP_10_FOW.map((item, index) => {
        const rank = index + 1;
        const rankColors = [
          'from-emerald-400 to-teal-500 text-slate-950 font-black',
          'from-teal-300 to-cyan-400 text-slate-950 font-black',
          'from-slate-300 to-slate-400 text-slate-950 font-black',
        ];
        const defaultRank = 'from-slate-800 to-slate-700 text-slate-300 font-bold';
        const badgeColor = rank <= 3 ? rankColors[rank - 1] : defaultRank;

        return `
          <div class="p-5 rounded-2xl bg-slate-900/80 border border-slate-800/90 glow-card transition-all space-y-4">
            <div class="flex flex-col md:flex-row md:items-start justify-between gap-4">
              <div class="flex items-start gap-3.5">
                <div class="w-8 h-8 rounded-xl bg-gradient-to-br ${badgeColor} flex items-center justify-center text-sm shadow-md shrink-0">
                  #${rank}
                </div>
                <div>
                  <h4 class="text-base font-bold text-white hover:text-emerald-400 transition-colors leading-snug">
                    <a href="${item.video_url}" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 group">
                      ${item.title}
                      <i class="fa-solid fa-arrow-up-right-from-square text-xs text-slate-500 group-hover:text-emerald-400 transition-colors"></i>
                    </a>
                  </h4>
                  <div class="flex flex-wrap items-center gap-2 mt-2 text-xs text-slate-400">
                    <a href="${item.channel_url}" target="_blank" class="font-medium text-slate-300 hover:text-white flex items-center gap-1">
                      <i class="fa-brands fa-youtube text-red-500"></i> ${item.channel}
                    </a>
                    <span>•</span>
                    <span class="text-slate-300 font-semibold">${item.views.toLocaleString()} views</span>
                    <span>•</span>
                    <span>${item.subscribers.toLocaleString()} subscribers</span>
                    <span>•</span>
                    <span class="px-2 py-0.5 rounded bg-slate-800 text-slate-300 font-mono text-[11px]">${Math.round(item.duration_sec / 60)} mins</span>
                    <span class="px-2 py-0.5 rounded bg-emerald-500/10 text-emerald-400 text-[11px] border border-emerald-500/20">${item.theme || 'Future of Work'}</span>
                  </div>
                </div>
              </div>

              <!-- Factor Badge -->
              <div class="flex sm:flex-col items-center sm:items-end justify-between gap-1 shrink-0 pt-2 sm:pt-0 border-t sm:border-0 border-slate-800">
                <div class="px-3 py-1 rounded-xl bg-gradient-to-r from-emerald-500/20 to-teal-500/20 border border-emerald-500/30 text-emerald-300 text-sm font-extrabold flex items-center gap-1.5 shadow-sm">
                  <i class="fa-solid fa-bolt text-emerald-400"></i> ${item.outlier_factor.toLocaleString()}x Factor
                </div>
                <div class="text-[11px] text-slate-400 flex items-center gap-2 sm:gap-1 mt-1">
                  <span>${item.views_per_day.toLocaleString()} views/day</span>
                  <span class="hidden sm:inline">•</span>
                  <span class="text-emerald-400 font-medium">${item.vs_channel_avg}x vs channel avg</span>
                </div>
              </div>
            </div>

            <!-- Deep Dive Diagnostic Card -->
            <div class="grid grid-cols-1 md:grid-cols-3 gap-3 pt-3 border-t border-slate-800/60 text-xs">
              <div class="md:col-span-2 p-3 rounded-xl bg-slate-800/40 border border-slate-800">
                <p class="text-slate-400 font-semibold flex items-center gap-1.5 mb-1 text-[11px] uppercase tracking-wider text-emerald-400/90">
                  <i class="fa-solid fa-wand-magic-sparkles"></i> Why It Succeeded
                </p>
                <p class="text-slate-300 leading-relaxed">${item.why}</p>
              </div>
              <div class="p-3 rounded-xl bg-slate-800/40 border border-slate-800 flex flex-col justify-between">
                <p class="text-slate-400 font-semibold flex items-center gap-1.5 mb-1 text-[11px] uppercase tracking-wider text-teal-400/90">
                  <i class="fa-solid fa-chart-line"></i> Spike Diagnostic
                </p>
                <p class="text-slate-200 font-medium">${item.spike_type}</p>
                <a href="${item.video_url}" target="_blank" class="mt-2 inline-flex items-center gap-1 text-[11px] text-emerald-400 hover:text-emerald-300 font-semibold">
                  Watch on YouTube <i class="fa-solid fa-chevron-right text-[9px]"></i>
                </a>
              </div>
            </div>
          </div>
        `;
      }).join('');
    }

    function filterFowDataset() {
      const query = (document.getElementById('fowSearchInput').value || '').toLowerCase();
      const sort = document.getElementById('fowSortSelect').value;

      let filtered = FOW_DATA.filter(r => {
        return r.title.toLowerCase().includes(query) ||
               r.channel.toLowerCase().includes(query) ||
               (r.tags || '').toLowerCase().includes(query);
      });

      if (sort === 'factor_desc') filtered.sort((a, b) => b.outlier_factor - a.outlier_factor);
      if (sort === 'views_desc') filtered.sort((a, b) => b.views - a.views);
      if (sort === 'vpd_desc') filtered.sort((a, b) => b.views_per_day - a.views_per_day);
      if (sort === 'subs_asc') filtered.sort((a, b) => a.subscribers - b.subscribers);

      const tbody = document.getElementById('fowTableBody');
      tbody.innerHTML = filtered.map((r, i) => `
        <tr class="hover:bg-slate-800/40 transition-colors">
          <td class="py-3 px-4 font-bold">
            <span class="inline-flex items-center gap-1 px-2 py-0.5 rounded bg-emerald-500/10 text-emerald-400 font-mono text-xs border border-emerald-500/20">
              ${r.outlier_factor}x
            </span>
          </td>
          <td class="py-3 px-4 max-w-md">
            <a href="${r.video_url}" target="_blank" class="font-medium text-slate-200 hover:text-emerald-400 transition-colors line-clamp-1">
              ${r.title}
            </a>
          </td>
          <td class="py-3 px-4 text-slate-400 whitespace-nowrap">${r.channel}</td>
          <td class="py-3 px-4 font-semibold text-slate-200 whitespace-nowrap">${r.views.toLocaleString()}</td>
          <td class="py-3 px-4 text-slate-400 whitespace-nowrap">${r.subscribers.toLocaleString()}</td>
          <td class="py-3 px-4 text-emerald-400 whitespace-nowrap">${r.views_per_day.toLocaleString()}/day</td>
          <td class="py-3 px-4 text-slate-300 whitespace-nowrap">${r.vs_channel_avg ? r.vs_channel_avg + 'x' : '—'}</td>
          <td class="py-3 px-4 text-slate-400 whitespace-nowrap">${Math.round(r.duration_sec / 60)}m</td>
        </tr>
      `).join('');
    }

    window.addEventListener('DOMContentLoaded', () => {
      renderFowTop10();
      filterFowDataset();
    });
  </script>
</body>
</html>
"""

html_final = html.replace("__TOP_10_FOW__", curated_json)
html_final = html_final.replace("__FOW_DATA__", fow_json)

out_path = os.path.join(BASE_DIR, 'future-of-work.html')
with open(out_path, 'w', encoding='utf-8') as f:
    f.write(html_final)

print(f"Generated future-of-work.html successfully at {out_path}!")
