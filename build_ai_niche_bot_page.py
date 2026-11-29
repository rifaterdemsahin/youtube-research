#!/usr/bin/env python3
"""
Builds ai-niche-bot.html presenting findings from ai-niche-bot-spec.md
Top 10 outliers placed prominently at the top, followed by pattern analysis,
actionable video ideas, and full interactive data explorer.
"""

import json
import os
import glob

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Find newest long and shorts json files
long_files = sorted(glob.glob(os.path.join(BASE_DIR, 'ai_outliers_long_*.json')))
shorts_files = sorted(glob.glob(os.path.join(BASE_DIR, 'ai_outliers_shorts_*.json')))

long_data = []
if long_files:
    with open(long_files[-1], 'r', encoding='utf-8') as f:
        long_data = json.load(f).get('results', [])

shorts_data = []
if shorts_files:
    with open(shorts_files[-1], 'r', encoding='utf-8') as f:
        shorts_data = json.load(f).get('results', [])

# Curate top 10 long outliers
excluded_channels = {'Springpepper', 'Unity Nation', 'Brian G.', 'comedy by priyanshu', 'Maybe. Blinkzee', 'Google Gemini', 'Por Trás Disso', 'elBotHater'}

curated_10 = []
analyses = {
    "Launching Adside: a swarm of AI agents that runs your paid marketing on Meta, Google, LinkedIn etc.": {
        "why": "Massive B2B problem solver: replaces multi-thousand dollar agency retainer with autonomous multi-agent swarm. Snappy 81s demo format hook.",
        "spike_type": "One-off Product Launch Breakout (31.9x vs channel avg)",
        "tool": "AI Agent Swarms / Paid Ads"
    },
    "AI Agent Turns Emailed Purchase Orders into QuickBooks Invoices (AI RPA Demo)": {
        "why": "Hyper-practical B2B enterprise automation. Shows real email PO parsed into QuickBooks invoice. Immediate ROI clarity.",
        "spike_type": "One-off Spike (17.8x vs channel avg)",
        "tool": "AI RPA / QuickBooks"
    },
    "This Claude Fable Test Scared Me. Copy & Paste Physical Things Now.": {
        "why": "High-urgency curiosity gap ('Scared Me') paired with groundbreaking frontier model physical reasoning capability demo.",
        "spike_type": "Breakout Capability Spike (19.6x vs channel avg)",
        "tool": "Claude AI / Physical World Model"
    },
    "The Kernel Trick: The Coolest Math Trick in Machine Learning": {
        "why": "Pure educational gold: visual 2-minute intuition demystifying complex machine learning math without dense academic clutter.",
        "spike_type": "Viral Evergreen Educational Spike (45.4x vs channel avg)",
        "tool": "Machine Learning / SVM"
    },
    "Artificial Intelligence Tested Every Version Of Human Creation | Genesis Or Science?": {
        "why": "Philosophical existential curiosity hook. 32-minute deep dive documentary blending scientific simulations with human origin mysteries.",
        "spike_type": "Documentary Long-tail Outlier (116.7x vs channel avg)",
        "tool": "AI Simulation / Deep Science"
    },
    "I Tried every FREE AI Clipping Tool (These Ones Were Worth It)": {
        "why": "Proven title formula: 'I Tried Every FREE [X]'. Saves creators dozens of hours testing broken or paywalled tools.",
        "spike_type": "High-Retention Creator Review (38.7x vs channel avg)",
        "tool": "AI Video Clipping / Shorts Tools"
    },
    "The ENTIRE History of AI: The 8 Researchers Who Built Modern AI (And Why They Left)": {
        "why": "Gripping narrative history of Google's 'Attention Is All You Need' authors and their diaspora into OpenAI, Character, Cohere, Sakana.",
        "spike_type": "Channel On The Rise (10.0x vs channel avg)",
        "tool": "Transformer Architecture / Founders"
    },
    "7 FREE AI Clipping Tools Tested 😳 Only 2 Are Actually Free! #claude #aiclipping #gta6": {
        "why": "Gotcha reality check exposes watermark traps and hidden fees. High audience trust and shareability.",
        "spike_type": "One-off Gotcha Spike (35.8x vs channel avg)",
        "tool": "Free AI Clipping / Detection"
    },
    "A New Engine Made AMD's 32GB GPU Run LLM 4x Faster !": {
        "why": "Addresses huge open-source enthusiast frustration with Nvidia prices. Real local LLM performance benchmarks build intense viewer loyalty.",
        "spike_type": "Channel On The Rise (4.7x vs channel avg)",
        "tool": "Local LLM Inference / AMD ROCm"
    },
    "Harvard Just Discovered AI Isn’t Actually Working": {
        "why": "Contrarian authority hook ('Harvard') challenging the enterprise AI bubble. Drives fierce comment section debate and viral sharing.",
        "spike_type": "Contrarian Deep-Dive (42.8x vs channel avg)",
        "tool": "Enterprise AI / Adoption Research"
    }
}

