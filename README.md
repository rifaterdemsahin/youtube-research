# YouTube Research & Task Planner 🎬🚀

> Interactive video research dashboard, task planner, and content catalog curated by **Rifat Erdem Sahin**.

---

## 🌐 Live Deployments & Links

- **🚀 Live GitHub Pages Dashboard**: [https://rifaterdemsahin.github.io/youtube-research/](https://rifaterdemsahin.github.io/youtube-research/)
- **🎯 Live AI-Niche Outlier Scout**: [https://rifaterdemsahin.github.io/youtube-research/ai-niche-bot.html](https://rifaterdemsahin.github.io/youtube-research/ai-niche-bot.html)
- **📋 Outlier Scout Findings Report**: [ai-niche-outliers-report.md](file:///Users/rifaterdemsahin/projects/youtube-research/ai-niche-outliers-report.md)
- **📦 GitHub Repository**: [https://github.com/rifaterdemsahin/youtube-research](https://github.com/rifaterdemsahin/youtube-research)
- **📄 Local Dashboard Entrypoint**: [index.html](file:///Users/rifaterdemsahin/projects/youtube-research/index.html)
- **🎯 Local Outlier Page**: [ai-niche-bot.html](file:///Users/rifaterdemsahin/projects/youtube-research/ai-niche-bot.html)

---

## 📌 Features

- **Interactive Filtering**: Filter by playlist, category, duration, tags, and research priority.
- **Search & Sort**: Instant search across titles, descriptions, and video tags.
- **Analytics & Stats**: Video counts, total duration breakdown, and playlist distribution.
- **Dark Mode UI**: Clean Tailwind CSS responsive layout with responsive media cards.
- **Automated Sync**: Fetch playlists and videos directly from YouTube Data API v3 with credentials securely managed via Azure Key Vault.

---

## 🛠️ Local Development

### 1. Run Local Server
```bash
python3 -m http.server 30095
```
Then open [http://localhost:30095](http://localhost:30095) in Google Chrome:
```bash
open -a "Google Chrome" http://localhost:30095
```

### 2. Rebuild Dashboard
To rebuild the static dashboard after modifying `videos.json`:
```bash
python3 build_dashboard.py
```

### 3. Sync Videos from YouTube
To sync new videos from YouTube Data API (requires Azure CLI credentials):
```bash
python3 fetch_videos.py
python3 build_dashboard.py
```

---

## 📄 License
MIT © [Rifat Erdem Sahin](https://github.com/rifaterdemsahin)
