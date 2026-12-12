<p align="center">
  <img src="./assets/img/android-hello.gif" alt="Green Android mascot waving hello" width="260">
</p>

<h1 align="center">Vinay Sanjay Soni</h1>
<p align="center"><strong>Android app developer · PWA developer</strong></p>
<p align="center">
  <em>Offline-first apps built for one phone, one hand and a 3G connection.</em>
</p>

<p align="center">
  <a href="https://vinaysoni-in.vercel.app"><img src="https://img.shields.io/badge/portfolio-vinaysoni--in.vercel.app-3ddc84?style=flat-square&labelColor=080d15" alt="Portfolio"></a>
  <a href="https://github.com/VinaySoni-IN?tab=repositories"><img src="https://img.shields.io/badge/repos-6%20public-6fd3ff?style=flat-square&labelColor=080d15" alt="Repositories"></a>
  <a href="mailto:Vinay.sanjaysoni@gmail.com"><img src="https://img.shields.io/badge/email-write%20to%20me-f5d76e?style=flat-square&labelColor=080d15" alt="Email"></a>
</p>

---

## 👋 Hello

I'm **Vinay Sanjay Soni**, a Computer Science & Engineering student (RGPV, Bhopal) and the manager
of **Digital Workshop Balaghat**. I build **Android apps** and **installable PWAs** for small
businesses and classrooms in India — then keep them working when the network doesn't.

Most of what I know about Android came from breaking phones, flashing ROMs, and rebuilding the apps
that were supposed to run on them. Now I package web apps as **Capacitor APKs** and **Trusted Web
Activities**, and write the service workers that make them survive airplane mode.

## 📱 What I ship

| App | What it does | How it ships |
| --- | --- | --- |
| **[Aadeeksha Management Desk](https://github.com/VinaySoni-IN/Aadeeksha-Management-Desk)** | Institution desk for a coaching institute: swipe attendance, fees, receipts, invoices, reports and a read-only Students-Hub | PWA + **Capacitor Android shell (APK)** |
| **[Coaching Sathi](https://github.com/VinaySoni-IN/Coaching-Sathi)** | Offline-first coaching app: swipe attendance, fee ledger, WhatsApp reminders, Excel export, Student Hub | **Installable PWA** (open source, MIT) |
| **[Collection Sathi](https://github.com/VinaySoni-IN/Collection-Sathi)** | Group money collections with Cash + UPI split, proof photos, printable invoices, saved UPI QR | PWA + **Android TWA** |
| **[Notes Sathi](https://github.com/VinaySoni-IN/Notes-Sathi)** | Notes library: 24h story uploads, embedded pinch-zoom PDF reader, live search, bookmarks, PYQs | **Installable PWA** |
| **[Docs Notes Sathi](https://github.com/VinaySoni-IN/Docs-Notes-Sathi)** | GitHub Pages landing page for Notes Sathi | Static site |

## 🤖 Android toolkit

![Kotlin](https://img.shields.io/badge/Kotlin-7F52FF?style=flat-square&logo=kotlin&logoColor=white)
![Java](https://img.shields.io/badge/Java-E76F00?style=flat-square&logo=openjdk&logoColor=white)
![Capacitor](https://img.shields.io/badge/Capacitor-119EFF?style=flat-square&logo=capacitor&logoColor=white)
![Android Studio](https://img.shields.io/badge/Android%20Studio-3DDC84?style=flat-square&logo=androidstudio&logoColor=06130c)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)
![Trusted Web Activity](https://img.shields.io/badge/TWA-bubblewrap-3ddc84?style=flat-square&labelColor=080d15)

## 📲 PWA toolkit

![Manifest](https://img.shields.io/badge/Web%20App%20Manifest-5A0FC8?style=flat-square&logo=pwa&logoColor=white)
![Service Worker](https://img.shields.io/badge/Service%20Worker-3ddc84?style=flat-square&labelColor=080d15)
![IndexedDB](https://img.shields.io/badge/IndexedDB-f5d76e?style=flat-square&labelColor=080d15)
![Lighthouse](https://img.shields.io/badge/Lighthouse-F44B21?style=flat-square&logo=lighthouse&logoColor=white)

![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=000)
![React](https://img.shields.io/badge/React-61DAFB?style=flat-square&logo=react&logoColor=000)
![Vue](https://img.shields.io/badge/Vue-4FC08D?style=flat-square&logo=vuedotjs&logoColor=white)
![Nuxt](https://img.shields.io/badge/Nuxt-00DC82?style=flat-square&logo=nuxt&logoColor=white)
![Tailwind](https://img.shields.io/badge/Tailwind%20CSS-06B6D4?style=flat-square&logo=tailwindcss&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-5FA04E?style=flat-square&logo=nodedotjs&logoColor=white)
![Supabase](https://img.shields.io/badge/Supabase-3FCF8E?style=flat-square&logo=supabase&logoColor=white)
![Vite](https://img.shields.io/badge/Vite-646CFF?style=flat-square&logo=vite&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=000)
![Vercel](https://img.shields.io/badge/Vercel-000000?style=flat-square&logo=vercel&logoColor=white)

## 🧭 How I ship

1. **Phone first** — design at 390px, one thumb, a screen that may lock at any second.
2. **Offline by default** — the device is the database; the cloud is a backup and a share target.
3. **Install, don't download** — if a PWA plus a thin Android shell does the job, that ships faster
   and updates instantly.

## 🗂️ This repository

The source of **[vinaysoni-in.vercel.app](https://vinaysoni-in.vercel.app)** — a static, dependency-free
portfolio that is itself an installable PWA.

```text
index.html                 the whole page
style.css                  dark Android-dev theme, no framework
script.js                  mascot replay, GitHub refresh, filters, install prompt
sw.js                      service worker — offline shell, never caches the API
manifest.webmanifest       installable metadata, icons and shortcuts
data/github.json           baked GitHub snapshot, refreshed by tools/fetch-github.py
assets/img/android-hello.gif  the waving mascot (generated)
tools/generate-assets.py   regenerates the mascot GIF, icons and social card
tools/fetch-github.py      pulls profile, repos, languages and activity from GitHub
```

### Refreshing the GitHub data

```bash
python3 tools/fetch-github.py        # writes data/github.json
```

The page still re-fetches the same public endpoints in the browser on load, so the numbers stay
fresh between deploys. If the unauthenticated API rate-limits the visitor, the baked snapshot is
used instead.

### Regenerating the art

```bash
pip install pillow
python3 tools/generate-assets.py     # mascot GIF, favicons, maskable icons, OG card
```

## 📫 Elsewhere

<p>
  <a href="https://github.com/VinaySoni-IN"><img src="https://img.shields.io/badge/GitHub-VinaySoni--IN-181717?style=flat-square&logo=github&logoColor=white" alt="GitHub"></a>
  <a href="https://www.instagram.com/vinaysoni.in"><img src="https://img.shields.io/badge/Instagram-vinaysoni.in-E1306C?style=flat-square&logo=instagram&logoColor=white" alt="Instagram"></a>
  <a href="https://wa.me/918989031351"><img src="https://img.shields.io/badge/WhatsApp-+91%2089890%2031351-25D366?style=flat-square&logo=whatsapp&logoColor=white" alt="WhatsApp"></a>
  <a href="https://balaghat-digitalworkshop.blogspot.com/"><img src="https://img.shields.io/badge/Blog-Digital%20Workshop%20Balaghat-FF5722?style=flat-square&logo=blogger&logoColor=white" alt="Workshop blog"></a>
</p>

> Understand how it works. Then build it. Then fix it when it breaks.