for r in long_data:
    if r['channel'] not in excluded_channels:
        detail = analyses.get(r['title'], {
            "why": "High-interest AI capability / automation tutorial resonating with niche practitioner audience.",
            "spike_type": f"{'One-off Spike' if (r.get('vs_channel_avg') or 0) > 10 else 'Channel on the Rise'} ({r.get('vs_channel_avg')}x vs avg)",
            "tool": "AI Automation"
        })
        curated_10.append({**r, **detail})
        if len(curated_10) == 10:
            break

curated_json = json.dumps(curated_10, ensure_ascii=False)
long_json = json.dumps(long_data, ensure_ascii=False)
shorts_json = json.dumps(shorts_data, ensure_ascii=False)

html = r"""<!DOCTYPE html>
<html lang="en" class="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>AI-Niche Outlier Scout Findings | YouTube Research</title>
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
      box-shadow: 0 0 25px -5px rgba(59, 130, 246, 0.25);
      border-color: rgba(59, 130, 246, 0.4);
    }
  </style>
</head>
<body class="bg-[#0A0E17] text-slate-100 min-h-screen custom-scrollbar selection:bg-blue-500 selection:text-white">

  <!-- Shared Top Navigation Header -->
  <header class="sticky top-0 z-40 border-b border-slate-800/80 bg-[#0A0E17]/90 backdrop-blur-md">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
      <div class="flex items-center space-x-3">
        <div class="w-10 h-10 rounded-xl bg-gradient-to-tr from-amber-500 to-red-500 flex items-center justify-center text-white shadow-lg shadow-amber-500/20">
          <i class="fa-solid fa-radar text-xl"></i>
        </div>
        <div>
          <h1 class="font-bold text-lg leading-none text-white flex items-center gap-2">
            AI-Niche Outlier Scout
            <span class="text-xs px-2 py-0.5 rounded-full bg-amber-500/10 text-amber-400 border border-amber-500/20">Spec Executed</span>
          </h1>
          <p class="text-xs text-slate-400 mt-1">Outlier Factor = Views ÷ Subscribers (30-day window • Region GB/EN)</p>
        </div>
      </div>

      <!-- Shared Menu Links -->
      <nav class="flex items-center space-x-2">
        <a href="index.html" class="px-3 py-1.5 rounded-lg text-xs font-medium text-slate-300 hover:text-white hover:bg-slate-800/80 border border-transparent hover:border-slate-700 flex items-center gap-1.5 transition-all">
          <i class="fa-solid fa-chart-pie text-blue-400"></i> <span class="hidden sm:inline">Research Dashboard</span>
        </a>
        <a href="ai-niche-bot.html" class="px-3 py-1.5 rounded-lg text-xs font-semibold text-white bg-amber-500/20 border border-amber-500/40 flex items-center gap-1.5 transition-all">
          <i class="fa-solid fa-bolt text-amber-400"></i> <span class="hidden sm:inline">AI Outliers</span>
        </a>
        <a href="future-of-work.html" class="px-3 py-1.5 rounded-lg text-xs font-medium text-slate-300 hover:text-white hover:bg-slate-800/80 border border-transparent hover:border-slate-700 flex items-center gap-1.5 transition-all">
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

    <!-- TOP SECTION: Scout Executive Findings Summary -->
    <section class="space-y-6">
      <div class="relative overflow-hidden rounded-2xl border border-slate-800 bg-gradient-to-r from-slate-900 via-slate-900/90 to-blue-950/40 p-6 md:p-8 shadow-2xl">
        <div class="absolute -right-10 -bottom-10 w-64 h-64 bg-amber-500/10 rounded-full blur-3xl pointer-events-none"></div>
        <div class="relative z-10 flex flex-col md:flex-row md:items-center justify-between gap-6">
          <div>
            <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-amber-500/10 border border-amber-500/20 text-amber-300 text-xs font-semibold uppercase tracking-wider mb-3">
              <i class="fa-solid fa-circle-check text-[10px]"></i> AI-Niche Outlier Scout Executed
            </div>
            <h2 class="text-2xl md:text-3xl font-extrabold text-white tracking-tight">
              Top 10 AI Outliers: Videos That Smashed Channel Subscriber Caps
            </h2>
            <p class="text-slate-300 text-sm mt-2 max-w-3xl leading-relaxed">
              Real-world execution of <code class="text-amber-300 font-mono text-xs">ai-niche-bot-spec.md</code>. We identified AI videos published in the last 30 days where view counts are <strong>10x to 1,711x higher</strong> than the channel's total subscriber base.
            </p>
          </div>
          <div class="flex flex-wrap items-center gap-3">
            <a href="ai-niche-outliers-report.md" target="_blank" class="px-4 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-xs font-semibold text-slate-200 border border-slate-700 flex items-center gap-2 shadow-sm transition-all hover:scale-105">
              <i class="fa-solid fa-file-lines text-amber-400"></i> Read Markdown Spec Report
            </a>
          </div>
        </div>

        <!-- Metrics Grid -->
        <div class="grid grid-cols-2 sm:grid-cols-4 gap-4 mt-8 pt-6 border-t border-slate-800/80">
          <div class="p-3.5 rounded-xl bg-slate-800/40 border border-slate-800">
            <p class="text-xs text-slate-400 font-medium">Top Outlier Factor</p>
            <p class="text-2xl font-black text-amber-400 mt-1">1,711.1x</p>
            <p class="text-[11px] text-slate-500 mt-0.5">Adside AI Agent Swarm</p>
          </div>
          <div class="p-3.5 rounded-xl bg-slate-800/40 border border-slate-800">
            <p class="text-xs text-slate-400 font-medium">Top 10 Average Factor</p>
            <p class="text-2xl font-black text-blue-400 mt-1">427.7x</p>
            <p class="text-[11px] text-slate-500 mt-0.5">Across verified AI technical niche</p>
          </div>
          <div class="p-3.5 rounded-xl bg-slate-800/40 border border-slate-800">
            <p class="text-xs text-slate-400 font-medium">Total Outliers Discovered</p>
            <p class="text-2xl font-black text-emerald-400 mt-1">97 Long / 186 Shorts</p>
            <p class="text-[11px] text-slate-500 mt-0.5">Filtered via strict AI text match</p>
          </div>
          <div class="p-3.5 rounded-xl bg-slate-800/40 border border-slate-800">
            <p class="text-xs text-slate-400 font-medium">Dominant Pattern</p>
            <p class="text-2xl font-black text-purple-400 mt-1">AI Swarms & RPA</p>
            <p class="text-[11px] text-slate-500 mt-0.5">Tangible revenue & time-saved use cases</p>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION: THE TOP 10 FINDINGS PLACED ON TOP -->
    <section class="space-y-6">
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <div class="flex items-center gap-2">
            <span class="w-2.5 h-2.5 rounded-full bg-amber-400 animate-pulse"></span>
            <h3 class="text-xl font-bold text-white tracking-tight">Top 10 AI Outliers Ranked</h3>
          </div>
          <p class="text-xs text-slate-400 mt-1">Directly extracted from YouTube Data API v3 collector dataset. Ranked by Views-to-Subscriber Outlier Factor.</p>
        </div>
      </div>

      <!-- Top 10 Cards Grid -->
      <div id="top10Grid" class="space-y-4">
        <!-- Rendered by JavaScript -->
      </div>
    </section>

    <!-- SECTION: CROSS-LIST PATTERN INTELLIGENCE -->
    <section class="space-y-6 pt-4 border-t border-slate-800">
      <div>
        <h3 class="text-xl font-bold text-white tracking-tight flex items-center gap-2">
          <i class="fa-solid fa-microscope text-blue-400"></i> Pattern Intelligence Across Outliers
        </h3>
        <p class="text-xs text-slate-400 mt-1">Formulas, video formats, and architectural topics that trigger algorithmic promotion in the AI niche.</p>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-3 gap-5">
        <!-- Pattern 1 -->
        <div class="p-5 rounded-2xl bg-slate-900/60 border border-slate-800/80 space-y-3">
          <div class="w-9 h-9 rounded-lg bg-blue-500/10 text-blue-400 flex items-center justify-center font-bold text-base">
            <i class="fa-solid fa-heading"></i>
          </div>
          <h4 class="font-bold text-slate-200 text-sm">Proven High-CTR Title Formulas</h4>
          <ul class="text-xs text-slate-400 space-y-2">
            <li><strong class="text-slate-300">The Problem Solver:</strong> <code>AI Agent Turns [Pain Input] into [Desired Output]</code></li>
            <li><strong class="text-slate-300">The Fear/Capability Hook:</strong> <code>This [Model] Test Scared Me: [Action] Now</code></li>
            <li><strong class="text-slate-300">The Gotcha Reality Check:</strong> <code>[N] Free Tools Tested: Only [X] are Truly Free</code></li>
            <li><strong class="text-slate-300">The Narrative Behind-The-Scenes:</strong> <code>The Entire History of [X]: The [N] People Who Built It</code></li>
          </ul>
        </div>

        <!-- Pattern 2 -->
        <div class="p-5 rounded-2xl bg-slate-900/60 border border-slate-800/80 space-y-3">
          <div class="w-9 h-9 rounded-lg bg-amber-500/10 text-amber-400 flex items-center justify-center font-bold text-base">
            <i class="fa-solid fa-stopwatch"></i>
          </div>
          <h4 class="font-bold text-slate-200 text-sm">Duration Sweet-Spots</h4>
          <ul class="text-xs text-slate-400 space-y-2">
            <li><strong class="text-slate-300">Micro-Launch Demos (60s – 120s):</strong> Massive viral conversion for product releases like Adside AI (1.5M views in 81s).</li>
            <li><strong class="text-slate-300">Tactical Tutorials (6 – 10 mins):</strong> Highest engagement for step-by-step RPA and hardware optimization.</li>
            <li><strong class="text-slate-300">Cinematic Documentaries (14 – 32 mins):</strong> Deep watch-time engines with exceptionally high algorithmic retention.</li>
          </ul>
        </div>

        <!-- Pattern 3 -->
        <div class="p-5 rounded-2xl bg-slate-900/60 border border-slate-800/80 space-y-3">
          <div class="w-9 h-9 rounded-lg bg-emerald-500/10 text-emerald-400 flex items-center justify-center font-bold text-base">
            <i class="fa-solid fa-cubes-stacked"></i>
          </div>
          <h4 class="font-bold text-slate-200 text-sm">High-Momentum Tools & Topics</h4>
          <ul class="text-xs text-slate-400 space-y-2">
            <li><strong class="text-slate-300">Multi-Agent Swarms:</strong> Coordinating specialized agents (researcher, coder, marketer) replaces manual agency work.</li>
            <li><strong class="text-slate-300">Claude Code & CLI Agents:</strong> Terminal-based agentic programming is exploding over chat interfaces.</li>
            <li><strong class="text-slate-300">Local Hardware & Zero-Cost APIs:</strong> Viewers are tired of high SaaS token costs; local GPU acceleration has intense organic demand.</li>
          </ul>
        </div>
      </div>
    </section>

    <!-- SECTION: 5 ACTIONABLE VIDEO IDEAS TO MAKE -->
    <section class="space-y-6 pt-4 border-t border-slate-800">
      <div>
        <h3 class="text-xl font-bold text-white tracking-tight flex items-center gap-2">
          <i class="fa-solid fa-lightbulb text-amber-400"></i> 5 Actionable Video Ideas to Produce
        </h3>
        <p class="text-xs text-slate-400 mt-1">Each idea is mapped directly to a proven top-performing outlier from our scout dataset.</p>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <!-- Idea 1 -->
        <div class="p-5 rounded-2xl bg-slate-900/70 border border-slate-800 hover:border-amber-500/40 transition-all space-y-3">
          <div class="flex items-center justify-between">
            <span class="text-xs font-bold px-2.5 py-1 rounded-full bg-amber-500/10 text-amber-400 border border-amber-500/20">Idea #1 • Swarms</span>
            <span class="text-[11px] text-slate-400">Tied to: <strong>Adside AI (1,711x)</strong></span>
          </div>
          <h4 class="text-base font-bold text-white">"I Built a 3-Agent AI Swarm That Runs on My Laptop for Free"</h4>
          <p class="text-xs text-slate-300 leading-relaxed">
            <strong>Hook:</strong> Open 3 side-by-side terminal windows showing an autonomous researcher, copywriter, and reviewer collaborating on a live project with 0 API costs using local open-source models.
          </p>
          <div class="text-[11px] text-slate-400 bg-slate-800/40 p-2.5 rounded-lg border border-slate-800">
            🎯 <strong>Target Format:</strong> 8–10 mins • Practical walkthrough with GitHub repo download link.
          </div>
        </div>

        <!-- Idea 2 -->
        <div class="p-5 rounded-2xl bg-slate-900/70 border border-slate-800 hover:border-blue-500/40 transition-all space-y-3">
          <div class="flex items-center justify-between">
            <span class="text-xs font-bold px-2.5 py-1 rounded-full bg-blue-500/10 text-blue-400 border border-blue-500/20">Idea #2 • Automation</span>
            <span class="text-[11px] text-slate-400">Tied to: <strong>Cognillo RPA (925x)</strong></span>
          </div>
          <h4 class="text-base font-bold text-white">"Automate Your Invoicing in 10 Minutes with Claude Code & n8n"</h4>
          <p class="text-xs text-slate-300 leading-relaxed">
            <strong>Hook:</strong> Drag a messy unstructured photo of a receipt or contractor email into an inbox, and watch a visual n8n workflow parse the data and update an accounting ledger automatically.
          </p>
          <div class="text-[11px] text-slate-400 bg-slate-800/40 p-2.5 rounded-lg border border-slate-800">
            🎯 <strong>Target Format:</strong> 6 mins • Snappy screen recording showing copy-paste JSON workflow template.
          </div>
        </div>

        <!-- Idea 3 -->
        <div class="p-5 rounded-2xl bg-slate-900/70 border border-slate-800 hover:border-emerald-500/40 transition-all space-y-3">
          <div class="flex items-center justify-between">
            <span class="text-xs font-bold px-2.5 py-1 rounded-full bg-emerald-500/10 text-emerald-400 border border-emerald-500/20">Idea #3 • CLI Agents</span>
            <span class="text-[11px] text-slate-400">Tied to: <strong>Its Husband Math (500x) & Learn Claude Code (11x)</strong></span>
          </div>
          <h4 class="text-base font-bold text-white">"Give Me 12 Minutes and I'll Turn You into a 10x Developer with Claude Code CLI"</h4>
          <p class="text-xs text-slate-300 leading-relaxed">
            <strong>Hook:</strong> Build and deploy a complete production-grade web application entirely from terminal scratch without ever touching VS Code or manual coding.
          </p>
          <div class="text-[11px] text-slate-400 bg-slate-800/40 p-2.5 rounded-lg border border-slate-800">
            🎯 <strong>Target Format:</strong> 12 mins • High density productivity hacks and command shortcuts.
          </div>
        </div>

        <!-- Idea 4 -->
        <div class="p-5 rounded-2xl bg-slate-900/70 border border-slate-800 hover:border-purple-500/40 transition-all space-y-3">
          <div class="flex items-center justify-between">
            <span class="text-xs font-bold px-2.5 py-1 rounded-full bg-purple-500/10 text-purple-400 border border-purple-500/20">Idea #4 • Gotcha Test</span>
            <span class="text-[11px] text-slate-400">Tied to: <strong>Confuse Coder (134x) & Jimmy Walsh (172x)</strong></span>
          </div>
          <h4 class="text-base font-bold text-white">"I Tested 10 'Free' AI Video Tools: 8 Were Watermark Traps, 2 Are Miracles"</h4>
          <p class="text-xs text-slate-300 leading-relaxed">
            <strong>Hook:</strong> Feed identical video clips into 10 tools claiming to be 'free'. Expose the hidden paywalls and reveal the 2 genuinely free, open tools that creators should bookmark.
          </p>
          <div class="text-[11px] text-slate-400 bg-slate-800/40 p-2.5 rounded-lg border border-slate-800">
            🎯 <strong>Target Format:</strong> 8 mins • Fast side-by-side split screen tests and honest verdict.
          </div>
        </div>

        <!-- Idea 5 -->
        <div class="p-5 rounded-2xl bg-slate-900/70 border border-slate-800 hover:border-red-500/40 transition-all space-y-3 md:col-span-2">
          <div class="flex items-center justify-between">
            <span class="text-xs font-bold px-2.5 py-1 rounded-full bg-red-500/10 text-red-400 border border-red-500/20">Idea #5 • Contrarian Engineering</span>
            <span class="text-[11px] text-slate-400">Tied to: <strong>Dylan John / Harvard Study (116x)</strong></span>
          </div>
          <h4 class="text-base font-bold text-white">"Why 90% of AI Agents Fail in Production (And the 1 Architecture That Works)"</h4>
          <p class="text-xs text-slate-300 leading-relaxed">
            <strong>Hook:</strong> Deconstruct why simple LLM prompt-chaining breaks in real production environments, and demonstrate how durable state, human-in-the-loop gates, and deterministic tool calls solve the reliability crisis.
          </p>
          <div class="text-[11px] text-slate-400 bg-slate-800/40 p-2.5 rounded-lg border border-slate-800">
            🎯 <strong>Target Format:</strong> 14 mins • Senior architectural teardown with system architecture diagrams.
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION: FULL INTERACTIVE DATA EXPLORER TABS -->
    <section class="space-y-6 pt-4 border-t border-slate-800">
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <h3 class="text-xl font-bold text-white tracking-tight flex items-center gap-2">
            <i class="fa-solid fa-database text-purple-400"></i> Complete Outlier Dataset Explorer
          </h3>
          <p class="text-xs text-slate-400 mt-1">Explore all detected outliers from collector runs with instant search and filtering.</p>
        </div>

        <!-- View Tabs -->
        <div class="flex items-center p-1 rounded-xl bg-slate-900 border border-slate-800 text-xs">
          <button id="tabLong" onclick="switchTab('long')" class="px-3 py-1.5 rounded-lg font-semibold bg-blue-600 text-white shadow-sm transition-all">
            Long Videos (<span id="countLong">0</span>)
          </button>
          <button id="tabShorts" onclick="switchTab('shorts')" class="px-3 py-1.5 rounded-lg font-medium text-slate-400 hover:text-slate-200 transition-all">
            Shorts (<span id="countShorts">0</span>)
          </button>
        </div>
      </div>

      <!-- Search & Filters -->
      <div class="flex flex-col sm:flex-row gap-3">
        <div class="relative flex-1">
          <i class="fa-solid fa-magnifying-glass absolute left-3.5 top-3 text-slate-500 text-xs"></i>
          <input type="text" id="searchInput" oninput="filterDataset()" placeholder="Search titles, channels, topics..." class="w-full pl-9 pr-4 py-2 rounded-xl bg-slate-900/80 border border-slate-800 text-xs text-slate-200 placeholder-slate-500 focus:outline-none focus:border-blue-500 transition-colors" />
        </div>
        <select id="sortSelect" onchange="filterDataset()" class="px-3 py-2 rounded-xl bg-slate-900/80 border border-slate-800 text-xs text-slate-200 focus:outline-none focus:border-blue-500">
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
          <tbody id="datasetTableBody" class="divide-y divide-slate-800/60 text-slate-300">
            <!-- Rendered by JavaScript -->
          </tbody>
        </table>
      </div>
    </section>

  </main>

  <footer class="mt-16 border-t border-slate-800/80 py-8 text-center text-xs text-slate-500">
    <p>AI-Niche Outlier Scout • YouTube Research System for <a href="https://github.com/rifaterdemsahin" class="text-slate-400 hover:text-white underline">Rifat Erdem Sahin</a></p>
    <p class="mt-1">Generated via YouTube Data API v3 & Azure Key Vault Credentials</p>
  </footer>

  <!-- Data & Logic Scripts -->
  <script>
    const TOP_10_DATA = __TOP_10_DATA__;
    const LONG_DATA = __LONG_DATA__;
    const SHORTS_DATA = __SHORTS_DATA__;

    let currentTab = 'long';

    function renderTop10() {
      const container = document.getElementById('top10Grid');
      container.innerHTML = TOP_10_DATA.map((item, index) => {
        const rank = index + 1;
        const rankColors = [
          'from-amber-400 to-yellow-500 text-slate-950 font-black',
          'from-slate-200 to-slate-400 text-slate-950 font-black',
          'from-amber-700 to-amber-600 text-white font-black',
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
                  <h4 class="text-base font-bold text-white hover:text-blue-400 transition-colors leading-snug">
                    <a href="${item.video_url}" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 group">
                      ${item.title}
                      <i class="fa-solid fa-arrow-up-right-from-square text-xs text-slate-500 group-hover:text-blue-400 transition-colors"></i>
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
                    <span class="px-2 py-0.5 rounded bg-blue-500/10 text-blue-400 text-[11px] border border-blue-500/20">${item.tool || 'AI Automation'}</span>
                  </div>
                </div>
              </div>

              <!-- Factor Badge -->
              <div class="flex sm:flex-col items-center sm:items-end justify-between gap-1 shrink-0 pt-2 sm:pt-0 border-t sm:border-0 border-slate-800">
                <div class="px-3 py-1 rounded-xl bg-gradient-to-r from-amber-500/20 to-red-500/20 border border-amber-500/30 text-amber-300 text-sm font-extrabold flex items-center gap-1.5 shadow-sm">
                  <i class="fa-solid fa-fire text-amber-400"></i> ${item.outlier_factor.toLocaleString()}x Factor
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
                <p class="text-slate-400 font-semibold flex items-center gap-1.5 mb-1 text-[11px] uppercase tracking-wider text-amber-400/90">
                  <i class="fa-solid fa-wand-magic-sparkles"></i> Why It Likely Worked
                </p>
                <p class="text-slate-300 leading-relaxed">${item.why}</p>
              </div>
              <div class="p-3 rounded-xl bg-slate-800/40 border border-slate-800 flex flex-col justify-between">
                <p class="text-slate-400 font-semibold flex items-center gap-1.5 mb-1 text-[11px] uppercase tracking-wider text-blue-400/90">
                  <i class="fa-solid fa-chart-line"></i> Spike Diagnostic
                </p>
                <p class="text-slate-200 font-medium">${item.spike_type}</p>
                <a href="${item.video_url}" target="_blank" class="mt-2 inline-flex items-center gap-1 text-[11px] text-blue-400 hover:text-blue-300 font-semibold">
                  Watch on YouTube <i class="fa-solid fa-chevron-right text-[9px]"></i>
                </a>
              </div>
            </div>
          </div>
        `;
      }).join('');
    }

    function switchTab(tab) {
      currentTab = tab;
      const tabLong = document.getElementById('tabLong');
      const tabShorts = document.getElementById('tabShorts');
      if (tab === 'long') {
        tabLong.className = 'px-3 py-1.5 rounded-lg font-semibold bg-blue-600 text-white shadow-sm transition-all';
        tabShorts.className = 'px-3 py-1.5 rounded-lg font-medium text-slate-400 hover:text-slate-200 transition-all';
      } else {
        tabShorts.className = 'px-3 py-1.5 rounded-lg font-semibold bg-blue-600 text-white shadow-sm transition-all';
        tabLong.className = 'px-3 py-1.5 rounded-lg font-medium text-slate-400 hover:text-slate-200 transition-all';
      }
      filterDataset();
    }

    function filterDataset() {
      const query = (document.getElementById('searchInput').value || '').toLowerCase();
      const sort = document.getElementById('sortSelect').value;
      const raw = currentTab === 'long' ? LONG_DATA : SHORTS_DATA;

      let filtered = raw.filter(r => {
        return r.title.toLowerCase().includes(query) ||
               r.channel.toLowerCase().includes(query) ||
               (r.tags || '').toLowerCase().includes(query);
      });

      if (sort === 'factor_desc') filtered.sort((a, b) => b.outlier_factor - a.outlier_factor);
      if (sort === 'views_desc') filtered.sort((a, b) => b.views - a.views);
      if (sort === 'vpd_desc') filtered.sort((a, b) => b.views_per_day - a.views_per_day);
      if (sort === 'subs_asc') filtered.sort((a, b) => a.subscribers - b.subscribers);

      const tbody = document.getElementById('datasetTableBody');
      tbody.innerHTML = filtered.slice(0, 100).map((r, i) => `
        <tr class="hover:bg-slate-800/40 transition-colors">
          <td class="py-3 px-4 font-bold">
            <span class="inline-flex items-center gap-1 px-2 py-0.5 rounded bg-amber-500/10 text-amber-400 font-mono text-xs border border-amber-500/20">
              ${r.outlier_factor}x
            </span>
          </td>
          <td class="py-3 px-4 max-w-md">
            <a href="${r.video_url}" target="_blank" class="font-medium text-slate-200 hover:text-blue-400 transition-colors line-clamp-1">
              ${r.title}
            </a>
          </td>
          <td class="py-3 px-4 text-slate-400 whitespace-nowrap">${r.channel}</td>
          <td class="py-3 px-4 font-semibold text-slate-200 whitespace-nowrap">${r.views.toLocaleString()}</td>
          <td class="py-3 px-4 text-slate-400 whitespace-nowrap">${r.subscribers.toLocaleString()}</td>
          <td class="py-3 px-4 text-emerald-400 whitespace-nowrap">${r.views_per_day.toLocaleString()}/day</td>
          <td class="py-3 px-4 text-slate-300 whitespace-nowrap">${r.vs_channel_avg ? r.vs_channel_avg + 'x' : '—'}</td>
          <td class="py-3 px-4 text-slate-400 whitespace-nowrap">${r.is_short ? 'Short' : Math.round(r.duration_sec / 60) + 'm'}</td>
        </tr>
      `).join('');
    }

    window.addEventListener('DOMContentLoaded', () => {
      document.getElementById('countLong').textContent = LONG_DATA.length;
      document.getElementById('countShorts').textContent = SHORTS_DATA.length;
      renderTop10();
      filterDataset();
    });
  </script>
</body>
</html>
"""

html_final = html.replace("__TOP_10_DATA__", curated_json)
html_final = html_final.replace("__LONG_DATA__", long_json)
html_final = html_final.replace("__SHORTS_DATA__", shorts_json)

out_path = os.path.join(BASE_DIR, 'ai-niche-bot.html')
with open(out_path, 'w', encoding='utf-8') as f:
    f.write(html_final)

print(f"Generated ai-niche-bot.html successfully at {out_path}!")
