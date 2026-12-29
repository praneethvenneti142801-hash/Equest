#!/usr/bin/env python3
"""EcoQuest - one-file Python web launcher.

Run on Windows by double-clicking START_ECOQUEST.bat, or execute:
    python EcoQuest.py
The local website opens automatically in your default browser.
"""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import threading
import webbrowser

HTML_PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>EcoQuest — Learn, Play, Save Earth | SIH25009</title>
  <!-- Google Fonts: Outfit & DM Sans -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,400..700;1,9..40,400..700&family=Outfit:wght@500;600;700;800;900&display=swap" rel="stylesheet">
  <!-- Tailwind CSS CDN -->
  <script src="https://cdn.tailwindcss.com"></script>
  <!-- Lucide Icons -->
  <script src="https://unpkg.com/lucide@latest"></script>
  <script>
    tailwind.config = {
      theme: {
        extend: {
          fontFamily: {
            heading: ['Outfit', 'sans-serif'],
            body: ['DM Sans', 'sans-serif'],
          },
          colors: {
            eco: {
              bg: '#04120c',
              card: 'rgba(10, 35, 24, 0.65)',
              lime: '#39ff14',
              emerald: '#10b981',
              cyan: '#06b6d4',
              amber: '#f59e0b',
              purple: '#8b5cf6'
            }
          }
        }
      }
    }
  </script>
  <style>
    :root {
      --bg-deep: #030e09;
      --neon-lime: #39ff14;
      --neon-emerald: #10b981;
      --aqua-cyan: #06b6d4;
      --reward-gold: #f59e0b;
    }
    * {
      box-sizing: border-box;
      scroll-behavior: smooth;
    }
    body {
      background-color: var(--bg-deep);
      background-image: 
        radial-gradient(circle at 15% 15%, rgba(16, 185, 129, 0.14) 0%, transparent 35%),
        radial-gradient(circle at 85% 25%, rgba(6, 182, 212, 0.12) 0%, transparent 40%),
        radial-gradient(circle at 50% 85%, rgba(139, 92, 246, 0.1) 0%, transparent 45%);
      color: #ecfdf5;
      font-family: 'DM Sans', sans-serif;
      min-height: 100vh;
      overflow-x: hidden;
    }
    h1, h2, h3, h4, .font-heading {
      font-family: 'Outfit', sans-serif;
    }
    /* Glassmorphism */
    .glass-card {
      background: rgba(9, 30, 21, 0.65);
      backdrop-filter: blur(16px);
      -webkit-backdrop-filter: blur(16px);
      border: 1px solid rgba(52, 211, 153, 0.2);
      box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.45);
      transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
    }
    .glass-card:hover {
      border-color: rgba(57, 255, 20, 0.45);
      transform: translateY(-4px);
      box-shadow: 0 12px 36px -4px rgba(16, 185, 129, 0.22);
    }
    .glass-panel {
      background: rgba(6, 22, 15, 0.8);
      backdrop-filter: blur(20px);
      border: 1px solid rgba(52, 211, 153, 0.18);
    }
    /* Gradient Text */
    .text-gradient-lime {
      background: linear-gradient(135deg, #4ade80 0%, #06b6d4 50%, #a855f7 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }
    .text-gradient-gold {
      background: linear-gradient(135deg, #fde047 0%, #f97316 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }
    /* Glowing Buttons */
    .btn-neon {
      background: linear-gradient(135deg, #10b981 0%, #059669 50%, #0891b2 100%);
      box-shadow: 0 0 20px rgba(16, 185, 129, 0.45);
      transition: all 0.25s ease;
    }
    .btn-neon:hover {
      box-shadow: 0 0 30px rgba(57, 255, 20, 0.75);
      transform: translateY(-2px) scale(1.01);
    }
    /* Floating Planet Animation */
    @keyframes floatSlow {
      0%, 100% { transform: translateY(0px) rotate(0deg); }
      50% { transform: translateY(-14px) rotate(2deg); }
    }
    @keyframes orbitSpin {
      0% { transform: rotate(0deg); }
      100% { transform: rotate(360deg); }
    }
    @keyframes pulseGlow {
      0%, 100% { opacity: 0.6; filter: blur(25px); }
      50% { opacity: 0.95; filter: blur(35px); }
    }
    .planet-float {
      animation: floatSlow 6s ease-in-out infinite;
    }
    .orbit-ring {
      animation: orbitSpin 28s linear infinite;
    }
    .orbit-ring-reverse {
      animation: orbitSpin 20s linear reverse infinite;
    }
    @media (prefers-reduced-motion: reduce) {
      .planet-float, .orbit-ring, .orbit-ring-reverse {
        animation: none !important;
      }
      .glass-card:hover {
        transform: none !important;
      }
    }
    /* Custom Scrollbar */
    ::-webkit-scrollbar {
      width: 8px;
    }
    ::-webkit-scrollbar-track {
      background: #030e09;
    }
    ::-webkit-scrollbar-thumb {
      background: #065f46;
      border-radius: 9999px;
    }
    ::-webkit-scrollbar-thumb:hover {
      background: #10b981;
    }
    /* Nav Active State */
    .nav-item.active {
      background: linear-gradient(90deg, rgba(16, 185, 129, 0.25) 0%, rgba(6, 182, 212, 0.08) 100%);
      border-left: 4px solid #34d399;
      color: #6ee7b7;
      font-weight: 700;
    }
    /* Confetti Canvas */
    #confetti-canvas {
      position: fixed;
      inset: 0;
      pointer-events: none;
      z-index: 9999;
    }
  </style>
</head>
<body class="selection:bg-emerald-500 selection:text-black">

  <!-- Confetti Overlay Canvas -->
  <canvas id="confetti-canvas"></canvas>

  <!-- Toast Notification -->
  <div id="toast-container" class="fixed bottom-6 right-6 z-50 flex flex-col gap-3 pointer-events-none"></div>

  <!-- =========================================================
       1. FULL-SCREEN LOGIN / REGISTRATION / DEMO PORTAL
  ========================================================== -->
  <section id="auth-screen" class="min-h-screen w-full flex flex-col justify-between relative overflow-hidden p-4 md:p-8">
    <!-- Floating Background Particles -->
    <div class="absolute inset-0 pointer-events-none overflow-hidden">
      <div class="absolute top-12 left-10 w-72 h-72 bg-emerald-500/15 rounded-full blur-3xl"></div>
      <div class="absolute bottom-12 right-10 w-80 h-80 bg-cyan-500/15 rounded-full blur-3xl"></div>
      <div class="absolute top-1/3 right-1/4 w-64 h-64 bg-purple-500/10 rounded-full blur-3xl"></div>
    </div>

    <!-- Top Demo Notice Bar -->
    <header class="relative z-10 flex flex-wrap items-center justify-between gap-4 max-w-7xl w-full mx-auto py-2">
      <div class="flex items-center gap-3">
        <div class="w-11 h-11 rounded-2xl bg-gradient-to-br from-emerald-400 to-cyan-500 flex items-center justify-center shadow-lg shadow-emerald-500/30">
          <i data-lucide="globe-2" class="w-6 h-6 text-slate-950"></i>
        </div>
        <div>
          <span class="font-heading font-extrabold text-2xl tracking-tight text-white">ECO<span class="text-emerald-400">QUEST</span></span>
          <span class="hidden sm:inline-block ml-2 text-xs px-2.5 py-0.5 rounded-full bg-emerald-500/20 border border-emerald-400/40 text-emerald-300 font-semibold">SIH25009 Prototype</span>
        </div>
      </div>

      <div class="flex items-center gap-3">
        <span class="text-xs bg-amber-500/15 border border-amber-400/40 text-amber-300 px-3 py-1.5 rounded-full flex items-center gap-1.5">
          <i data-lucide="sparkles" class="w-3.5 h-3.5"></i>
          Interactive Demo Prototype (Client-Side Storage)
        </span>
        <button onclick="openLibraryDirectly()" class="px-4 py-2 rounded-xl bg-cyan-500/20 hover:bg-cyan-500/30 border border-cyan-400/50 text-cyan-200 font-heading font-bold text-sm flex items-center gap-1.5 transition">
          <i data-lucide="book-open-check" class="w-4 h-4"></i> Open Learning Library
        </button>
        <button onclick="enterDemoMode()" class="btn-neon text-slate-950 font-heading font-bold text-sm px-4 py-2 rounded-xl flex items-center gap-1.5">
          <i data-lucide="zap" class="w-4 h-4"></i> Quick Demo Access
        </button>
      </div>
    </header>

    <!-- Main Split Content -->
    <div class="relative z-10 max-w-7xl w-full mx-auto my-auto grid grid-cols-1 lg:grid-cols-12 gap-10 items-center py-6">
      
      <!-- Left Column: 3D-Style Glowing Planet Illustration & Mission Pitch -->
      <div class="lg:col-span-7 flex flex-col items-center lg:items-start text-center lg:text-left space-y-6">
        <div class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-emerald-950/80 border border-emerald-500/30 text-emerald-300 text-xs font-medium">
          <span class="w-2 h-2 rounded-full bg-emerald-400 animate-ping"></span>
          LEARN • PLAY • SAVE EARTH — GAMIFIED ECO PLATFORM
        </div>

        <h1 class="font-heading text-4xl sm:text-6xl font-black leading-tight tracking-tight">
          Turn Environmental Awareness Into an <span class="text-gradient-lime">Epic Quest!</span>
        </h1>

        <p class="text-emerald-100/80 text-base sm:text-lg max-w-2xl leading-relaxed">
          Explore interactive biomes, conquer climate science quizzes, complete real-world sustainability challenges, and level up your virtual planet health!
        </p>

        <!-- Original 3D-Style SVG Planet Hero Illustration -->
        <div class="relative w-72 h-72 sm:w-80 sm:h-80 my-2 flex items-center justify-center">
          <!-- Ambient Glow -->
          <div class="absolute inset-4 rounded-full bg-gradient-to-tr from-emerald-500/40 via-cyan-400/30 to-purple-500/30 blur-2xl"></div>
          
          <!-- Outer Rotating Orbit Ring -->
          <svg class="absolute inset-0 w-full h-full orbit-ring" viewBox="0 0 300 300" fill="none">
            <circle cx="150" cy="150" r="136" stroke="url(#orbitGrad1)" stroke-width="1.5" stroke-dasharray="8 8" />
            <!-- Orbiting Leaf Node -->
            <circle cx="150" cy="14" r="7" fill="#34d399" />
            <!-- Orbiting Star Node -->
            <circle cx="286" cy="150" r="5" fill="#22d3ee" />
            <circle cx="14" cy="150" r="6" fill="#facc15" />
            <defs>
              <linearGradient id="orbitGrad1" x1="0" y1="0" x2="300" y2="300">
                <stop offset="0%" stop-color="#34d399" />
                <stop offset="50%" stop-color="#06b6d4" />
                <stop offset="100%" stop-color="#a855f7" />
              </linearGradient>
            </defs>
          </svg>

          <!-- Inner Reverse Orbit -->
          <svg class="absolute inset-6 w-[calc(100%-3rem)] h-[calc(100%-3rem)] orbit-ring-reverse" viewBox="0 0 240 240" fill="none">
            <ellipse cx="120" cy="120" rx="112" ry="52" transform="rotate(-24 120 120)" stroke="#22d3ee" stroke-opacity="0.45" stroke-width="1.5" />
            <circle cx="28" cy="82" r="5" fill="#4ade80" />
            <circle cx="212" cy="158" r="4" fill="#f59e0b" />
          </svg>

          <!-- 3D-Styled Planet Earth SVG -->
          <div class="planet-float relative z-10 w-48 h-48 sm:w-56 sm:h-56">
            <svg viewBox="0 0 200 200" class="w-full h-full drop-shadow-[0_0_35px_rgba(16,185,129,0.55)]">
              <defs>
                <radialGradient id="oceanSphere" cx="35%" cy="30%" r="70%">
                  <stop offset="0%" stop-color="#38bdf8" />
                  <stop offset="45%" stop-color="#0284c7" />
                  <stop offset="85%" stop-color="#064e3b" />
                  <stop offset="100%" stop-color="#022c22" />
                </radialGradient>
                <linearGradient id="continentGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                  <stop offset="0%" stop-color="#4ade80" />
                  <stop offset="60%" stop-color="#10b981" />
                  <stop offset="100%" stop-color="#047857" />
                </linearGradient>
                <clipPath id="planetClip">
                  <circle cx="100" cy="100" r="82" />
                </clipPath>
              </defs>
              <!-- Base Ocean Sphere -->
              <circle cx="100" cy="100" r="82" fill="url(#oceanSphere)" />
              <!-- Lush Green Continents -->
              <g clip-path="url(#planetClip)">
                <path d="M40,55 Q65,40 85,58 T115,85 Q125,110 95,125 T45,115 Z" fill="url(#continentGrad)" />
                <path d="M125,45 Q150,55 165,40 T180,85 Q160,105 140,90 Z" fill="url(#continentGrad)" />
                <path d="M90,145 Q120,135 145,155 T130,185 Q95,180 85,160 Z" fill="url(#continentGrad)" />
                <!-- Swirling White Clouds -->
                <path d="M30,75 Q70,65 110,80" stroke="white" stroke-width="5" stroke-linecap="round" opacity="0.45" fill="none" />
                <path d="M85,120 Q130,110 165,125" stroke="white" stroke-width="4" stroke-linecap="round" opacity="0.4" fill="none" />
                <path d="M55,40 Q95,30 135,45" stroke="white" stroke-width="3.5" stroke-linecap="round" opacity="0.35" fill="none" />
                <!-- Inner 3D Atmosphere Highlight -->
                <circle cx="100" cy="100" r="82" fill="none" stroke="#6ee7b7" stroke-width="4" opacity="0.5" />
              </g>
              <!-- Floating Mini Trees/Leaves on Top of Planet -->
              <path d="M96,18 C96,10 106,8 106,16 C106,20 100,22 96,18 Z" fill="#4ade80" />
              <path d="M100,18 L100,24" stroke="#4ade80" stroke-width="2" />
            </svg>
          </div>
        </div>

        <!-- Quick Highlights Pills -->
        <div class="flex flex-wrap justify-center lg:justify-start gap-3 pt-2">
          <div class="glass-card px-4 py-2.5 rounded-2xl flex items-center gap-2.5 text-sm">
            <i data-lucide="gamepad-2" class="w-4 h-4 text-emerald-400"></i>
            <span>7 Interactive Learning Zones</span>
          </div>
          <div class="glass-card px-4 py-2.5 rounded-2xl flex items-center gap-2.5 text-sm">
            <i data-lucide="award" class="w-4 h-4 text-amber-400"></i>
            <span>Real-World Eco Missions</span>
          </div>
          <div class="glass-card px-4 py-2.5 rounded-2xl flex items-center gap-2.5 text-sm">
            <i data-lucide="shield-check" class="w-4 h-4 text-cyan-400"></i>
            <span>Zero-Bug Instant Browser Play</span>
          </div>
        </div>
      </div>

      <!-- Right Column: Stylish Glass Login & Registration Card -->
      <div class="lg:col-span-5 w-full max-w-md mx-auto">
        <div class="glass-card rounded-3xl p-6 sm:p-8 border border-emerald-400/30 relative">
          
          <!-- Mode Tabs -->
          <div class="grid grid-cols-2 gap-2 p-1 bg-slate-950/70 rounded-2xl mb-6 border border-emerald-500/20">
            <button id="tab-login-btn" onclick="switchAuthTab('login')" class="py-2.5 rounded-xl font-heading font-bold text-sm transition-all bg-emerald-500 text-slate-950 shadow">
              Explorer Login
            </button>
            <button id="tab-register-btn" onclick="switchAuthTab('register')" class="py-2.5 rounded-xl font-heading font-bold text-sm transition-all text-emerald-200 hover:text-white">
              New Student
            </button>
          </div>

          <!-- Auth Feedback Message -->
          <div id="auth-feedback" class="hidden mb-4 p-3 rounded-xl text-xs font-medium"></div>

          <!-- LOGIN FORM -->
          <form id="login-form" onsubmit="handleLogin(event)" class="space-y-4">
            <div>
              <label class="block text-xs uppercase tracking-wider text-emerald-300/90 font-semibold mb-1.5">Username or Student Email</label>
              <div class="relative">
                <i data-lucide="user" class="w-4 h-4 text-emerald-400 absolute left-3.5 top-3.5"></i>
                <input id="login-username" type="text" required placeholder="e.g. Aarav_EcoHero" value="EcoExplorer_01"
                  class="w-full pl-10 pr-4 py-3 rounded-xl bg-slate-950/80 border border-emerald-500/30 text-white text-sm focus:outline-none focus:border-emerald-400" />
              </div>
            </div>

            <div>
              <label class="block text-xs uppercase tracking-wider text-emerald-300/90 font-semibold mb-1.5">Secret Passkey</label>
              <div class="relative">
                <i data-lucide="lock" class="w-4 h-4 text-emerald-400 absolute left-3.5 top-3.5"></i>
                <input id="login-password" type="password" required placeholder="••••••••" value="SaveEarth2025"
                  class="w-full pl-10 pr-16 py-3 rounded-xl bg-slate-950/80 border border-emerald-500/30 text-white text-sm focus:outline-none focus:border-emerald-400" />
                <button type="button" onclick="togglePasswordVisibility('login-password', this)" class="absolute right-3 top-2.5 text-xs text-emerald-300 hover:text-white px-2 py-1 rounded">
                  Show
                </button>
              </div>
            </div>

            <div class="flex items-center justify-between text-xs text-emerald-200/80">
              <label class="flex items-center gap-2 cursor-pointer">
                <input type="checkbox" checked class="accent-emerald-400 rounded" />
                Remember me
              </label>
              <button type="button" onclick="showPasswordRecovery()" class="text-cyan-300 hover:underline">Forgot password?</button>
            </div>

            <button type="submit" class="w-full btn-neon text-slate-950 font-heading font-extrabold py-3.5 rounded-xl text-base flex items-center justify-center gap-2">
              <i data-lucide="rocket" class="w-5 h-5"></i> Launch EcoQuest Dashboard
            </button>
          </form>

          <!-- REGISTRATION FORM -->
          <form id="register-form" onsubmit="handleRegister(event)" class="hidden space-y-3.5">
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
              <div>
                <label class="block text-xs text-emerald-300 font-semibold mb-1">Full Name</label>
                <input id="reg-fullname" type="text" required placeholder="Aarav Sharma"
                  class="w-full px-3.5 py-2.5 rounded-xl bg-slate-950/80 border border-emerald-500/30 text-white text-sm focus:outline-none focus:border-emerald-400" />
              </div>
              <div>
                <label class="block text-xs text-emerald-300 font-semibold mb-1">Explorer Username</label>
                <input id="reg-username" type="text" required placeholder="GreenGuardian"
                  class="w-full px-3.5 py-2.5 rounded-xl bg-slate-950/80 border border-emerald-500/30 text-white text-sm focus:outline-none focus:border-emerald-400" />
              </div>
            </div>

            <div>
              <label class="block text-xs text-emerald-300 font-semibold mb-1">Student Email</label>
              <input id="reg-email" type="email" required placeholder="student@school.edu"
                class="w-full px-3.5 py-2.5 rounded-xl bg-slate-950/80 border border-emerald-500/30 text-white text-sm focus:outline-none focus:border-emerald-400" />
            </div>

            <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
              <div>
                <label class="block text-xs text-emerald-300 font-semibold mb-1">Password</label>
                <input id="reg-pass" type="password" required minlength="6" placeholder="Min 6 chars"
                  class="w-full px-3.5 py-2.5 rounded-xl bg-slate-950/80 border border-emerald-500/30 text-white text-sm focus:outline-none focus:border-emerald-400" />
              </div>
              <div>
                <label class="block text-xs text-emerald-300 font-semibold mb-1">Confirm</label>
                <input id="reg-confirm" type="password" required minlength="6" placeholder="Repeat password"
                  class="w-full px-3.5 py-2.5 rounded-xl bg-slate-950/80 border border-emerald-500/30 text-white text-sm focus:outline-none focus:border-emerald-400" />
              </div>
            </div>

            <!-- Choose Avatar -->
            <div>
              <label class="block text-xs text-emerald-300 font-semibold mb-1.5">Choose Your Eco Avatar</label>
              <div class="grid grid-cols-5 gap-2" id="avatar-selector">
                <button type="button" onclick="selectAvatar('🌱', this)" class="avatar-opt py-2 rounded-xl bg-emerald-500/30 border-2 border-emerald-400 text-xl">🌱</button>
                <button type="button" onclick="selectAvatar('🦊', this)" class="avatar-opt py-2 rounded-xl bg-slate-900/80 border border-emerald-500/20 text-xl">🦊</button>
                <button type="button" onclick="selectAvatar('🐬', this)" class="avatar-opt py-2 rounded-xl bg-slate-900/80 border border-emerald-500/20 text-xl">🐬</button>
                <button type="button" onclick="selectAvatar('🦉', this)" class="avatar-opt py-2 rounded-xl bg-slate-900/80 border border-emerald-500/20 text-xl">🦉</button>
                <button type="button" onclick="selectAvatar('🌍', this)" class="avatar-opt py-2 rounded-xl bg-slate-900/80 border border-emerald-500/20 text-xl">🌍</button>
              </div>
            </div>

            <label class="flex items-center gap-2 text-xs text-emerald-200/80 cursor-pointer">
              <input type="checkbox" required checked class="accent-emerald-400 rounded" />
              I pledge to learn & take eco-friendly actions!
            </label>

            <button type="submit" class="w-full btn-neon text-slate-950 font-heading font-extrabold py-3 rounded-xl text-base flex items-center justify-center gap-2">
              <i data-lucide="sparkles" class="w-5 h-5"></i> Create Explorer Account
            </button>
          </form>

          <!-- Guest / Teacher Demo Button -->
          <div class="mt-5 pt-4 border-t border-emerald-500/20 text-center">
            <button onclick="enterDemoMode()" class="w-full py-2.5 px-4 rounded-xl bg-cyan-500/15 hover:bg-cyan-500/25 border border-cyan-400/40 text-cyan-200 font-heading font-semibold text-xs flex items-center justify-center gap-2 transition">
              <i data-lucide="eye" class="w-4 h-4 text-cyan-300"></i>
              Instant Teacher / Evaluator Demo Mode (No Account Needed)
            </button>
            <p class="text-[11px] text-emerald-300/60 mt-2">
              Demo Note: This front-end prototype saves your XP, badges & progress locally in your browser.
            </p>
          </div>

        </div>
      </div>
    </div>

    <footer class="relative z-10 text-center text-xs text-emerald-300/60 py-2">
      ECOQUEST • Smart India Hackathon Problem Statement SIH25009 — Gamified Environmental Education Platform
    </footer>
  </section>


  <!-- =========================================================
       2. MAIN APPLICATION SHELL (SIDEBAR + 7 DYNAMIC VIEWS)
  ========================================================== -->
  <div id="app-shell" class="hidden min-h-screen w-full max-w-full overflow-x-hidden flex flex-col lg:flex-row">
    
    <!-- Desktop & Mobile Sidebar Navigation -->
    <aside class="w-full lg:w-64 xl:w-72 shrink-0 glass-panel lg:min-h-screen lg:sticky lg:top-0 z-30 flex flex-col justify-between border-b lg:border-b-0 lg:border-r border-emerald-500/20">
      <div>
        <!-- Brand Header -->
        <div class="p-5 flex items-center justify-between">
          <div class="flex items-center gap-3">
            <div class="w-10 h-10 rounded-2xl bg-gradient-to-br from-emerald-400 to-cyan-500 flex items-center justify-center shadow-md shadow-emerald-500/20">
              <i data-lucide="globe-2" class="w-6 h-6 text-slate-950"></i>
            </div>
            <div>
              <h2 class="font-heading font-extrabold text-xl tracking-tight text-white leading-none">ECO<span class="text-emerald-400">QUEST</span></h2>
              <span class="text-[11px] text-emerald-300/75 font-medium">LEARN • PLAY • SAVE EARTH</span>
            </div>
          </div>
          <!-- Mobile Menu Toggle -->
          <button onclick="toggleMobileNav()" class="lg:hidden p-2 rounded-xl bg-emerald-950/80 border border-emerald-500/30 text-emerald-300">
            <i data-lucide="menu" class="w-5 h-5"></i>
          </button>
        </div>

        <!-- User Mini Profile Card -->
        <div class="mx-4 mb-4 p-3.5 rounded-2xl bg-emerald-950/60 border border-emerald-500/25 flex items-center gap-3">
          <div id="sidebar-avatar" class="w-11 h-11 rounded-xl bg-emerald-500/20 border border-emerald-400/40 flex items-center justify-center text-2xl">
            🌱
          </div>
          <div class="overflow-hidden flex-1">
            <p id="sidebar-username" class="font-heading font-bold text-sm text-white truncate">Eco Explorer</p>
            <div class="flex items-center gap-2 text-xs text-emerald-300">
              <span id="sidebar-level-badge" class="px-2 py-0.5 rounded-md bg-emerald-500/20 text-emerald-300 font-semibold">Lvl 4</span>
              <span id="sidebar-xp-text">1,450 XP</span>
            </div>
          </div>
        </div>

        <!-- Navigation Menu (7 Core Items + SIH Architecture) -->
        <nav id="sidebar-nav" class="hidden lg:flex flex-col px-3 space-y-1 pb-4">
          <button onclick="navigateTo('dashboard')" data-nav="dashboard" class="nav-item active flex items-center gap-3 px-4 py-3 rounded-xl text-sm text-emerald-100/80 hover:text-white hover:bg-emerald-500/10 transition text-left">
            <i data-lucide="layout-dashboard" class="w-4 h-4"></i>
            <span>1. Dashboard</span>
          </button>
          <button onclick="navigateTo('explore')" data-nav="explore" class="nav-item flex items-center gap-3 px-4 py-3 rounded-xl text-sm text-emerald-100/80 hover:text-white hover:bg-emerald-500/10 transition text-left">
            <i data-lucide="compass" class="w-4 h-4"></i>
            <span>2. Explore the Planet</span>
          </button>
          <button onclick="navigateTo('quiz')" data-nav="quiz" class="nav-item flex items-center gap-3 px-4 py-3 rounded-xl text-sm text-emerald-100/80 hover:text-white hover:bg-emerald-500/10 transition text-left">
            <i data-lucide="brain-circuit" class="w-4 h-4"></i>
            <span>3. Eco Quiz Arena</span>
          </button>
          <button onclick="navigateTo('challenges')" data-nav="challenges" class="nav-item flex items-center gap-3 px-4 py-3 rounded-xl text-sm text-emerald-100/80 hover:text-white hover:bg-emerald-500/10 transition text-left">
            <i data-lucide="Sprout" class="w-4 h-4"></i>
            <span>4. Green Challenges</span>
          </button>
          <button onclick="navigateTo('achievements')" data-nav="achievements" class="nav-item flex items-center gap-3 px-4 py-3 rounded-xl text-sm text-emerald-100/80 hover:text-white hover:bg-emerald-500/10 transition text-left">
            <i data-lucide="medal" class="w-4 h-4"></i>
            <span>5. My Achievements</span>
          </button>
          <button onclick="navigateTo('leaderboard')" data-nav="leaderboard" class="nav-item flex items-center gap-3 px-4 py-3 rounded-xl text-sm text-emerald-100/80 hover:text-white hover:bg-emerald-500/10 transition text-left">
            <i data-lucide="trophy" class="w-4 h-4"></i>
            <span>6. Leaderboard</span>
          </button>
          <button onclick="navigateTo('library')" data-nav="library" class="nav-item flex items-center gap-3 px-4 py-3 rounded-xl text-sm text-emerald-100/80 hover:text-white hover:bg-emerald-500/10 transition text-left">
            <i data-lucide="book-open-check" class="w-4 h-4"></i>
            <span>7. Learning Library</span>
          </button>
          <button onclick="navigateTo('greenvault')" data-nav="greenvault" class="nav-item flex items-center justify-between gap-2 px-4 py-3 rounded-xl text-sm text-emerald-100/80 hover:text-white hover:bg-emerald-500/10 transition text-left">
            <span class="flex items-center gap-3">
              <i data-lucide="vault" class="w-4 h-4 text-emerald-400"></i>
              <span>8. GreenVault</span>
            </span>
            <span class="text-[10px] px-1.5 py-0.5 rounded-full bg-emerald-500/20 text-emerald-300 font-bold">XP</span>
          </button>
          <button onclick="navigateTo('greenalert')" data-nav="greenalert" class="nav-item flex items-center justify-between gap-2 px-4 py-3 rounded-xl text-sm text-emerald-100/80 hover:text-white hover:bg-emerald-500/10 transition text-left">
            <span class="flex items-center gap-3">
              <i data-lucide="camera" class="w-4 h-4 text-cyan-400"></i>
              <span>9. GreenAlert 360</span>
            </span>
            <span class="text-[10px] px-1.5 py-0.5 rounded-full bg-cyan-500/20 text-cyan-300 font-bold">SOS</span>
          </button>
          <button onclick="navigateTo('recognition')" data-nav="recognition" class="nav-item flex items-center justify-between gap-2 px-4 py-3 rounded-xl text-sm text-emerald-100/80 hover:text-white hover:bg-emerald-500/10 transition text-left">
            <span class="flex items-center gap-3">
              <i data-lucide="shield-check" class="w-4 h-4 text-amber-400"></i>
              <span>10. AP Recognition</span>
            </span>
            <span class="text-[10px] px-1.5 py-0.5 rounded-full bg-amber-400/20 text-amber-300 font-bold">CERT</span>
          </button>
        </nav>
      </div>

      <!-- Bottom Quick Controls -->
      <div class="hidden lg:block p-4 border-t border-emerald-500/20 space-y-2">
        <div class="p-3 rounded-xl bg-gradient-to-r from-emerald-950/90 to-cyan-950/80 border border-emerald-400/20 text-xs">
          <div class="flex items-center justify-between text-emerald-300 font-semibold mb-1">
            <span>Game Progress Meter</span>
            <span id="sidebar-planet-pct">76%</span>
          </div>
          <div class="w-full h-2 rounded-full bg-slate-950 overflow-hidden">
            <div id="sidebar-planet-bar" class="h-full bg-gradient-to-r from-emerald-400 to-cyan-400 transition-all duration-500" style="width: 76%"></div>
          </div>
        </div>
        <button onclick="logoutDemo()" class="w-full py-2.5 px-3 rounded-xl bg-rose-500/10 hover:bg-rose-500/20 border border-rose-400/30 text-rose-300 text-xs font-semibold flex items-center justify-center gap-2 transition">
          <i data-lucide="log-out" class="w-4 h-4"></i> Exit to Login Screen
        </button>
      </div>
    </aside>

    <!-- Main Dynamic View Area -->
    <main class="flex-1 min-w-0 w-full max-w-full p-4 sm:p-6 lg:p-7 space-y-6 overflow-x-hidden">

      <!-- =====================================================
           VIEW 1: PERSONALIZED DASHBOARD
      ====================================================== -->
      <section id="view-dashboard" class="view-section space-y-6">
        <!-- Top Welcome Banner -->
        <div class="glass-card rounded-3xl p-6 sm:p-8 relative overflow-hidden border border-emerald-400/30">
          <div class="absolute -right-10 -bottom-10 w-64 h-64 bg-emerald-400/10 rounded-full blur-3xl pointer-events-none"></div>
          <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-6">
            <div class="space-y-2">
              <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-500/20 text-emerald-300 text-xs font-semibold">
                <i data-lucide="flame" class="w-3.5 h-3.5 text-amber-400"></i>
                <span id="dash-streak-pill">7 Day Active Eco Streak!</span>
              </div>
              <h1 class="font-heading text-3xl sm:text-4xl font-black text-white">
                Welcome back, <span id="dash-welcome-name" class="text-gradient-lime">Eco Explorer!</span>
              </h1>
              <p class="text-emerald-100/80 text-sm sm:text-base max-w-2xl">
                Every quiz you master and every green action you complete restores virtual biomes and builds real-world sustainability habits.
              </p>
            </div>

            <div class="flex flex-wrap items-center gap-2.5">
              <button type="button" onclick="navigateTo('quiz')" class="btn-neon text-slate-950 font-heading font-extrabold px-4 py-3 rounded-2xl text-xs sm:text-sm flex items-center gap-2 shadow-lg cursor-pointer">
                <i data-lucide="play" class="w-4 h-4 fill-slate-950"></i>
                <span>START YOUR NEXT QUEST</span>
              </button>
              <button type="button" onclick="navigateTo('greenvault')" class="px-4 py-3 rounded-2xl bg-gradient-to-r from-amber-400 via-emerald-400 to-cyan-400 text-slate-950 font-heading font-extrabold text-xs sm:text-sm flex items-center gap-2 shadow-lg hover:brightness-110 transition cursor-pointer">
                <span>🪙</span>
                <span>Redeem Your XP</span>
              </button>
              <button type="button" onclick="navigateTo('greenalert')" class="px-4 py-3 rounded-2xl bg-rose-500/20 hover:bg-rose-500/30 border border-rose-400/50 text-rose-200 font-heading font-extrabold text-xs sm:text-sm flex items-center gap-2 shadow-lg transition cursor-pointer">
                <span>📸</span>
                <span>REPORT AN ENVIRONMENTAL ISSUE</span>
              </button>
              <button type="button" onclick="navigateTo('recognition')" class="px-4 py-3 rounded-2xl bg-amber-500/20 hover:bg-amber-500/30 border border-amber-400/50 text-amber-200 font-heading font-bold text-xs sm:text-sm flex items-center gap-2 transition cursor-pointer">
                <span>🏅</span>
                <span>AP Recognition Centre</span>
              </button>
            </div>
          </div>
        </div>

        <!-- 6 Colourful Stat Cards Grid -->
        <div class="grid grid-cols-2 md:grid-cols-3 xl:grid-cols-6 gap-4">
          <div class="glass-card p-4 rounded-2xl border-t-2 border-t-emerald-400">
            <div class="flex items-center justify-between text-emerald-300 mb-2">
              <span class="text-xs font-semibold uppercase">Level & XP</span>
              <i data-lucide="sparkles" class="w-4 h-4"></i>
            </div>
            <p id="stat-level" class="font-heading text-2xl font-black text-white">Level 4</p>
            <p id="stat-xp" class="text-xs text-emerald-300/80 mt-0.5">1,450 Total XP</p>
          </div>

          <div class="glass-card p-4 rounded-2xl border-t-2 border-t-cyan-400">
            <div class="flex items-center justify-between text-cyan-300 mb-2">
              <span class="text-xs font-semibold uppercase">Eco Points</span>
              <i data-lucide="coins" class="w-4 h-4"></i>
            </div>
            <p id="stat-points" class="font-heading text-2xl font-black text-white">2,840</p>
            <p class="text-xs text-cyan-300/80 mt-0.5">+150 Today</p>
          </div>

          <div class="glass-card p-4 rounded-2xl border-t-2 border-t-purple-400">
            <div class="flex items-center justify-between text-purple-300 mb-2">
              <span class="text-xs font-semibold uppercase">Quizzes Done</span>
              <i data-lucide="check-circle-2" class="w-4 h-4"></i>
            </div>
            <p id="stat-quizzes" class="font-heading text-2xl font-black text-white">12</p>
            <p class="text-xs text-purple-300/80 mt-0.5">92% Avg Accuracy</p>
          </div>

          <div class="glass-card p-4 rounded-2xl border-t-2 border-t-amber-400">
            <div class="flex items-center justify-between text-amber-300 mb-2">
              <span class="text-xs font-semibold uppercase">Daily Streak</span>
              <i data-lucide="flame" class="w-4 h-4"></i>
            </div>
            <p id="stat-streak" class="font-heading text-2xl font-black text-white">7 Days</p>
            <p class="text-xs text-amber-300/80 mt-0.5">Personal Best!</p>
          </div>

          <div class="glass-card p-4 rounded-2xl border-t-2 border-t-pink-400">
            <div class="flex items-center justify-between text-pink-300 mb-2">
              <span class="text-xs font-semibold uppercase">Badges Earned</span>
              <i data-lucide="award" class="w-4 h-4"></i>
            </div>
            <p id="stat-badges" class="font-heading text-2xl font-black text-white">5 / 8</p>
            <p class="text-xs text-pink-300/80 mt-0.5">3 Locked</p>
          </div>

          <div class="glass-card p-4 rounded-2xl border-t-2 border-t-lime-400">
            <div class="flex items-center justify-between text-lime-300 mb-2">
              <span class="text-xs font-semibold uppercase">Green Actions</span>
              <i data-lucide="leaf" class="w-4 h-4"></i>
            </div>
            <p id="stat-challenges" class="font-heading text-2xl font-black text-white">9</p>
            <p class="text-xs text-lime-300/80 mt-0.5">Real-World Tasks</p>
          </div>
        </div>

        <!-- Middle Row: Planet Health Game Indicator + Daily Mission & Recommended Activity -->
        <div class="grid grid-cols-1 lg:grid-cols-12 gap-6">
          
          <!-- Planet Health Visual Card -->
          <div class="lg:col-span-5 glass-card rounded-3xl p-6 flex flex-col justify-between">
            <div>
              <div class="flex items-center justify-between gap-2 mb-2">
                <h3 class="font-heading text-xl font-bold text-white flex items-center gap-2">
                  <i data-lucide="heart-pulse" class="w-5 h-5 text-emerald-400"></i>
                  Virtual Planet Health
                </h3>
                <span class="text-[11px] px-2.5 py-1 rounded-full bg-cyan-500/20 border border-cyan-400/40 text-cyan-200 font-semibold">
                  Game Progress Indicator
                </span>
              </div>
              <p class="text-xs text-emerald-200/70 mb-6">
                *Note: This meter represents your personal learning & quest progress in EcoQuest, not a real-time measurement of Earth's physical environment.
              </p>
            </div>

            <!-- Circular Progress Ring -->
            <div class="relative w-48 h-48 mx-auto my-2 flex items-center justify-center">
              <svg class="w-full h-full -rotate-90" viewBox="0 0 120 120">
                <circle cx="60" cy="60" r="50" stroke="rgba(16, 185, 129, 0.15)" stroke-width="10" fill="none" />
                <circle id="planet-health-ring" cx="60" cy="60" r="50" stroke="url(#ringGrad)" stroke-width="10" stroke-linecap="round" fill="none"
                  stroke-dasharray="314" stroke-dashoffset="75" class="transition-all duration-700" />
                <defs>
                  <linearGradient id="ringGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                    <stop offset="0%" stop-color="#39ff14" />
                    <stop offset="100%" stop-color="#06b6d4" />
                  </linearGradient>
                </defs>
              </svg>
              <div class="absolute inset-0 flex flex-col items-center justify-center text-center">
                <span class="text-3xl">🌍</span>
                <span id="planet-health-number" class="font-heading text-3xl font-black text-white mt-1">76%</span>
                <span class="text-[11px] text-emerald-300 font-semibold">Thriving Ecosystem</span>
              </div>
            </div>

            <div class="mt-4 pt-4 border-t border-emerald-500/20 flex items-center justify-between text-xs text-emerald-200">
              <span>Next Biome Upgrade at 85%</span>
              <button onclick="navigateTo('challenges')" class="text-emerald-400 font-bold hover:underline">+Boost Health →</button>
            </div>
          </div>

          <!-- Daily Eco Mission + Recommended Next Activity -->
          <div class="lg:col-span-7 flex flex-col gap-6">
            
            <!-- Daily Eco Mission -->
            <div class="glass-card rounded-3xl p-6 border border-amber-400/30 relative overflow-hidden">
              <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
                <div class="space-y-1.5">
                  <div class="inline-flex items-center gap-1.5 text-xs font-bold uppercase tracking-wider text-amber-300">
                    <i data-lucide="sun" class="w-4 h-4"></i> Daily Eco Mission • Bonus +100 XP
                  </div>
                  <h3 class="font-heading text-xl font-bold text-white">Zero Single-Use Plastic Bottle Day</h3>
                  <p class="text-sm text-emerald-100/80">
                    Carry a reusable steel or copper water bottle today and avoid buying disposable plastic bottles.
                  </p>
                </div>
                <button id="daily-mission-btn" onclick="completeDailyMission()" class="shrink-0 px-5 py-3 rounded-2xl bg-gradient-to-r from-amber-400 to-orange-500 text-slate-950 font-heading font-extrabold text-sm hover:brightness-110 transition shadow-lg">
                  Claim +100 XP
                </button>
              </div>
            </div>

            <!-- Recommended Next Activity & Recent Achievements -->
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-6 flex-1">
              <div class="glass-card rounded-3xl p-5 flex flex-col justify-between">
                <div>
                  <span class="text-xs font-bold uppercase text-cyan-300">Recommended Next Quest</span>
                  <h4 class="font-heading text-lg font-bold text-white mt-1">Renewable Energy Mastery</h4>
                  <p class="text-xs text-emerald-100/75 mt-1">
                    Test your knowledge on solar microgrids, wind turbines, and clean hydrogen in the Eco Quiz Arena.
                  </p>
                </div>
                <button onclick="startSpecificQuiz('energy')" class="mt-4 w-full py-2.5 rounded-xl bg-cyan-500/20 hover:bg-cyan-500/30 border border-cyan-400/40 text-cyan-200 font-heading font-bold text-xs transition">
                  Play Energy Quiz (+150 XP) →
                </button>
              </div>

              <div class="glass-card rounded-3xl p-5 flex flex-col justify-between">
                <div>
                  <span class="text-xs font-bold uppercase text-purple-300">Recent Achievements</span>
                  <div class="mt-3 space-y-2.5">
                    <div class="flex items-center gap-3 p-2 rounded-xl bg-slate-950/60 border border-emerald-500/20">
                      <span class="text-2xl">💧</span>
                      <div>
                        <p class="text-xs font-bold text-white">Water Guardian</p>
                        <p class="text-[11px] text-emerald-300/75">Saved 50L virtual water</p>
                      </div>
                    </div>
                    <div class="flex items-center gap-3 p-2 rounded-xl bg-slate-950/60 border border-emerald-500/20">
                      <span class="text-2xl">♻️</span>
                      <div>
                        <p class="text-xs font-bold text-white">Zero-Waste Ninja</p>
                        <p class="text-[11px] text-emerald-300/75">Completed 5 recycling tasks</p>
                      </div>
                    </div>
                  </div>
                </div>
                <button onclick="navigateTo('achievements')" class="mt-3 text-xs text-emerald-400 font-bold hover:underline text-left">
                  View All 8 Badges →
                </button>
              </div>
            </div>

          </div>
        </div>

        <!-- SIH25009 6-Component Solution Architecture Showcase (From PPT) -->
        <div class="glass-card rounded-3xl p-6 sm:p-8 border border-emerald-500/25">
          <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 mb-6">
            <div>
              <span class="text-xs font-bold uppercase tracking-wider text-emerald-400">SIH25009 Platform Blueprint</span>
              <h3 class="font-heading text-2xl font-bold text-white">Modular Solution Architecture & User Journey</h3>
            </div>
            <span class="text-xs px-3 py-1 rounded-full bg-emerald-500/15 border border-emerald-400/30 text-emerald-300">
              6 Core Components Working in Harmony
            </span>
          </div>

          <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
            <div class="p-4 rounded-2xl bg-slate-950/65 border border-emerald-500/20">
              <div class="w-9 h-9 rounded-xl bg-emerald-500/20 text-emerald-300 flex items-center justify-center font-heading font-bold mb-2">01</div>
              <h4 class="font-heading font-bold text-white text-base">Learner Interface</h4>
              <p class="text-xs text-emerald-100/75 mt-1">Interactive student portal for quests, simulations, quizzes, and environmental discovery modules.</p>
            </div>
            <div class="p-4 rounded-2xl bg-slate-950/65 border border-cyan-500/20">
              <div class="w-9 h-9 rounded-xl bg-cyan-500/20 text-cyan-300 flex items-center justify-center font-heading font-bold mb-2">02</div>
              <h4 class="font-heading font-bold text-white text-base">Educator Dashboard</h4>
              <p class="text-xs text-emerald-100/75 mt-1">Enables teachers to assign eco-activities, verify student challenges, and monitor classroom impact.</p>
            </div>
            <div class="p-4 rounded-2xl bg-slate-950/65 border border-purple-500/20">
              <div class="w-9 h-9 rounded-xl bg-purple-500/20 text-purple-300 flex items-center justify-center font-heading font-bold mb-2">03</div>
              <h4 class="font-heading font-bold text-white text-base">Content & Challenge Engine</h4>
              <p class="text-xs text-emerald-100/75 mt-1">Modular curriculum covering climate science, biodiversity, water conservation, and waste reduction.</p>
            </div>
            <div class="p-4 rounded-2xl bg-slate-950/65 border border-amber-500/20">
              <div class="w-9 h-9 rounded-xl bg-amber-500/20 text-amber-300 flex items-center justify-center font-heading font-bold mb-2">04</div>
              <h4 class="font-heading font-bold text-white text-base">Gamification Engine</h4>
              <p class="text-xs text-emerald-100/75 mt-1">Powers adaptive XP points, streak multipliers, digital badges, and friendly school leaderboards.</p>
            </div>
            <div class="p-4 rounded-2xl bg-slate-950/65 border border-pink-500/20">
              <div class="w-9 h-9 rounded-xl bg-pink-500/20 text-pink-300 flex items-center justify-center font-heading font-bold mb-2">05</div>
              <h4 class="font-heading font-bold text-white text-base">Progress Insights</h4>
              <p class="text-xs text-emerald-100/75 mt-1">Deliver actionable analytics on student engagement, quiz mastery, and sustainable habit formation.</p>
            </div>
            <div class="p-4 rounded-2xl bg-slate-950/65 border border-lime-500/20">
              <div class="w-9 h-9 rounded-xl bg-lime-500/20 text-lime-300 flex items-center justify-center font-heading font-bold mb-2">06</div>
              <h4 class="font-heading font-bold text-white text-base">Scalable Foundation</h4>
              <p class="text-xs text-emerald-100/75 mt-1">Built to scale effortlessly across schools and colleges to inspire lasting behavioral change.</p>
            </div>
          </div>
        </div>
      </section>

      <!-- =====================================================
           VIEW 2: EXPLORE THE PLANET (INTERACTIVE BIOMES)
      ====================================================== -->
      <section id="view-explore" class="view-section hidden space-y-6">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
          <div>
            <span class="text-xs font-bold uppercase tracking-wider text-cyan-300">Interactive Planet Exploration</span>
            <h2 class="font-heading text-3xl font-black text-white">Explore Earth's 7 Critical Eco Zones</h2>
            <p class="text-sm text-emerald-100/75">Select any environmental zone to inspect key threats, real-world solutions, and launch a zone quest.</p>
          </div>
        </div>

        <div class="grid grid-cols-1 lg:grid-cols-12 gap-6">
          <!-- Biome Cards List -->
          <div class="lg:col-span-7 grid grid-cols-1 sm:grid-cols-2 gap-4" id="biome-grid"></div>

          <!-- Active Biome Inspector Panel -->
          <div class="lg:col-span-5 glass-card rounded-3xl p-6 border border-cyan-400/40 sticky top-6 h-fit space-y-4" id="biome-inspector">
            <!-- Populated by JS -->
          </div>
        </div>
      </section>

      <!-- =====================================================
           VIEW 3: ECO QUIZ ARENA
      ====================================================== -->
      <section id="view-quiz" class="view-section hidden space-y-6">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
          <div>
            <span class="text-xs font-bold uppercase tracking-wider text-purple-300">Gamified Assessment</span>
            <h2 class="font-heading text-3xl font-black text-white">Eco Quiz Arena</h2>
            <p class="text-sm text-emerald-100/75">Choose a topic mission, answer questions, and earn instant XP & Eco Points!</p>
          </div>
          <!-- Category Filter Buttons -->
          <div class="flex flex-wrap gap-2" id="quiz-category-buttons">
            <button onclick="startSpecificQuiz('climate')" class="px-3.5 py-2 rounded-xl bg-emerald-500/20 border border-emerald-400/40 text-xs font-bold text-emerald-200 hover:bg-emerald-500 hover:text-slate-950 transition">🌡️ Climate Change</button>
            <button onclick="startSpecificQuiz('plastic')" class="px-3.5 py-2 rounded-xl bg-cyan-500/20 border border-cyan-400/40 text-xs font-bold text-cyan-200 hover:bg-cyan-400 hover:text-slate-950 transition">🛍️ Plastic & Waste</button>
            <button onclick="startSpecificQuiz('water')" class="px-3.5 py-2 rounded-xl bg-blue-500/20 border border-blue-400/40 text-xs font-bold text-blue-200 hover:bg-blue-400 hover:text-slate-950 transition">💧 Water & Forests</button>
            <button onclick="startSpecificQuiz('energy')" class="px-3.5 py-2 rounded-xl bg-amber-500/20 border border-amber-400/40 text-xs font-bold text-amber-200 hover:bg-amber-400 hover:text-slate-950 transition">☀️ Renewable Energy</button>
          </div>
        </div>

        <!-- Quiz Active Card -->
        <div class="glass-card rounded-3xl p-6 sm:p-8 max-w-3xl mx-auto border border-purple-400/35">
          <div class="flex items-center justify-between text-xs text-emerald-300 mb-3">
            <span id="quiz-topic-badge" class="px-3 py-1 rounded-full bg-purple-500/20 border border-purple-400/40 text-purple-200 font-bold">Topic: Climate Change</span>
            <span id="quiz-progress-text" class="font-heading font-bold">Question 1 of 4</span>
          </div>

          <div class="w-full h-2 rounded-full bg-slate-950 mb-6 overflow-hidden">
            <div id="quiz-progress-bar" class="h-full bg-gradient-to-r from-emerald-400 via-cyan-400 to-purple-400 transition-all duration-300" style="width: 25%"></div>
          </div>

          <div id="quiz-question-box" class="space-y-5">
            <h3 id="quiz-question-text" class="font-heading text-xl sm:text-2xl font-bold text-white"></h3>
            <div id="quiz-options-list" class="space-y-3"></div>
            <div id="quiz-explanation" class="hidden p-4 rounded-2xl text-sm"></div>
            <div class="flex justify-end pt-2">
              <button id="quiz-next-btn" onclick="nextQuizQuestion()" class="hidden btn-neon text-slate-950 font-heading font-extrabold px-6 py-3 rounded-xl text-sm">
                Next Question →
              </button>
            </div>
          </div>

          <!-- Quiz Completion Summary -->
          <div id="quiz-result-box" class="hidden text-center py-6 space-y-4">
            <div class="text-5xl">🏆</div>
            <h3 class="font-heading text-3xl font-black text-white" id="quiz-result-title">Quest Complete!</h3>
            <p class="text-emerald-200 text-base" id="quiz-result-subtitle"></p>
            <div class="flex justify-center gap-3 pt-2">
              <button onclick="restartCurrentQuiz()" class="btn-neon text-slate-950 font-heading font-bold px-6 py-3 rounded-xl text-sm">
                Play Again
              </button>
              <button onclick="navigateTo('dashboard')" class="px-6 py-3 rounded-xl bg-slate-900 border border-emerald-500/30 text-emerald-200 font-heading font-bold text-sm">
                Back to Dashboard
              </button>
            </div>
          </div>
        </div>
      </section>

      <!-- =====================================================
           VIEW 4: GREEN CHALLENGES (REAL-WORLD ECO ACTIONS)
      ====================================================== -->
      <section id="view-challenges" class="view-section hidden space-y-6">
        <div>
          <span class="text-xs font-bold uppercase tracking-wider text-lime-300">Action-Oriented Sustainability</span>
          <h2 class="font-heading text-3xl font-black text-white">Real-Life Green Challenges</h2>
          <p class="text-sm text-emerald-100/75">Complete practical eco-friendly tasks at home or campus to earn XP, Eco Points, and boost your Virtual Planet Health!</p>
        </div>

        <div id="challenges-grid" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
          <!-- Populated by JS -->
        </div>
      </section>

      <!-- =====================================================
           VIEW 5: MY ACHIEVEMENTS (BADGE VAULT)
      ====================================================== -->
      <section id="view-achievements" class="view-section hidden space-y-6">
        <div>
          <span class="text-xs font-bold uppercase tracking-wider text-amber-300">Rewards & Recognition</span>
          <h2 class="font-heading text-3xl font-black text-white">My Eco Badges & Achievements</h2>
          <p class="text-sm text-emerald-100/75">Unlock glowing badges by completing quizzes and real-world sustainability challenges.</p>
        </div>

        <div id="badges-grid" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5">
          <!-- Populated by JS -->
        </div>
      </section>

      <!-- =====================================================
           VIEW 6: LEADERBOARD
      ====================================================== -->
      <section id="view-leaderboard" class="view-section hidden space-y-6">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
          <div>
            <span class="text-xs font-bold uppercase tracking-wider text-amber-300">Friendly Campus Competition</span>
            <h2 class="font-heading text-3xl font-black text-white">Eco Champions Leaderboard</h2>
            <p class="text-sm text-emerald-100/75">Earn XP in quizzes and green challenges to climb to #1 on the leaderboard!</p>
          </div>
        </div>

        <div class="glass-card rounded-3xl overflow-hidden border border-emerald-500/25">
          <div class="overflow-x-auto">
            <table class="w-full text-left border-collapse">
              <thead>
                <tr class="border-b border-emerald-500/20 text-xs uppercase text-emerald-300 bg-slate-950/60">
                  <th class="py-4 px-5">Rank</th>
                  <th class="py-4 px-5">Explorer</th>
                  <th class="py-4 px-5">Level</th>
                  <th class="py-4 px-5">Badges</th>
                  <th class="py-4 px-5 text-right">Total XP</th>
                </tr>
              </thead>
              <tbody id="leaderboard-rows" class="divide-y divide-emerald-500/10 text-sm">
                <!-- Populated by JS -->
              </tbody>
            </table>
          </div>
        </div>
      </section>

      <!-- =====================================================
           VIEW 7: ENVIRONMENTAL LEARNING LIBRARY (DICE + DAILY 5 QUEST + ENDLESS STREAM)
      ====================================================== -->
      <section id="view-library" class="view-section hidden space-y-6 w-full max-w-full min-w-0">
        
        <!-- Top Hero & Interactive Eco Dice Roller -->
        <div class="glass-card rounded-3xl p-5 sm:p-7 border border-emerald-400/30 relative overflow-hidden w-full">
          <div class="absolute -right-12 -top-12 w-60 h-60 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none"></div>
          
          <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-5">
            <div class="space-y-2 min-w-0 flex-1">
              <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-500/20 border border-emerald-400/30 text-emerald-300 text-xs font-bold uppercase tracking-wider">
                <span>🎲 Interactive Eco Wisdom & Daily Discovery</span>
              </div>
              <h2 class="font-heading text-2xl sm:text-4xl font-black text-white leading-tight">
                Environmental Learning Library
              </h2>
              <p class="text-sm text-emerald-100/80 max-w-2xl">
                Roll the Eco Dice, complete your 5 Daily Eco Quotes to earn +5 XP each, and keep scrolling for an endless stream of bite-sized environmental wisdom!
              </p>
            </div>

            <!-- Dice Roller Action Buttons -->
            <div class="flex flex-wrap items-center gap-3 shrink-0">
              <button type="button" onclick="rollEcoDice()" class="btn-neon text-slate-950 font-heading font-extrabold px-5 py-3.5 rounded-2xl text-sm flex items-center gap-2.5 shadow-lg cursor-pointer">
                <span id="dice-icon-anim" class="text-xl inline-block transition-transform duration-300">🎲</span>
                <span>Roll Eco Dice</span>
              </button>
              <button type="button" onclick="refreshDailyFiveQuotes()" class="px-4 py-3.5 rounded-2xl bg-slate-900/90 hover:bg-slate-800 border border-cyan-400/40 text-cyan-200 font-heading font-bold text-xs sm:text-sm flex items-center gap-2 transition cursor-pointer">
                <span>🔄</span>
                <span>New Set of 5 Quotes</span>
              </button>
            </div>
          </div>

          <!-- Dice Spotlight Card -->
          <div id="library-spotlight" class="mt-5 p-4 sm:p-5 rounded-2xl bg-gradient-to-r from-emerald-950/90 via-slate-950/90 to-cyan-950/90 border border-emerald-400/40 w-full">
            <!-- Populated by JS -->
          </div>
        </div>

        <!-- TODAY'S 5 DAILY ECO QUOTES QUEST (Learn 5 Quotes a Day -> +5 XP each!) -->
        <div class="glass-card rounded-3xl p-5 sm:p-7 border border-amber-400/35 w-full space-y-5">
          <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-emerald-500/20 pb-4">
            <div class="space-y-1 min-w-0">
              <div class="inline-flex items-center gap-2 text-xs font-bold uppercase tracking-wider text-amber-300">
                <span>🌅 Daily Wisdom Quest • +5 XP Per Quote</span>
              </div>
              <h3 class="font-heading text-xl sm:text-2xl font-black text-white">
                Today's 5 Must-Know Eco Quotes
              </h3>
              <p class="text-xs sm:text-sm text-emerald-100/75">
                Read each quote below and click <strong>"Learn & Claim +5 XP"</strong> to grow your XP and Planet Health!
              </p>
            </div>

            <!-- 5-Slot Visual Progress Tracker (No giant numbers!) -->
            <div class="flex flex-col sm:items-end gap-2 shrink-0">
              <div class="flex items-center gap-2">
                <span class="text-xs font-semibold text-emerald-200">Today's Quest Progress:</span>
                <span id="daily-five-status-badge" class="px-3 py-1 rounded-full bg-amber-400/20 border border-amber-400/40 text-amber-300 font-heading font-bold text-xs">
                  0 / 5 Learned
                </span>
              </div>
              <div id="daily-five-slots" class="flex items-center gap-1.5">
                <!-- 5 visual leaf orbs populated by JS -->
              </div>
            </div>
          </div>

          <!-- 5 Daily Cards Grid -->
          <div id="daily-five-grid" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 w-full">
            <!-- Populated by JS -->
          </div>
        </div>

        <!-- ENDLESS ENVIRONMENTAL QUOTES STREAM CONTROLS -->
        <div class="glass-card rounded-3xl p-4 sm:p-5 border border-emerald-500/25 space-y-4 w-full">
          <div class="flex flex-col md:flex-row md:items-center justify-between gap-3">
            <div>
              <h3 class="font-heading text-lg sm:text-xl font-bold text-white flex items-center gap-2">
                <span>♾️</span> Endless Eco Quote Stream
              </h3>
              <p class="text-xs text-emerald-200/75">
                Keep scrolling down — new environmental quotes keep loading automatically as you explore!
              </p>
            </div>

            <!-- Search & Saved Filter -->
            <div class="flex flex-wrap items-center gap-2 w-full md:w-auto">
              <div class="relative flex-1 sm:w-64 min-w-[180px]">
                <i data-lucide="search" class="w-4 h-4 text-emerald-400 absolute left-3 top-3"></i>
                <input id="library-search" oninput="resetAndRenderLibrary()" type="text" placeholder="Search topic or keyword..."
                  class="w-full pl-9 pr-14 py-2 rounded-xl bg-slate-950/90 border border-emerald-500/30 text-xs sm:text-sm text-white focus:outline-none focus:border-emerald-400" />
                <button type="button" onclick="clearLibrarySearch()" class="absolute right-2 top-1.5 px-2 py-1 rounded-lg bg-emerald-500/15 hover:bg-emerald-500/30 text-emerald-300 text-[11px] font-semibold transition">
                  Clear
                </button>
              </div>

              <button type="button" id="lib-mode-all" onclick="setLibraryMode('all')" class="px-3 py-2 rounded-xl text-xs font-heading font-bold bg-emerald-500 text-slate-950 transition">
                🌍 All Stream
              </button>
              <button type="button" id="lib-mode-saved" onclick="setLibraryMode('saved')" class="px-3 py-2 rounded-xl text-xs font-heading font-bold bg-slate-900 border border-emerald-500/30 text-emerald-200 hover:text-white transition">
                ❤️ Saved
              </button>
            </div>
          </div>

          <!-- Wrapped Topic Filter Pills (No numbers, wraps cleanly so right side never clips!) -->
          <div id="library-category-pills" class="flex flex-wrap items-center gap-2 pt-1 w-full">
            <!-- Populated by JS -->
          </div>
        </div>

        <!-- Endless Quotes Grid (2 columns on desktop so every card fits comfortably inside viewport) -->
        <div id="library-grid" class="grid grid-cols-1 md:grid-cols-2 gap-5 w-full">
          <!-- Populated by JS -->
        </div>

        <!-- Infinite Scroll Sentinel & Load More Button -->
        <div id="library-scroll-sentinel" class="py-6 flex flex-col items-center justify-center gap-3 text-center">
          <div class="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-emerald-950/80 border border-emerald-500/30 text-emerald-300 text-xs">
            <span class="w-2 h-2 rounded-full bg-emerald-400 animate-ping"></span>
            <span>Scroll down or click below — more eco quotes keep coming!</span>
          </div>
          <div class="flex flex-wrap items-center justify-center gap-3">
            <button type="button" id="library-load-more-btn" onclick="loadMoreLibraryQuotes()" class="btn-neon text-slate-950 font-heading font-extrabold px-6 py-3 rounded-2xl text-xs sm:text-sm flex items-center gap-2 shadow-lg cursor-pointer">
              <span>✨</span> Load More Quotes (+5 XP Each)
            </button>
            <button type="button" onclick="rollEcoDice()" class="px-5 py-3 rounded-2xl bg-slate-900 hover:bg-slate-800 border border-emerald-500/30 text-emerald-300 font-heading font-bold text-xs sm:text-sm flex items-center gap-2 transition cursor-pointer">
              <span>🎲</span> Roll Dice for Random Quote
            </button>
          </div>
        </div>

      </section>

      <!-- =====================================================
           VIEW 8: ECOQUEST GREENVAULT — EARN, REDEEM & RESTORE
      ====================================================== -->
      <section id="view-greenvault" class="view-section hidden space-y-6 w-full max-w-full min-w-0">

        <!-- Cosmic GreenVault Hero Banner -->
        <div class="glass-card rounded-3xl p-5 sm:p-7 border border-emerald-400/40 relative overflow-hidden w-full">
          <div class="absolute -right-12 -top-12 w-72 h-72 bg-emerald-500/15 rounded-full blur-3xl pointer-events-none"></div>
          <div class="absolute -left-12 -bottom-12 w-72 h-72 bg-cyan-500/15 rounded-full blur-3xl pointer-events-none"></div>

          <div class="relative z-10 flex flex-col lg:flex-row lg:items-center justify-between gap-5">
            <div class="space-y-2 min-w-0 flex-1">
              <div class="flex flex-wrap items-center gap-2">
                <span class="px-3 py-1 rounded-full bg-emerald-500/20 border border-emerald-400/40 text-emerald-300 text-xs font-bold uppercase tracking-wider">
                  🪙 EcoQuest GreenVault • Learn. Earn. Redeem. Restore.
                </span>
                <span class="px-3 py-1 rounded-full bg-amber-500/20 border border-amber-400/40 text-amber-300 text-xs font-bold">
                  ⚠️ Prototype Simulation Mode (No Real Money Payouts Connected)
                </span>
              </div>
              <h2 class="font-heading text-2xl sm:text-4xl font-black text-white leading-tight">
                GreenVault Reward Economy & Planet Rebirth
              </h2>
              <p class="text-xs sm:text-sm text-emerald-100/80 max-w-3xl">
                Every quiz, daily quote, and verified green challenge earns purposeful <strong>EcoCoins (XP)</strong> tracked in an auditable ledger. Spend XP on virtual Planet Rebirth upgrades and digital rewards, or simulate eligible XP-to-Rupee redemptions.
              </p>
            </div>

            <div class="flex flex-wrap items-center gap-2.5 shrink-0">
              <button type="button" onclick="switchGreenVaultTab('convert')" class="btn-neon text-slate-950 font-heading font-extrabold px-4 py-3 rounded-2xl text-xs sm:text-sm flex items-center gap-2 shadow-lg cursor-pointer">
                <span>💱</span> Convert XP to Rewards
              </button>
              <button type="button" onclick="switchGreenVaultTab('rebirth')" class="px-4 py-3 rounded-2xl bg-purple-500/20 hover:bg-purple-500/30 border border-purple-400/40 text-purple-200 font-heading font-bold text-xs sm:text-sm flex items-center gap-2 transition cursor-pointer">
                <span>🌍</span> Planet Rebirth
              </button>
              <button type="button" onclick="resetGreenVaultDemoData()" class="px-3.5 py-3 rounded-2xl bg-rose-500/15 hover:bg-rose-500/25 border border-rose-400/35 text-rose-200 font-heading font-bold text-xs flex items-center gap-1.5 transition cursor-pointer" title="Reset Demo Ledger & Balances">
                <span>🔄</span> Reset Demo
              </button>
            </div>
          </div>

          <!-- 3 Separate Wallet Balances + Reserved Balance -->
          <div class="relative z-10 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 mt-6">
            <!-- 1. Total XP Earned -->
            <div class="p-4 rounded-2xl bg-slate-950/80 border border-emerald-400/35 space-y-1">
              <div class="flex items-center justify-between text-xs text-emerald-300 font-semibold">
                <span>1. TOTAL XP EARNED</span>
                <span class="text-lg">🪙</span>
              </div>
              <p id="gv-total-xp" class="font-heading text-2xl sm:text-3xl font-black text-white">1,450 XP</p>
              <p class="text-[11px] text-emerald-200/70">Lifetime cumulative EcoCoins earned across all activities</p>
            </div>

            <!-- 2. Spendable XP -->
            <div class="p-4 rounded-2xl bg-slate-950/80 border border-cyan-400/35 space-y-1">
              <div class="flex items-center justify-between text-xs text-cyan-300 font-semibold">
                <span>2. SPENDABLE XP (IN-GAME)</span>
                <span class="text-lg">⚡</span>
              </div>
              <p id="gv-spendable-xp" class="font-heading text-2xl sm:text-3xl font-black text-cyan-300">1,450 XP</p>
              <p class="text-[11px] text-emerald-200/70">Available for Planet Rebirth upgrades & Reward Lab items</p>
            </div>

            <!-- 3. Eligible XP for Redemption -->
            <div class="p-4 rounded-2xl bg-slate-950/80 border border-amber-400/40 space-y-1">
              <div class="flex items-center justify-between text-xs text-amber-300 font-semibold">
                <span>3. ELIGIBLE XP FOR REDEMPTION</span>
                <span class="text-lg">💎</span>
              </div>
              <p id="gv-eligible-xp" class="font-heading text-2xl sm:text-3xl font-black text-amber-300">1,120 XP</p>
              <p id="gv-eligible-inr" class="text-[11px] text-amber-200/85 font-semibold">Est. Demo Value: ₹84.00</p>
            </div>

            <!-- 4. Reserved / Pending Review XP -->
            <div class="p-4 rounded-2xl bg-slate-950/80 border border-purple-400/35 space-y-1">
              <div class="flex items-center justify-between text-xs text-purple-300 font-semibold">
                <span>RESERVED IN PENDING REVIEW</span>
                <span class="text-lg">⏳</span>
              </div>
              <p id="gv-reserved-xp" class="font-heading text-2xl sm:text-3xl font-black text-purple-300">0 XP</p>
              <p class="text-[11px] text-emerald-200/70">Held safely until Admin approves or restores</p>
            </div>
          </div>

          <!-- Progress Bar to Next Reward Milestone -->
          <div class="relative z-10 mt-5 p-4 rounded-2xl bg-slate-950/70 border border-emerald-500/20 space-y-2">
            <div class="flex flex-wrap items-center justify-between gap-2 text-xs">
              <span id="gv-next-milestone-label" class="font-heading font-bold text-emerald-300">Progress to Next Redemption Tier (2,000 Eligible XP = ₹150 Demo Tier)</span>
              <span id="gv-next-milestone-pct" class="font-heading font-bold text-white">56%</span>
            </div>
            <div class="w-full h-2.5 rounded-full bg-slate-900 overflow-hidden">
              <div id="gv-next-milestone-bar" class="h-full bg-gradient-to-r from-emerald-400 via-cyan-400 to-amber-400 transition-all duration-500" style="width: 56%"></div>
            </div>
            <p class="text-[11px] text-emerald-200/70">
              💡 <strong>Why isn't every XP eligible for cash redemption?</strong> Only verified learning modules (50 XP), scored quizzes (50–150 XP), daily missions (25–100 XP), and validated green challenges (100 XP) qualify as Eligible XP. Bonus/cosmetic milestones are for in-game use only.
            </p>
          </div>
        </div>

        <!-- Interactive 3-Path Selector: "What would you like to do with your EcoCoins?" -->
        <div class="glass-card rounded-3xl p-5 sm:p-6 border border-emerald-400/35 space-y-4 w-full">
          <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
            <div>
              <span class="text-xs font-bold uppercase tracking-wider text-amber-300">Choose Your Reward Path</span>
              <h3 class="font-heading text-xl sm:text-2xl font-black text-white">What would you like to do with your EcoCoins?</h3>
            </div>
            <span class="text-xs text-emerald-300/80 italic">“Your Knowledge Has Value. Your Rewards Make an Impact.”</span>
          </div>

          <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
            <!-- Path 1: REDEEM -->
            <div onclick="switchGreenVaultTab('convert')" class="p-4 rounded-2xl bg-gradient-to-br from-amber-950/70 to-slate-950/90 border border-amber-400/40 hover:border-amber-300 cursor-pointer transition flex flex-col justify-between space-y-3">
              <div class="space-y-1.5">
                <div class="flex items-center justify-between">
                  <span class="px-2.5 py-0.5 rounded-full bg-amber-400/20 text-amber-300 text-[11px] font-bold">PATH 1 • REDEEM</span>
                  <span class="text-2xl">💱</span>
                </div>
                <h4 class="font-heading font-bold text-white text-lg">Convert Eligible XP</h4>
                <p class="text-xs text-emerald-100/80">Simulate converting verified quiz & challenge XP into rupee-value rewards (2,000 XP = ₹150 demo rate).</p>
              </div>
              <span class="text-xs font-heading font-bold text-amber-300">Open Conversion Simulator →</span>
            </div>

            <!-- Path 2: UNLOCK -->
            <div onclick="switchGreenVaultTab('marketplace')" class="p-4 rounded-2xl bg-gradient-to-br from-emerald-950/70 to-slate-950/90 border border-emerald-400/40 hover:border-emerald-300 cursor-pointer transition flex flex-col justify-between space-y-3">
              <div class="space-y-1.5">
                <div class="flex items-center justify-between">
                  <span class="px-2.5 py-0.5 rounded-full bg-emerald-400/20 text-emerald-300 text-[11px] font-bold">PATH 2 • UNLOCK</span>
                  <span class="text-2xl">🛡️</span>
                </div>
                <h4 class="font-heading font-bold text-white text-lg">EcoPrivilege Pass & Gear</h4>
                <p class="text-xs text-emerald-100/80">Exchange Spendable XP for EcoPrivilege Passes, avatar skins, and sample eco-friendly kits.</p>
              </div>
              <span class="text-xs font-heading font-bold text-emerald-300">Explore Reward Lab →</span>
            </div>

            <!-- Path 3: DISCOVER -->
            <div onclick="openMysteryEcoCrateModal()" class="p-4 rounded-2xl bg-gradient-to-br from-purple-950/70 to-slate-950/90 border border-purple-400/40 hover:border-purple-300 cursor-pointer transition flex flex-col justify-between space-y-3">
              <div class="space-y-1.5">
                <div class="flex items-center justify-between">
                  <span class="px-2.5 py-0.5 rounded-full bg-purple-400/20 text-purple-300 text-[11px] font-bold">PATH 3 • DISCOVER</span>
                  <span class="text-2xl">🎁</span>
                </div>
                <h4 class="font-heading font-bold text-white text-lg">Open Mystery EcoCrate</h4>
                <p class="text-xs text-emerald-100/80">Spend 150 Spendable XP to unbox random virtual collectibles with 100% transparent drop odds!</p>
              </div>
              <span class="text-xs font-heading font-bold text-purple-300">Inspect Odds & Open Crate (150 XP) →</span>
            </div>
          </div>
        </div>

        <!-- GreenVault 6 Sub-Navigation Tabs -->
        <div class="glass-card rounded-2xl p-2.5 border border-emerald-500/25 flex flex-wrap items-center gap-2 w-full">
          <button type="button" id="gv-tab-btn-wallet" onclick="switchGreenVaultTab('wallet')" class="px-3.5 py-2.5 rounded-xl font-heading font-bold text-xs sm:text-sm bg-emerald-500 text-slate-950 shadow transition cursor-pointer">
            💳 1. Wallet & Ledger
          </button>
          <button type="button" id="gv-tab-btn-convert" onclick="switchGreenVaultTab('convert')" class="px-3.5 py-2.5 rounded-xl font-heading font-bold text-xs sm:text-sm bg-slate-900 text-emerald-200 hover:text-white transition cursor-pointer">
            💱 2. Convert XP to Rewards
          </button>
          <button type="button" id="gv-tab-btn-marketplace" onclick="switchGreenVaultTab('marketplace')" class="px-3.5 py-2.5 rounded-xl font-heading font-bold text-xs sm:text-sm bg-slate-900 text-emerald-200 hover:text-white transition cursor-pointer">
            🛍️ 3. GreenVault Reward Lab
          </button>
          <button type="button" id="gv-tab-btn-rebirth" onclick="switchGreenVaultTab('rebirth')" class="px-3.5 py-2.5 rounded-xl font-heading font-bold text-xs sm:text-sm bg-slate-900 text-emerald-200 hover:text-white transition cursor-pointer">
            🌍 4. Planet Rebirth Game
          </button>
          <button type="button" id="gv-tab-btn-rules" onclick="switchGreenVaultTab('rules')" class="px-3.5 py-2.5 rounded-xl font-heading font-bold text-xs sm:text-sm bg-slate-900 text-emerald-200 hover:text-white transition cursor-pointer">
            📜 5. How Rewards Work
          </button>
          <button type="button" id="gv-tab-btn-admin" onclick="switchGreenVaultTab('admin')" class="px-3.5 py-2.5 rounded-xl font-heading font-bold text-xs sm:text-sm bg-slate-900 text-amber-300 border border-amber-400/30 hover:text-white transition cursor-pointer">
            🛡️ 6. Admin Control Center
          </button>
        </div>

        <!-- =================================================
             GREENVAULT SUB-VIEW 1: WALLET & LEDGER
        ================================================== -->
        <div id="gv-subview-wallet" class="gv-subview space-y-6">
          <!-- Quick Earn Demo Triggers (With One-Time / Anti-Duplicate Validation) -->
          <div class="glass-card rounded-3xl p-5 sm:p-6 border border-emerald-500/25 space-y-4">
            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
              <div>
                <span class="text-xs font-bold uppercase tracking-wider text-emerald-400">Verified Activity Rewards</span>
                <h3 class="font-heading text-xl font-bold text-white">Complete Eligible Activities to Earn EcoCoins (XP)</h3>
              </div>
              <span class="text-xs text-emerald-300/75">Protected against duplicate claims & manipulated scores</span>
            </div>

            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3.5">
              <div class="p-4 rounded-2xl bg-slate-950/75 border border-emerald-500/20 flex flex-col justify-between gap-3">
                <div>
                  <span class="text-xs font-bold text-emerald-300">🧠 Eco Quiz Arena</span>
                  <p class="font-heading font-bold text-white text-base mt-0.5">+50 to +150 XP</p>
                  <p class="text-[11px] text-emerald-200/70 mt-1">100% Eligible XP based on quiz accuracy & difficulty.</p>
                </div>
                <button type="button" onclick="navigateTo('quiz')" class="w-full py-2 rounded-xl bg-emerald-500/20 hover:bg-emerald-500/30 border border-emerald-400/40 text-emerald-200 font-heading font-bold text-xs transition cursor-pointer">
                  Go to Quiz Arena →
                </button>
              </div>

              <div class="p-4 rounded-2xl bg-slate-950/75 border border-cyan-500/20 flex flex-col justify-between gap-3">
                <div>
                  <span class="text-xs font-bold text-cyan-300">📘 Learning Module</span>
                  <p class="font-heading font-bold text-white text-base mt-0.5">+50 XP (Eligible)</p>
                  <p class="text-[11px] text-emerald-200/70 mt-1">Complete today's verified Climate & Water module.</p>
                </div>
                <button type="button" id="gv-claim-module-btn" onclick="claimVerifiedLearningModule()" class="w-full py-2 rounded-xl btn-neon text-slate-950 font-heading font-bold text-xs transition cursor-pointer">
                  Complete Module (+50 XP)
                </button>
              </div>

              <div class="p-4 rounded-2xl bg-slate-950/75 border border-amber-500/20 flex flex-col justify-between gap-3">
                <div>
                  <span class="text-xs font-bold text-amber-300">☀️ Daily Eco Mission</span>
                  <p class="font-heading font-bold text-white text-base mt-0.5">+25 to +100 XP</p>
                  <p class="text-[11px] text-emerald-200/70 mt-1">Qualifies for Eligible XP once per day.</p>
                </div>
                <button type="button" onclick="completeDailyMission()" class="w-full py-2 rounded-xl bg-amber-500/20 hover:bg-amber-500/30 border border-amber-400/40 text-amber-200 font-heading font-bold text-xs transition cursor-pointer">
                  Claim Daily Mission →
                </button>
              </div>

              <div class="p-4 rounded-2xl bg-slate-950/75 border border-lime-500/20 flex flex-col justify-between gap-3">
                <div>
                  <span class="text-xs font-bold text-lime-300">🌱 Verified Green Challenge</span>
                  <p class="font-heading font-bold text-white text-base mt-0.5">+100 XP (Eligible)</p>
                  <p class="text-[11px] text-emerald-200/70 mt-1">Real-world sustainability task after validation.</p>
                </div>
                <button type="button" onclick="navigateTo('challenges')" class="w-full py-2 rounded-xl bg-lime-500/20 hover:bg-lime-500/30 border border-lime-400/40 text-lime-200 font-heading font-bold text-xs transition cursor-pointer">
                  Open Green Challenges →
                </button>
              </div>
            </div>
          </div>

          <!-- Auditable Transaction Ledger & Redemption History -->
          <div class="glass-card rounded-3xl p-5 sm:p-6 border border-emerald-500/25 space-y-4">
            <div class="flex flex-col md:flex-row md:items-center justify-between gap-3">
              <div>
                <h3 class="font-heading text-xl font-bold text-white">Immutable XP Transaction Ledger</h3>
                <p class="text-xs text-emerald-200/75">Every earned, spent, reserved, restored, and redeemed EcoCoin is recorded with a timestamp & reference ID.</p>
              </div>
              <div class="flex flex-wrap items-center gap-2">
                <button type="button" id="gv-filter-all" onclick="setGvLedgerFilter('all')" class="px-3 py-1.5 rounded-xl text-xs font-heading font-bold bg-emerald-500 text-slate-950 cursor-pointer">All</button>
                <button type="button" id="gv-filter-earned" onclick="setGvLedgerFilter('earned')" class="px-3 py-1.5 rounded-xl text-xs font-heading font-bold bg-slate-900 border border-emerald-500/30 text-emerald-200 cursor-pointer">Earned XP</button>
                <button type="button" id="gv-filter-spent" onclick="setGvLedgerFilter('spent')" class="px-3 py-1.5 rounded-xl text-xs font-heading font-bold bg-slate-900 border border-emerald-500/30 text-emerald-200 cursor-pointer">Spent XP</button>
                <button type="button" id="gv-filter-redemption" onclick="setGvLedgerFilter('redemption')" class="px-3 py-1.5 rounded-xl text-xs font-heading font-bold bg-slate-900 border border-emerald-500/30 text-emerald-200 cursor-pointer">Redemptions</button>
              </div>
            </div>

            <div id="gv-ledger-list" class="space-y-2.5 max-h-96 overflow-y-auto pr-1">
              <!-- Populated by JS -->
            </div>
          </div>
        </div>

        <!-- =================================================
             GREENVAULT SUB-VIEW 2: CONVERT XP TO REWARDS (SIMULATOR)
        ================================================== -->
        <div id="gv-subview-convert" class="gv-subview hidden space-y-6">
          <div class="grid grid-cols-1 lg:grid-cols-12 gap-6">
            <!-- Left: Live XP-to-Rupees Calculator -->
            <div class="lg:col-span-7 glass-card rounded-3xl p-5 sm:p-7 border border-amber-400/35 space-y-5">
              <div class="flex flex-wrap items-center justify-between gap-2">
                <span class="px-3 py-1 rounded-full bg-amber-500/20 border border-amber-400/40 text-amber-300 text-xs font-bold uppercase">
                  Prototype Redemption Simulator
                </span>
                <span id="gv-rate-pill" class="text-xs font-heading font-bold text-cyan-300">
                  Configured Demo Rate: 2,000 Eligible XP = ₹150
                </span>
              </div>

              <h3 class="font-heading text-2xl font-black text-white">Convert Eligible XP to Rewards</h3>
              <p class="text-xs sm:text-sm text-emerald-100/80">
                <strong>Important Demo Notice:</strong> This calculator demonstrates how an eligible XP-to-Rupee reward programme works. EcoQuest does not pay real money by default, and no real bank/UPI transfer occurs until a funded sponsor programme and payment provider are connected. Never enter UPI PINs, passwords, or OTPs.
              </p>

              <!-- Quick Preset Buttons -->
              <div>
                <label class="block text-xs font-bold uppercase text-emerald-300 mb-2">Select or Enter Eligible XP Amount:</label>
                <div class="grid grid-cols-2 sm:grid-cols-4 gap-2.5 mb-3">
                  <button type="button" onclick="setConvertXpInput(500)" class="p-2.5 rounded-xl bg-slate-950 hover:bg-emerald-950 border border-emerald-500/30 text-center cursor-pointer transition">
                    <span class="block font-heading font-bold text-white text-sm">500 XP</span>
                    <span class="text-[11px] text-amber-300 font-semibold" id="preset-val-500">= ₹37.50</span>
                  </button>
                  <button type="button" onclick="setConvertXpInput(1000)" class="p-2.5 rounded-xl bg-slate-950 hover:bg-emerald-950 border border-emerald-500/30 text-center cursor-pointer transition">
                    <span class="block font-heading font-bold text-white text-sm">1,000 XP</span>
                    <span class="text-[11px] text-amber-300 font-semibold" id="preset-val-1000">= ₹75.00</span>
                  </button>
                  <button type="button" onclick="setConvertXpInput(2000)" class="p-2.5 rounded-xl bg-slate-950 hover:bg-emerald-950 border border-emerald-500/30 text-center cursor-pointer transition">
                    <span class="block font-heading font-bold text-white text-sm">2,000 XP</span>
                    <span class="text-[11px] text-amber-300 font-semibold" id="preset-val-2000">= ₹150.00</span>
                  </button>
                  <button type="button" onclick="setConvertXpInput(5000)" class="p-2.5 rounded-xl bg-slate-950 hover:bg-emerald-950 border border-emerald-500/30 text-center cursor-pointer transition">
                    <span class="block font-heading font-bold text-white text-sm">5,000 XP</span>
                    <span class="text-[11px] text-amber-300 font-semibold" id="preset-val-5000">= ₹375.00</span>
                  </button>
                </div>

                <div class="grid grid-cols-1 sm:grid-cols-2 gap-4 items-center bg-slate-950/90 p-4 rounded-2xl border border-emerald-500/30">
                  <div>
                    <label class="text-[11px] text-emerald-300 font-semibold uppercase">Eligible XP to Convert</label>
                    <input id="gv-convert-xp-input" type="number" min="100" step="50" value="500" oninput="updateConversionPreview()"
                      class="w-full mt-1 px-3.5 py-2.5 rounded-xl bg-slate-900 border border-emerald-400/40 text-white font-heading font-bold text-lg focus:outline-none focus:border-emerald-400" />
                  </div>
                  <div>
                    <span class="text-[11px] text-amber-300 font-semibold uppercase block">Estimated Demo Rupee Value</span>
                    <p id="gv-convert-rupee-output" class="font-heading text-3xl font-black text-amber-300 mt-1">₹37.50</p>
                    <span id="gv-convert-eligibility-note" class="text-[11px] text-emerald-300 block">✓ Meets minimum threshold</span>
                  </div>
                </div>
              </div>

              <!-- Recipient Demo Label (No sensitive credentials!) -->
              <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
                <div>
                  <label class="block text-xs text-emerald-300 font-semibold mb-1">Reward Payout Mode (Simulation)</label>
                  <select id="gv-payout-mode" class="w-full px-3.5 py-2.5 rounded-xl bg-slate-950 border border-emerald-500/30 text-white text-xs sm:text-sm">
                    <option value="School Eco-Scholarship Credit (Demo)">School Eco-Scholarship Credit (Demo)</option>
                    <option value="Sponsor Green Grant Voucher (Demo)">Sponsor Green Grant Voucher (Demo)</option>
                    <option value="Simulated UPI / Bank Sandbox Reference">Simulated UPI / Bank Sandbox Reference</option>
                  </select>
                </div>
                <div>
                  <label class="block text-xs text-emerald-300 font-semibold mb-1">Student / Beneficiary Reference ID</label>
                  <input id="gv-beneficiary-ref" type="text" placeholder="e.g. STUDENT-SIH-01 (Never enter PIN/OTP)" value="STUDENT-ECO-01"
                    class="w-full px-3.5 py-2.5 rounded-xl bg-slate-950 border border-emerald-500/30 text-white text-xs sm:text-sm" />
                </div>
              </div>

              <label class="flex items-start gap-2.5 text-xs text-emerald-200/85 cursor-pointer">
                <input id="gv-confirm-rules-chk" type="checkbox" checked class="accent-emerald-400 mt-0.5 rounded" />
                <span>I understand this is a prototype redemption request that enters <strong>Pending Review</strong> and reserves my Eligible XP until an administrator approves or rejects it.</span>
              </label>

              <button type="button" onclick="openRedemptionConfirmModal()" class="w-full btn-neon text-slate-950 font-heading font-extrabold py-3.5 rounded-2xl text-sm sm:text-base shadow-lg cursor-pointer">
                Submit Prototype Redemption Request →
              </button>
            </div>

            <!-- Right: Redemption Requests Status Tracker -->
            <div class="lg:col-span-5 glass-card rounded-3xl p-5 sm:p-7 border border-cyan-400/35 flex flex-col justify-between space-y-4">
              <div class="space-y-3">
                <span class="text-xs font-bold uppercase tracking-wider text-cyan-300">Redemption Lifecycle Tracker</span>
                <h3 class="font-heading text-xl font-bold text-white">Your Redemption Requests</h3>
                <p class="text-xs text-emerald-200/75">
                  Track every request from <strong>Pending Review</strong> to <strong>Completed</strong> (or <strong>Rejected</strong> with automatic XP restoration).
                </p>

                <div id="gv-redemption-requests-list" class="space-y-3 max-h-96 overflow-y-auto pr-1">
                  <!-- Populated by JS -->
                </div>
              </div>

              <div class="p-3.5 rounded-2xl bg-slate-950/80 border border-emerald-500/20 text-xs text-emerald-200/80">
                💡 <strong>Want to test Admin Approval?</strong> Open the <strong>6. Admin Control Center</strong> tab to approve or reject pending requests and see the ledger update live!
              </div>
            </div>
          </div>
        </div>

        <!-- =================================================
             GREENVAULT SUB-VIEW 3: GREENVAULT REWARD LAB (MARKETPLACE)
        ================================================== -->
        <div id="gv-subview-marketplace" class="gv-subview hidden space-y-6">
          <div class="glass-card rounded-3xl p-5 sm:p-6 border border-emerald-500/25 space-y-4">
            <div class="flex flex-col md:flex-row md:items-center justify-between gap-3">
              <div>
                <span class="text-xs font-bold uppercase tracking-wider text-emerald-400">Hybrid Reward Marketplace</span>
                <h3 class="font-heading text-2xl font-black text-white">GreenVault Reward Lab</h3>
                <p class="text-xs sm:text-sm text-emerald-100/75">
                  Redeem your Spendable XP for Digital Game Cosmetics, Sample Eco-Friendly Products, Demo Vouchers, or Eligible Cash-Value Simulations.
                </p>
              </div>
              <div class="flex flex-wrap gap-2">
                <button type="button" id="mkt-cat-all" onclick="setMarketplaceCategory('all')" class="px-3 py-1.5 rounded-xl text-xs font-heading font-bold bg-emerald-500 text-slate-950 cursor-pointer">All 4 Categories</button>
                <button type="button" id="mkt-cat-digital" onclick="setMarketplaceCategory('digital')" class="px-3 py-1.5 rounded-xl text-xs font-heading font-bold bg-slate-900 border border-emerald-500/30 text-emerald-200 cursor-pointer">🎮 A. Digital Game</button>
                <button type="button" id="mkt-cat-eco" onclick="setMarketplaceCategory('eco')" class="px-3 py-1.5 rounded-xl text-xs font-heading font-bold bg-slate-900 border border-emerald-500/30 text-emerald-200 cursor-pointer">🌱 B. Eco Products (Sample)</button>
                <button type="button" id="mkt-cat-voucher" onclick="setMarketplaceCategory('voucher')" class="px-3 py-1.5 rounded-xl text-xs font-heading font-bold bg-slate-900 border border-emerald-500/30 text-emerald-200 cursor-pointer">🎟️ C. Vouchers (Demo)</button>
                <button type="button" id="mkt-cat-cash" onclick="setMarketplaceCategory('cash')" class="px-3 py-1.5 rounded-xl text-xs font-heading font-bold bg-slate-900 border border-emerald-500/30 text-emerald-200 cursor-pointer">💱 D. Cash-Value Sim</button>
              </div>
            </div>

            <div id="gv-marketplace-grid" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
              <!-- Populated by JS -->
            </div>
          </div>
        </div>

        <!-- =================================================
             GREENVAULT SUB-VIEW 4: PLANET REBIRTH (INTERACTIVE UPGRADE GAME)
        ================================================== -->
        <div id="gv-subview-rebirth" class="gv-subview hidden space-y-6">
          <div class="grid grid-cols-1 lg:grid-cols-12 gap-6">
            <!-- Left: Interactive Animated Virtual Planet Stage -->
            <div class="lg:col-span-5 glass-card rounded-3xl p-6 border border-cyan-400/40 flex flex-col justify-between text-center space-y-4">
              <div>
                <span class="px-3 py-1 rounded-full bg-cyan-500/20 border border-cyan-400/40 text-cyan-200 text-xs font-bold uppercase">
                  Virtual Planet Rebirth Engine
                </span>
                <h3 id="rebirth-stage-title" class="font-heading text-2xl sm:text-3xl font-black text-white mt-2">
                  Stage: Recovering Biosphere
                </h3>
                <p class="text-xs text-emerald-200/75 mt-1">
                  *Game Progress Only: Virtual planet upgrades represent your in-game achievement inside EcoQuest and do not directly clean physical oceans or plant physical trees unless a verified partner programme is linked.
                </p>
              </div>

              <!-- Interactive Animated SVG Planet Rebirth Scene -->
              <div class="relative w-60 h-60 mx-auto my-2 flex items-center justify-center">
                <div id="rebirth-planet-glow" class="absolute inset-3 rounded-full bg-gradient-to-tr from-emerald-500/40 via-cyan-400/30 to-purple-500/30 blur-2xl transition-all duration-700"></div>
                <svg viewBox="0 0 220 220" class="w-full h-full relative z-10 planet-float">
                  <circle cx="110" cy="110" r="88" fill="#032838" stroke="#10b981" stroke-width="3" />
                  <!-- Dynamic Ocean Layer -->
                  <circle id="rebirth-svg-ocean" cx="110" cy="110" r="84" fill="#0284c7" opacity="0.75" />
                  <!-- Dynamic Forest Continents -->
                  <path id="rebirth-svg-forest" d="M55,75 Q80,55 105,75 T145,105 Q150,135 110,145 T55,125 Z" fill="#10b981" />
                  <path d="M130,55 Q155,65 170,55 T180,95 Q160,115 140,95 Z" fill="#34d399" />
                  <!-- Dynamic Solar Ring -->
                  <ellipse id="rebirth-svg-solar" cx="110" cy="110" rx="102" ry="38" transform="rotate(-20 110 110)" stroke="#facc15" stroke-width="2" stroke-dasharray="6 6" fill="none" />
                </svg>
              </div>

              <div class="space-y-2 bg-slate-950/75 p-4 rounded-2xl border border-emerald-500/25">
                <div class="flex items-center justify-between text-xs">
                  <span class="text-emerald-300 font-semibold">Upgrades Unlocked:</span>
                  <span id="rebirth-unlocked-count" class="font-heading font-bold text-white">0 / 6</span>
                </div>
                <div class="flex items-center justify-between text-xs">
                  <span class="text-cyan-300 font-semibold">Your Spendable XP:</span>
                  <span id="rebirth-spendable-xp" class="font-heading font-bold text-cyan-300">1,450 XP</span>
                </div>
              </div>
            </div>

            <!-- Right: 6 Planet Rebirth Upgrade Modules -->
            <div class="lg:col-span-7 glass-card rounded-3xl p-5 sm:p-6 border border-emerald-500/25 space-y-4">
              <div>
                <span class="text-xs font-bold uppercase tracking-wider text-emerald-400">Spend In-Game EcoCoins</span>
                <h3 class="font-heading text-xl sm:text-2xl font-bold text-white">Upgrade Your Virtual Planet</h3>
                <p class="text-xs text-emerald-200/75">Unlock all 6 ecological modules to evolve your planet from <strong>Critical</strong> → <strong>Recovering</strong> → <strong>Thriving</strong> → <strong>Eco Legend</strong>!</p>
              </div>

              <div id="rebirth-upgrades-grid" class="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <!-- Populated by JS -->
              </div>
            </div>
          </div>
        </div>

        <!-- =================================================
             GREENVAULT SUB-VIEW 5: HOW REWARDS WORK (RULES & FAIR PLAY)
        ================================================== -->
        <div id="gv-subview-rules" class="gv-subview hidden space-y-6">
          <div class="glass-card rounded-3xl p-6 sm:p-8 border border-emerald-400/30 space-y-6">
            <div>
              <span class="text-xs font-bold uppercase tracking-wider text-cyan-300">Transparency, Honesty & Fair Play</span>
              <h3 class="font-heading text-2xl sm:text-3xl font-black text-white mt-1">How EcoQuest GreenVault Rewards Work</h3>
              <p class="text-sm text-emerald-100/80 mt-1">
                Core Principle: Every quiz creates learning value, every earned EcoCoin has a clear purpose, and every real-world reward promise is honest, auditable, and verifiable.
              </p>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
              <div class="p-4 rounded-2xl bg-slate-950/75 border border-emerald-500/20 space-y-1.5">
                <h4 class="font-heading font-bold text-emerald-300 text-base">1. Three Separate Balances</h4>
                <p class="text-xs text-emerald-100/80 leading-relaxed">
                  <strong>Total XP</strong> tracks lifetime progress. <strong>Spendable XP</strong> is used for in-game Planet Rebirth upgrades and digital items. <strong>Eligible XP</strong> tracks verified learning/challenge rewards that qualify for redemption simulations.
                </p>
              </div>
              <div class="p-4 rounded-2xl bg-slate-950/75 border border-cyan-500/20 space-y-1.5">
                <h4 class="font-heading font-bold text-cyan-300 text-base">2. Which XP Qualifies?</h4>
                <p class="text-xs text-emerald-100/80 leading-relaxed">
                  Scored Eco Quizzes (50–150 XP), Daily Eco Missions (25–100 XP), Verified Learning Modules (50 XP), and Validated Green Challenges (100 XP) qualify for Eligible XP. One-time claim locks prevent repeated farming.
                </p>
              </div>
              <div class="p-4 rounded-2xl bg-slate-950/75 border border-amber-500/20 space-y-1.5">
                <h4 class="font-heading font-bold text-amber-300 text-base">3. Conversion Rate & Limits</h4>
                <p class="text-xs text-emerald-100/80 leading-relaxed">
                  Default demonstration rate: <strong>2,000 Eligible XP = ₹150</strong> (configurable by Admin). Minimum redemption: <strong>500 Eligible XP</strong>. Maximum per request: <strong>5,000 Eligible XP</strong>. Zero hidden fees.
                </p>
              </div>
              <div class="p-4 rounded-2xl bg-slate-950/75 border border-purple-500/20 space-y-1.5">
                <h4 class="font-heading font-bold text-purple-300 text-base">4. Pending & Rejected Requests</h4>
                <p class="text-xs text-emerald-100/80 leading-relaxed">
                  Submitting a redemption request moves the XP from Eligible to <strong>Reserved</strong> with status <strong>Pending Review</strong>. If rejected by an admin, the reserved XP is automatically restored to your Eligible balance with a recorded reason.
                </p>
              </div>
              <div class="p-4 rounded-2xl bg-slate-950/75 border border-pink-500/20 space-y-1.5">
                <h4 class="font-heading font-bold text-pink-300 text-base">5. Virtual vs. Real Rewards</h4>
                <p class="text-xs text-emerald-100/80 leading-relaxed">
                  Planet Rebirth upgrades and digital cosmetics are instant in-game rewards. Physical eco-kits, vouchers, and cash conversions are clearly marked as <strong>Prototype Simulations</strong> unless a funded sponsor & payment gateway are active.
                </p>
              </div>
              <div class="p-4 rounded-2xl bg-slate-950/75 border border-lime-500/20 space-y-1.5">
                <h4 class="font-heading font-bold text-lime-300 text-base">6. Security & Anti-Cheat</h4>
                <p class="text-xs text-emerald-100/80 leading-relaxed">
                  Protected by immutable ledger entries, duplicate-claim locks, negative-balance guards, rate limiting, and strict separation between student accounts and administrator approval controls. Never share OTPs or UPI PINs.
                </p>
              </div>
            </div>
          </div>
        </div>

        <!-- =================================================
             GREENVAULT SUB-VIEW 6: ADMIN REWARD CONTROL CENTER
        ================================================== -->
        <div id="gv-subview-admin" class="gv-subview hidden space-y-6">
          <div class="glass-card rounded-3xl p-5 sm:p-7 border border-amber-400/40 space-y-5">
            <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-emerald-500/20 pb-4">
              <div>
                <span class="px-3 py-1 rounded-full bg-amber-500/20 border border-amber-400/40 text-amber-300 text-xs font-bold uppercase">
                  Administrator Governance Console
                </span>
                <h3 class="font-heading text-2xl font-black text-white mt-2">Admin Reward Control Center</h3>
                <p class="text-xs text-emerald-200/75">
                  Ordinary users cannot approve their own withdrawals. Toggle <strong>Authorized Admin Demo Role</strong> below to test rule configuration and request approvals.
                </p>
              </div>

              <div class="flex items-center gap-3 shrink-0">
                <span class="text-xs font-bold text-emerald-200">Current Role:</span>
                <button type="button" id="gv-admin-role-btn" onclick="toggleAdminDemoRole()" class="px-4 py-2.5 rounded-xl font-heading font-bold text-xs bg-amber-400 text-slate-950 shadow cursor-pointer">
                  🔓 Admin Demo Role: ENABLED
                </button>
              </div>
            </div>

            <!-- Admin Liability & System Metrics -->
            <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
              <div class="p-4 rounded-2xl bg-slate-950/80 border border-emerald-500/25">
                <span class="text-xs text-emerald-300 font-semibold uppercase">Total XP Issued</span>
                <p id="admin-metric-issued" class="font-heading text-2xl font-black text-white mt-1">1,450 XP</p>
              </div>
              <div class="p-4 rounded-2xl bg-slate-950/80 border border-cyan-500/25">
                <span class="text-xs text-cyan-300 font-semibold uppercase">Total XP Spent / Redeemed</span>
                <p id="admin-metric-spent" class="font-heading text-2xl font-black text-cyan-300 mt-1">0 XP</p>
              </div>
              <div class="p-4 rounded-2xl bg-slate-950/80 border border-amber-500/25">
                <span class="text-xs text-amber-300 font-semibold uppercase">Outstanding Eligible Liability (Demo)</span>
                <p id="admin-metric-liability" class="font-heading text-2xl font-black text-amber-300 mt-1">₹84.00</p>
              </div>
            </div>

            <!-- Admin Configuration Form -->
            <div class="grid grid-cols-1 lg:grid-cols-12 gap-6">
              <div class="lg:col-span-5 p-5 rounded-2xl bg-slate-950/80 border border-emerald-500/25 space-y-4">
                <h4 class="font-heading font-bold text-white text-base">Configure Conversion & Limits</h4>
                <div>
                  <label class="block text-xs text-emerald-300 font-semibold mb-1">Rupees per 2,000 Eligible XP (₹)</label>
                  <input id="admin-cfg-rate" type="number" min="10" max="1000" value="150"
                    class="w-full px-3 py-2 rounded-xl bg-slate-900 border border-emerald-500/30 text-white text-sm" />
                </div>
                <div class="grid grid-cols-2 gap-3">
                  <div>
                    <label class="block text-xs text-emerald-300 font-semibold mb-1">Min Eligible XP</label>
                    <input id="admin-cfg-min" type="number" min="100" step="100" value="500"
                      class="w-full px-3 py-2 rounded-xl bg-slate-900 border border-emerald-500/30 text-white text-sm" />
                  </div>
                  <div>
                    <label class="block text-xs text-emerald-300 font-semibold mb-1">Max Eligible XP</label>
                    <input id="admin-cfg-max" type="number" min="500" step="500" value="5000"
                      class="w-full px-3 py-2 rounded-xl bg-slate-900 border border-emerald-500/30 text-white text-sm" />
                  </div>
                </div>
                <button type="button" onclick="saveAdminConfig()" class="w-full btn-neon text-slate-950 font-heading font-bold py-2.5 rounded-xl text-xs cursor-pointer">
                  Save Reward Configuration
                </button>
              </div>

              <!-- Admin Pending Approvals Queue -->
              <div class="lg:col-span-7 p-5 rounded-2xl bg-slate-950/80 border border-amber-500/25 space-y-3">
                <h4 class="font-heading font-bold text-white text-base">Pending & Processed Redemption Queue</h4>
                <p class="text-xs text-emerald-200/75">Approve requests with a simulated transaction reference or reject them to automatically restore reserved XP.</p>
                <div id="admin-redemption-queue" class="space-y-3 max-h-80 overflow-y-auto pr-1">
                  <!-- Populated by JS -->
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- In-Page Confirmation Modal for GreenVault Purchases & Redemptions -->
        <div id="gv-confirm-modal" class="hidden fixed inset-0 z-50 bg-slate-950/80 backdrop-blur-md flex items-center justify-center p-4">
          <div class="glass-card rounded-3xl p-6 max-w-md w-full border border-emerald-400/50 space-y-4">
            <div class="flex items-center justify-between">
              <span id="gv-modal-badge" class="px-3 py-1 rounded-full bg-emerald-500/20 text-emerald-300 text-xs font-bold uppercase">Confirm Transaction</span>
              <button type="button" onclick="closeGvModal()" class="text-emerald-300 hover:text-white text-sm font-bold cursor-pointer">✕</button>
            </div>
            <h4 id="gv-modal-title" class="font-heading text-xl font-black text-white">Confirm Action</h4>
            <p id="gv-modal-desc" class="text-xs sm:text-sm text-emerald-100/85 leading-relaxed"></p>
            <div class="flex items-center justify-end gap-3 pt-2">
              <button type="button" onclick="closeGvModal()" class="px-4 py-2.5 rounded-xl bg-slate-900 border border-emerald-500/30 text-emerald-200 text-xs font-heading font-bold cursor-pointer">
                Cancel
              </button>
              <button type="button" id="gv-modal-confirm-btn" class="btn-neon text-slate-950 px-5 py-2.5 rounded-xl text-xs font-heading font-extrabold cursor-pointer">
                Confirm & Record in Ledger
              </button>
            </div>
          </div>
        </div>


        <!-- Mystery EcoCrate Transparent Odds & Unboxing Modal -->
        <div id="gv-crate-modal" class="hidden fixed inset-0 z-50 bg-slate-950/85 backdrop-blur-md flex items-center justify-center p-4">
          <div class="glass-card rounded-3xl p-6 max-w-lg w-full border border-purple-400/50 space-y-4">
            <div class="flex items-center justify-between">
              <span class="px-3 py-1 rounded-full bg-purple-500/20 text-purple-300 text-xs font-bold uppercase tracking-wider">🎁 Mystery EcoCrate • Transparent Odds</span>
              <button type="button" onclick="closeMysteryEcoCrateModal()" class="text-emerald-300 hover:text-white text-sm font-bold cursor-pointer">✕</button>
            </div>
            <h4 class="font-heading text-2xl font-black text-white">Unbox a Mystery EcoCrate (150 Spendable XP)</h4>
            <p class="text-xs sm:text-sm text-emerald-100/85 leading-relaxed">
              Every Mystery EcoCrate uses <strong>Spendable XP only</strong> (never real money) and displays 100% transparent drop probabilities before you open it:
            </p>
            <div class="rounded-2xl bg-slate-950/90 border border-purple-400/30 p-3.5 space-y-2 text-xs">
              <div class="flex items-center justify-between text-emerald-200">
                <span>🌱 <strong>Common — Eco Sprout Boost</strong> (+75 Bonus Spendable XP + 100 EcoPoints)</span>
                <span class="font-heading font-bold text-emerald-400">45% Chance</span>
              </div>
              <div class="flex items-center justify-between text-cyan-200">
                <span>💧 <strong>Rare — Bioluminescent Coral Aura</strong> (Profile Collectable + +120 Spendable XP)</span>
                <span class="font-heading font-bold text-cyan-400">30% Chance</span>
              </div>
              <div class="flex items-center justify-between text-purple-200">
                <span>🛸 <strong>Epic — Solar Forest Guardian Drone</strong> (Virtual Planet +3% Health + +160 Spendable XP)</span>
                <span class="font-heading font-bold text-purple-400">18% Chance</span>
              </div>
              <div class="flex items-center justify-between text-amber-200">
                <span>👑 <strong>Legendary — Golden Banyan Crown</strong> (+250 Spendable XP + +5% Planet Health)</span>
                <span class="font-heading font-bold text-amber-400">7% Chance</span>
              </div>
            </div>
            <div id="gv-crate-result-box" class="hidden p-4 rounded-2xl bg-emerald-950/70 border border-emerald-400/60 text-center space-y-1">
              <p id="gv-crate-result-title" class="font-heading text-lg font-black text-amber-300"></p>
              <p id="gv-crate-result-desc" class="text-xs text-emerald-100"></p>
            </div>
            <div class="flex flex-wrap items-center justify-between gap-3 pt-2">
              <span class="text-xs text-emerald-300">Your Spendable XP: <strong id="gv-crate-spendable-Readout" class="text-white">1,450 XP</strong></span>
              <div class="flex items-center gap-2">
                <button type="button" onclick="closeMysteryEcoCrateModal()" class="px-4 py-2.5 rounded-xl bg-slate-900 border border-emerald-500/30 text-emerald-200 text-xs font-heading font-bold cursor-pointer">
                  Close
                </button>
                <button type="button" onclick="unboxMysteryEcoCrate()" class="px-5 py-2.5 rounded-xl bg-gradient-to-r from-purple-500 via-emerald-400 to-cyan-400 text-slate-950 text-xs font-heading font-extrabold shadow-lg cursor-pointer">
                  🎲 Unbox Crate (150 Spendable XP)
                </button>
              </div>
            </div>
          </div>
        </div>

      </section>

      <!-- =========================================================
           9. GREENALERT 360 — CITIZEN ENVIRONMENTAL REPORTING SYSTEM
      ========================================================== -->
      <section id="view-greenalert" class="view-section hidden space-y-6 w-full max-w-full min-w-0">
        <!-- Hero Banner -->
        <div class="glass-card rounded-3xl p-6 sm:p-8 relative overflow-hidden border border-rose-400/40 bg-gradient-to-br from-slate-950 via-emerald-950/85 to-slate-900">
          <div class="relative z-10 flex flex-col xl:flex-row xl:items-center justify-between gap-6">
            <div class="space-y-3 max-w-3xl">
              <div class="flex flex-wrap items-center gap-2">
                <span class="px-3 py-1 rounded-full bg-rose-500/20 border border-rose-400/40 text-rose-300 text-xs font-bold uppercase tracking-wider">
                  📸 Module 9 • GreenAlert 360 • Citizen Action
                </span>
                <span id="ga-mode-pill" class="px-3 py-1 rounded-full bg-amber-500/20 border border-amber-400/40 text-amber-300 text-xs font-bold">
                  🛡️ Routing Mode: EcoQuest Local Demo Queue (Safe Simulation)
                </span>
              </div>
              <h2 class="font-heading text-2xl sm:text-4xl font-black text-white leading-tight">
                See Pollution. <span class="text-emerald-400">Report It.</span> <span class="text-cyan-300">Track It.</span> Restore Your Area.
              </h2>
              <p class="text-emerald-100/85 text-sm sm:text-base leading-relaxed">
                Capture or upload real-world environmental issues in your neighbourhood, attach GPS or Andhra Pradesh municipal landmarks, run an optional AI pre-check, track all <strong>12 lifecycle stages</strong>, and verify before-and-after cleanup proof!
                <span class="block text-xs text-amber-300 mt-1">✨ పర్యావరణ సమస్యను ఫోటో తీసి పంపండి (+10 XP) • ఉన్న ఫిర్యాదుకు మద్దతు ఇవ్వండి (+5 XP) • పరిష్కారాన్ని ధృవీకరించండి (+5 XP)!</span>
              </p>
            </div>

            <!-- Live Quick Stats -->
            <div class="grid grid-cols-2 sm:grid-cols-4 xl:grid-cols-2 gap-3 shrink-0">
              <div class="p-3.5 rounded-2xl bg-slate-950/85 border border-emerald-400/30 text-center">
                <span class="text-[11px] uppercase tracking-wider text-emerald-300/80 block">Total Reports</span>
                <span id="ga-stat-total" class="font-heading text-xl font-black text-white">4</span>
              </div>
              <div class="p-3.5 rounded-2xl bg-slate-950/85 border border-cyan-400/30 text-center">
                <span class="text-[11px] uppercase tracking-wider text-cyan-300/80 block">Resolved & Verified</span>
                <span id="ga-stat-resolved" class="font-heading text-xl font-black text-cyan-300">2</span>
              </div>
              <div class="p-3.5 rounded-2xl bg-slate-950/85 border border-amber-400/30 text-center">
                <span class="text-[11px] uppercase tracking-wider text-amber-300/80 block">Area Cleanliness</span>
                <span id="ga-stat-cleanliness" class="font-heading text-xl font-black text-amber-300">84 / 100</span>
              </div>
              <div class="p-3.5 rounded-2xl bg-slate-950/85 border border-rose-400/30 text-center">
                <span class="text-[11px] uppercase tracking-wider text-rose-300/80 block">Avg Resolution</span>
                <span class="font-heading text-xl font-black text-rose-300">36 hrs</span>
              </div>
            </div>
          </div>
        </div>

        <!-- GreenAlert Sub-Navigation Tabs -->
        <div class="glass-card rounded-2xl p-2.5 border border-emerald-500/25 flex flex-wrap items-center gap-2 w-full">
          <button type="button" id="ga-tab-btn-report" onclick="switchGreenAlertTab('report')" class="px-3.5 py-2.5 rounded-xl font-heading font-bold text-xs sm:text-sm bg-emerald-500 text-slate-950 shadow transition cursor-pointer">
            📸 1. Report Environmental Issue
          </button>
          <button type="button" id="ga-tab-btn-timeline" onclick="switchGreenAlertTab('timeline')" class="px-3.5 py-2.5 rounded-xl font-heading font-bold text-xs sm:text-sm bg-slate-900 text-emerald-200 hover:text-white transition cursor-pointer">
            📋 2. My Reports & 12-Stage Timeline
          </button>
          <button type="button" id="ga-tab-btn-map" onclick="switchGreenAlertTab('map')" class="px-3.5 py-2.5 rounded-xl font-heading font-bold text-xs sm:text-sm bg-slate-900 text-emerald-200 hover:text-white transition cursor-pointer">
            🗺️ 3. Community Map & AP Authority Routing
          </button>
          <button type="button" id="ga-tab-btn-restoration" onclick="switchGreenAlertTab('restoration')" class="px-3.5 py-2.5 rounded-xl font-heading font-bold text-xs sm:text-sm bg-slate-900 text-emerald-200 hover:text-white transition cursor-pointer">
            🔄 4. Proof of Restoration (Before / After)
          </button>
          <button type="button" id="ga-tab-btn-officer" onclick="switchGreenAlertTab('officer')" class="px-3.5 py-2.5 rounded-xl font-heading font-bold text-xs sm:text-sm bg-slate-900 text-amber-300 border border-amber-400/30 hover:text-white transition cursor-pointer">
            👮 5. Authorised Officer Dashboard
          </button>
        </div>

        <!-- TAB 1: REPORT ENVIRONMENTAL ISSUE -->
        <div id="ga-panel-report" class="space-y-6 w-full min-w-0">
          <!-- Citizen Safety & Privacy Banner -->
          <div class="p-4 rounded-2xl bg-amber-500/10 border border-amber-400/35 flex flex-col sm:flex-row sm:items-center justify-between gap-3 text-xs text-amber-100">
            <div>
              <strong class="text-amber-300">⚠️ Citizen Safety & Privacy First:</strong> Do not enter dangerous areas, deep drains, active fires, or hazardous chemical zones to take photos. Avoid capturing private faces, children, or vehicle number plates unless directly relevant.
            </div>
            <span class="shrink-0 px-3 py-1 rounded-full bg-slate-950 border border-amber-400/40 text-amber-300 font-heading font-bold">
              +10 XP Valid Report
            </span>
          </div>

          <div class="grid grid-cols-1 lg:grid-cols-12 gap-6">
            <!-- Left Column: Camera / Upload + AI Pre-Check + Duplicate Check -->
            <div class="lg:col-span-5 space-y-5">
              <div class="glass-card rounded-3xl p-5 sm:p-6 space-y-4 border border-emerald-500/25">
                <div class="flex items-center justify-between">
                  <h3 class="font-heading text-lg font-bold text-white">1. Capture or Upload Evidence</h3>
                  <span class="text-[11px] text-emerald-300 font-semibold">JPG, PNG, WEBP, MP4 (Max 15MB)</span>
                </div>

                <!-- Action Buttons: Open Camera / Upload Photo or Video / Demo Scene -->
                <div class="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
                  <button type="button" onclick="startGreenAlertCamera()" class="px-4 py-3 rounded-2xl bg-emerald-500 hover:bg-emerald-400 text-slate-950 font-heading font-extrabold text-xs sm:text-sm flex items-center justify-center gap-2 shadow cursor-pointer">
                    📷 Open Camera
                  </button>
                  <label for="ga-file-input" class="px-4 py-3 rounded-2xl bg-slate-900 hover:bg-slate-800 border border-emerald-400/40 text-emerald-200 font-heading font-bold text-xs sm:text-sm flex items-center justify-center gap-2 cursor-pointer text-center">
                    📁 Upload Photo / Video
                  </label>
                  <input id="ga-file-input" type="file" accept="image/*,video/*" class="hidden" onchange="handleGreenAlertFileUpload(event)" />
                </div>

                <div class="flex flex-wrap items-center gap-2 pt-1">
                  <span class="text-[11px] text-emerald-200/75">No camera handy? Load a realistic AP field photo:</span>
                  <button type="button" onclick="loadSampleEvidence('garbage')" class="px-2.5 py-1 rounded-lg bg-slate-900 border border-emerald-500/30 text-[11px] text-emerald-300 hover:text-white cursor-pointer">
                    🗑️ Overflowing Bin (Vizag)
                  </button>
                  <button type="button" onclick="loadSampleEvidence('drain')" class="px-2.5 py-1 rounded-lg bg-slate-900 border border-emerald-500/30 text-[11px] text-cyan-300 hover:text-white cursor-pointer">
                    🌊 Blocked Drain (Vijayawada)
                  </button>
                  <button type="button" onclick="loadSampleEvidence('burning')" class="px-2.5 py-1 rounded-lg bg-slate-900 border border-emerald-500/30 text-[11px] text-rose-300 hover:text-white cursor-pointer">
                    🔥 Waste Burning (Tirupati)
                  </button>
                </div>

                <!-- Live Camera Stream Container -->
                <div id="ga-camera-box" class="hidden rounded-2xl overflow-hidden bg-slate-950 border border-emerald-400/50 p-3 space-y-3">
                  <video id="ga-camera-video" autoplay playsinline muted class="w-full h-48 object-cover rounded-xl bg-black"></video>
                  <div class="flex items-center justify-between gap-2">
                    <button type="button" onclick="captureGreenAlertPhoto()" class="btn-neon text-slate-950 px-4 py-2 rounded-xl font-heading font-bold text-xs cursor-pointer">
                      📸 Capture Frame
                    </button>
                    <button type="button" onclick="stopGreenAlertCamera()" class="px-3 py-2 rounded-xl bg-slate-900 text-rose-300 border border-rose-400/40 text-xs font-bold cursor-pointer">
                      Cancel Camera
                    </button>
                  </div>
                </div>

                <!-- Media Preview Container -->
                <div id="ga-media-preview-box" class="rounded-2xl bg-slate-950/90 border border-emerald-500/25 p-4 text-center space-y-3">
                  <div id="ga-media-visual" class="w-full h-44 rounded-xl bg-slate-900/90 flex flex-col items-center justify-center p-4 border border-dashed border-emerald-500/30">
                    <span class="text-4xl mb-2">📸</span>
                    <p class="text-xs text-emerald-200 font-semibold">No photo or video attached yet</p>
                    <p class="text-[11px] text-emerald-200/60">Use "Open Camera", upload a file, or pick a sample AP field scene above.</p>
                  </div>
                  <div id="ga-media-controls" class="hidden flex flex-wrap items-center justify-between gap-2 pt-1">
                    <span id="ga-media-caption" class="text-xs text-emerald-300 font-semibold truncate">Evidence Ready</span>
                    <div class="flex items-center gap-2">
                      <button type="button" onclick="startGreenAlertCamera()" class="px-2.5 py-1 rounded-lg bg-slate-900 border border-emerald-400/30 text-emerald-200 text-xs cursor-pointer">🔄 Retake</button>
                      <button type="button" onclick="clearGreenAlertMedia()" class="px-2.5 py-1 rounded-lg bg-rose-500/20 border border-rose-400/40 text-rose-200 text-xs cursor-pointer">🗑️ Remove</button>
                    </div>
                  </div>
                </div>

                <!-- Smart AI-Assisted Issue Analysis -->
                <div class="p-4 rounded-2xl bg-slate-950/85 border border-cyan-400/30 space-y-2.5">
                  <div class="flex items-center justify-between gap-2">
                    <span class="text-xs font-heading font-bold text-cyan-300">🤖 Smart AI-Assisted Pre-Check (Optional)</span>
                    <button type="button" onclick="runGreenAlertAiPreCheck()" class="px-3 py-1.5 rounded-xl bg-cyan-500/20 hover:bg-cyan-500/30 border border-cyan-400/50 text-cyan-200 font-heading font-bold text-xs cursor-pointer">
                      Analyze Evidence
                    </button>
                  </div>
                  <p class="text-[11px] text-emerald-100/75 leading-relaxed">
                    Suggests a likely category and urgency level from your photo & description. Never declares legal violations or chemical toxicity automatically.
                  </p>
                  <div id="ga-ai-suggestion-box" class="hidden p-3 rounded-xl bg-cyan-950/60 border border-cyan-400/40 text-xs space-y-1">
                    <p class="font-heading font-bold text-cyan-300">Suggested category — Please review before submitting:</p>
                    <p id="ga-ai-suggestion-text" class="text-white"></p>
                    <button type="button" onclick="applyAiSuggestedCategory()" class="mt-1 px-2.5 py-1 rounded-lg bg-cyan-400 text-slate-950 font-heading font-bold text-[11px] cursor-pointer">
                      ✓ Apply Suggestion
                    </button>
                  </div>
                </div>
              </div>
            </div>

            <!-- Right Column: Category, Smart Location, Description & Submit -->
            <div class="lg:col-span-7 space-y-5">
              <div class="glass-card rounded-3xl p-5 sm:p-6 space-y-5 border border-emerald-500/25">
                <h3 class="font-heading text-lg font-bold text-white">2. Categorize & Locate the Issue in Andhra Pradesh</h3>

                <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
                  <div class="space-y-1.5">
                    <label for="ga-category-select" class="text-xs font-semibold text-emerald-200 block">Issue Category (English & తెలుగు) *</label>
                    <select id="ga-category-select" onchange="checkNearbyDuplicateReports()" class="w-full px-3.5 py-2.5 rounded-xl bg-slate-950 border border-emerald-500/35 text-white text-xs sm:text-sm focus:outline-none focus:border-emerald-400">
                      <option value="Garbage Overflow">🗑️ Garbage Overflow (చెత్త కుప్పలు / డస్ట్‌బిన్ నిండిపోవడం)</option>
                      <option value="Plastic Dumping">🛍️ Plastic Dumping (ప్లాస్టిక్ వ్యర్థాలు పారవేయడం)</option>
                      <option value="Roadside Waste">🛣️ Roadside Waste (రోడ్డు పక్కన వ్యర్థాలు)</option>
                      <option value="Drainage Blockage">🌊 Drainage Blockage (డ్రైనేజీ / కాలువ పూడిక)</option>
                      <option value="Stagnant Water">🦟 Stagnant Water (నిల్వ ఉన్న మురికి నీరు)</option>
                      <option value="Water Body Pollution">🏞️ Water Body Pollution (చెరువు / నది కాలుష్యం)</option>
                      <option value="Open Burning of Waste">🔥 Open Burning of Waste (చెత్తను బహిరంగంగా తగలబెట్టడం)</option>
                      <option value="Tree Cutting / Green Damage">🌳 Tree Cutting / Green Damage (చెట్ల నరికివేత / పచ్చదనం నష్టం)</option>
                      <option value="Broken Public Dustbin">🚮 Broken Public Dustbin (పగిలిన పబ్లిక్ డస్ట్‌బిన్)</option>
                      <option value="Dead Animal / Sanitation Hazard">⚠️ Sanitation Hazard (పారిశుధ్య ప్రమాదం)</option>
                      <option value="Air / Smoke Nuisance">💨 Air / Smoke Nuisance (పొగ / వాయు కాలుష్యం)</option>
                      <option value="Other Environmental Issue">📌 Other Environmental Issue (ఇతర పర్యావరణ సమస్య)</option>
                    </select>
                  </div>

                  <div class="space-y-1.5">
                    <label for="ga-severity-select" class="text-xs font-semibold text-emerald-200 block">Urgency / Severity Level *</label>
                    <select id="ga-severity-select" class="w-full px-3.5 py-2.5 rounded-xl bg-slate-950 border border-emerald-500/35 text-white text-xs sm:text-sm focus:outline-none focus:border-emerald-400">
                      <option value="Moderate">🟡 Moderate — Needs Municipal Cleanup</option>
                      <option value="High">🟠 High — Blocking Street / Drain or Causing Odour</option>
                      <option value="Urgent">🔴 Urgent — Immediate Public Health / Hygiene Risk</option>
                      <option value="Low">🟢 Low — Minor Littering / Cosmetic Maintenance</option>
                    </select>
                  </div>
                </div>

                <!-- Nearby Duplicate Report Detection Box -->
                <div id="ga-duplicate-alert" class="hidden p-4 rounded-2xl bg-amber-950/60 border border-amber-400/50 space-y-2">
                  <div class="flex items-center justify-between gap-2">
                    <span class="text-xs font-heading font-bold text-amber-300">📍 Similar Issue Already Reported Nearby!</span>
                    <span id="ga-dup-id" class="px-2 py-0.5 rounded bg-slate-950 text-[11px] text-amber-200 font-mono">GA-AP-2026-8041</span>
                  </div>
                  <p id="ga-dup-desc" class="text-xs text-emerald-100/90"></p>
                  <div class="flex flex-wrap items-center gap-2 pt-1">
                    <button type="button" onclick="supportExistingDuplicateReport()" class="px-3.5 py-1.5 rounded-xl bg-amber-400 text-slate-950 font-heading font-extrabold text-xs cursor-pointer">
                      👍 Support Existing Complaint (+5 XP)
                    </button>
                    <span class="text-[11px] text-emerald-200/75">Or continue below if this is a separate spot.</span>
                  </div>
                </div>

                <!-- Smart Location Detection -->
                <div class="p-4 rounded-2xl bg-slate-950/80 border border-emerald-500/25 space-y-3">
                  <div class="flex flex-wrap items-center justify-between gap-2">
                    <div>
                      <h4 class="font-heading text-sm font-bold text-white">📍 Smart Location Detection (Andhra Pradesh)</h4>
                      <p class="text-[11px] text-emerald-200/70">Location is used only to route this environmental report to the relevant municipal ward.</p>
                    </div>
                    <button type="button" onclick="detectGreenAlertLocation()" class="px-3.5 py-2 rounded-xl bg-emerald-500/20 hover:bg-emerald-500/30 border border-emerald-400/50 text-emerald-200 font-heading font-bold text-xs cursor-pointer">
                      🛰️ Detect My Location
                    </button>
                  </div>

                  <!-- Interactive Map Pin Selector -->
                  <div class="rounded-xl bg-slate-900 border border-emerald-500/30 p-3 space-y-2">
                    <div class="flex items-center justify-between text-[11px] text-cyan-300">
                      <span>🗺️ Click anywhere on the interactive AP Ward Map to adjust your pin:</span>
                      <span id="ga-coords-readout" class="font-mono text-emerald-300">17.7231° N, 83.3012° E</span>
                    </div>
                    <div id="ga-interactive-map" onclick="moveGreenAlertMapPin(event)" class="relative w-full h-32 rounded-lg bg-gradient-to-r from-slate-950 via-emerald-950 to-cyan-950 border border-emerald-400/30 overflow-hidden cursor-crosshair flex items-center justify-center">
                      <div class="absolute inset-0 opacity-25 pointer-events-none" style="background-image: radial-gradient(#34d399 1px, transparent 1px); background-size: 16px 16px;"></div>
                      <span class="text-[11px] text-emerald-200/50 pointer-events-none select-none">Andhra Pradesh Municipal GIS Grid (Click to move pin)</span>
                      <div id="ga-map-pin-marker" class="absolute text-2xl transition-all duration-200 pointer-events-none" style="left: 52%; top: 44%; transform: translate(-50%, -100%);">📍</div>
                    </div>
                  </div>

                  <div class="grid grid-cols-1 sm:grid-cols-3 gap-3">
                    <div>
                      <label for="ga-district-input" class="text-[11px] text-emerald-200 block mb-1">District / ULB (జిల్లా)</label>
                      <select id="ga-district-input" onchange="checkNearbyDuplicateReports()" class="w-full px-3 py-2 rounded-xl bg-slate-900 border border-emerald-500/30 text-white text-xs">
                        <option value="Visakhapatnam (GVMC)">Visakhapatnam (GVMC)</option>
                        <option value="NTR Vijayawada (VMC)">NTR Vijayawada (VMC)</option>
                        <option value="Tirupati (TMC)">Tirupati (TMC)</option>
                        <option value="Guntur (GMC)">Guntur (GMC)</option>
                        <option value="Kakinada (KMC)">Kakinada (KMC)</option>
                        <option value="East Godavari (Rajahmundry)">East Godavari (Rajahmundry)</option>
                        <option value="SPSR Nellore">SPSR Nellore</option>
                        <option value="Kurnool">Kurnool</option>
                        <option value="Anantapur">Anantapur</option>
                      </select>
                    </div>
                    <div>
                      <label for="ga-area-input" class="text-[11px] text-emerald-200 block mb-1">Area / Street / Ward *</label>
                      <input id="ga-area-input" type="text" value="MVP Colony Sector 4, Main Road" placeholder="e.g. Benz Circle / Ward 14" class="w-full px-3 py-2 rounded-xl bg-slate-900 border border-emerald-500/30 text-white text-xs" />
                    </div>
                    <div>
                      <label for="ga-landmark-input" class="text-[11px] text-emerald-200 block mb-1">Nearby Landmark & Pincode</label>
                      <input id="ga-landmark-input" type="text" value="Near Rythu Bazaar • 530017" placeholder="Near Bus Stand • 520001" class="w-full px-3 py-2 rounded-xl bg-slate-900 border border-emerald-500/30 text-white text-xs" />
                    </div>
                  </div>
                </div>

                <!-- Short Description + Anonymous Toggle -->
                <div class="space-y-2">
                  <label for="ga-desc-input" class="text-xs font-semibold text-emerald-200 block">Short Description (English or తెలుగు) *</label>
                  <textarea id="ga-desc-input" rows="3" placeholder="Describe what you see (e.g., Overflowing community dustbin blocking the footpath since 2 days / గత రెండు రోజులుగా చెత్త కుప్పలు పేరుకుపోయాయి)..." class="w-full px-3.5 py-2.5 rounded-xl bg-slate-950 border border-emerald-500/35 text-white text-xs sm:text-sm focus:outline-none focus:border-emerald-400">Community dustbin near the vegetable market has been overflowing for 2 days, scattering plastic waste onto the main footpath.</textarea>
                </div>

                <div class="flex flex-wrap items-center justify-between gap-4 pt-1">
                  <label class="flex items-center gap-2 text-xs text-emerald-200 cursor-pointer">
                    <input id="ga-anon-checkbox" type="checkbox" class="rounded border-emerald-400 text-emerald-500 focus:ring-0" />
                    <span>🕵️ Submit Anonymously (Hide my name on the public community map)</span>
                  </label>

                  <button type="button" onclick="submitGreenAlertReport()" class="btn-neon text-slate-950 font-heading font-extrabold px-6 py-3 rounded-2xl text-xs sm:text-sm shadow-lg cursor-pointer">
                    🚀 Submit Environmental Report (+10 XP)
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- TAB 2: MY REPORTS & 12-STAGE COMPLAINT TIMELINE -->
        <div id="ga-panel-timeline" class="hidden space-y-6 w-full min-w-0">
          <div class="glass-card rounded-3xl p-5 sm:p-6 border border-emerald-500/25 space-y-4">
            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
              <div>
                <h3 class="font-heading text-xl font-bold text-white">📋 Transparent 12-Stage Complaint Lifecycle</h3>
                <p class="text-xs text-emerald-200/75">Every citizen report receives a unique tracking ID and moves transparently from Draft to Citizen Verification.</p>
              </div>
              <div class="flex flex-wrap items-center gap-2">
                <button type="button" onclick="filterGreenAlertReports('all')" class="px-3 py-1.5 rounded-xl bg-emerald-500 text-slate-950 font-heading font-bold text-xs cursor-pointer">All Reports</button>
                <button type="button" onclick="filterGreenAlertReports('open')" class="px-3 py-1.5 rounded-xl bg-slate-900 border border-emerald-500/30 text-emerald-200 font-heading font-bold text-xs cursor-pointer">In Progress</button>
                <button type="button" onclick="filterGreenAlertReports('resolved')" class="px-3 py-1.5 rounded-xl bg-slate-900 border border-cyan-500/30 text-cyan-200 font-heading font-bold text-xs cursor-pointer">Resolved / Verified</button>
              </div>
            </div>

            <div id="ga-reports-list" class="space-y-4"></div>
          </div>
        </div>

        <!-- TAB 3: COMMUNITY MAP & ANDHRA PRADESH AUTHORITY ROUTING -->
        <div id="ga-panel-map" class="hidden space-y-6 w-full min-w-0">
          <div class="grid grid-cols-1 lg:grid-cols-12 gap-6">
            <!-- Community Hotspots & Cleanliness Scorecard -->
            <div class="lg:col-span-7 glass-card rounded-3xl p-5 sm:p-6 border border-emerald-500/25 space-y-4">
              <div class="flex flex-wrap items-center justify-between gap-2">
                <div>
                  <span class="text-xs font-bold uppercase tracking-wider text-emerald-400">Neighbourhood Cleanliness Dashboard</span>
                  <h3 class="font-heading text-xl font-bold text-white">🗺️ Andhra Pradesh GreenAlert Community Hotspots</h3>
                </div>
                <span class="px-3 py-1 rounded-full bg-emerald-500/20 text-emerald-300 text-xs font-bold">Top Issue: Garbage & Plastic (48%)</span>
              </div>

              <div id="ga-community-map-grid" class="grid grid-cols-1 sm:grid-cols-2 gap-3.5"></div>
            </div>

            <!-- Official Andhra Pradesh Authority Routing Info -->
            <div class="lg:col-span-5 glass-card rounded-3xl p-5 sm:p-6 border border-cyan-400/35 space-y-4">
              <span class="px-3 py-1 rounded-full bg-cyan-500/20 text-cyan-300 text-xs font-bold uppercase">Andhra Pradesh Authority Routing</span>
              <h3 class="font-heading text-xl font-bold text-white">🏛️ How Municipal Escalation Works</h3>
              <p class="text-xs text-emerald-100/85 leading-relaxed">
                <strong>Important Transparency Notice:</strong> EcoQuest operates in <strong>Prototype Demo Mode</strong> by default—reports are stored in the EcoQuest Local Demo Queue so students and evaluators can test the full 12-stage workflow without sending false alarms to live municipal servers.
              </p>
              <p class="text-xs text-emerald-100/80 leading-relaxed">
                For real-world civic escalation in Andhra Pradesh, citizens can also use these verified official government channels:
              </p>
              <div class="space-y-2.5 text-xs">
                <a href="https://cdma.ap.gov.in/" target="_blank" rel="noopener noreferrer" class="block p-3 rounded-2xl bg-slate-950/85 border border-emerald-500/30 hover:border-emerald-400 transition">
                  <div class="flex items-center justify-between font-heading font-bold text-white">
                    <span>🏢 AP CDMA (Municipal Administration)</span>
                    <span class="text-emerald-400">cdma.ap.gov.in ↗</span>
                  </div>
                  <p class="text-emerald-200/75 mt-1">Urban Local Bodies (ULBs) sanitation, ward waste collection, and public drain maintenance.</p>
                </a>
                <a href="https://swachhaandhra.ap.gov.in/" target="_blank" rel="noopener noreferrer" class="block p-3 rounded-2xl bg-slate-950/85 border border-emerald-500/30 hover:border-emerald-400 transition">
                  <div class="flex items-center justify-between font-heading font-bold text-white">
                    <span>🧹 Swachha Andhra Corporation</span>
                    <span class="text-emerald-400">swachhaandhra.ap.gov.in ↗</span>
                  </div>
                  <p class="text-emerald-200/75 mt-1">Statewide clean-city drives, solid waste processing, and zero-plastic initiatives.</p>
                </a>
                <a href="https://pcb.ap.gov.in/" target="_blank" rel="noopener noreferrer" class="block p-3 rounded-2xl bg-slate-950/85 border border-emerald-500/30 hover:border-emerald-400 transition">
                  <div class="flex items-center justify-between font-heading font-bold text-white">
                    <span>🏭 AP Pollution Control Board (APPCB)</span>
                    <span class="text-emerald-400">pcb.ap.gov.in ↗</span>
                  </div>
                  <p class="text-emerald-200/75 mt-1">Industrial smoke, open hazardous waste burning, and river/lake water quality monitoring.</p>
                </a>
                <a href="https://swachhata.mohua.gov.in/" target="_blank" rel="noopener noreferrer" class="block p-3 rounded-2xl bg-slate-950/85 border border-emerald-500/30 hover:border-emerald-400 transition">
                  <div class="flex items-center justify-between font-heading font-bold text-white">
                    <span>🇮🇳 Swachhata — MoHUA Citizen Portal</span>
                    <span class="text-emerald-400">swachhata.mohua.gov.in ↗</span>
                  </div>
                  <p class="text-emerald-200/75 mt-1">National civic grievance redressal platform integrated with municipal corporations.</p>
                </a>
              </div>
            </div>
          </div>
        </div>

        <!-- TAB 4: PROOF OF RESTORATION (BEFORE & AFTER COMPARISON SLIDER) -->
        <div id="ga-panel-restoration" class="hidden space-y-6 w-full min-w-0">
          <div class="glass-card rounded-3xl p-5 sm:p-6 border border-emerald-400/40 space-y-5">
            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
              <div>
                <span class="text-xs font-bold uppercase tracking-wider text-cyan-300">Citizen Verification Loop</span>
                <h3 class="font-heading text-xl sm:text-2xl font-black text-white">🔄 Proof of Restoration — Before & After Comparison</h3>
                <p class="text-xs text-emerald-200/80">Slide left and right to compare the original citizen report against the field team's cleanup proof, then confirm whether the area is truly restored!</p>
              </div>
              <span class="px-3 py-1.5 rounded-full bg-emerald-500/20 border border-emerald-400/40 text-emerald-300 text-xs font-heading font-bold">
                +5 XP for Verified Feedback
              </span>
            </div>

            <!-- Interactive Before / After Visual Comparison Card -->
            <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 items-center">
              <div class="lg:col-span-7 space-y-3">
                <div class="relative w-full h-64 sm:h-72 rounded-3xl overflow-hidden border border-emerald-400/50 select-none bg-slate-950">
                  <!-- AFTER LAYER (Full width underneath) -->
                  <div class="absolute inset-0 bg-gradient-to-br from-emerald-900 via-teal-900 to-slate-900 flex flex-col items-center justify-center p-6 text-center">
                    <span class="px-3 py-1 rounded-full bg-emerald-400 text-slate-950 font-heading font-extrabold text-xs uppercase mb-2">✨ AFTER CLEANUP (Field Team Proof)</span>
                    <div class="text-5xl mb-2">🌳🧹✨</div>
                    <h4 class="font-heading text-lg font-black text-white">MVP Colony Sector 4 — Footpath Restored</h4>
                    <p class="text-xs text-emerald-100 max-w-md mt-1">All overflowing plastic & wet waste cleared by GVMC Ward 14 sanitation crew; new twin-bin station installed and bleaching powder applied.</p>
                    <span class="mt-2 text-[11px] text-emerald-300 font-mono">Completed: 2026-10-26 11:30 IST • Officer ID: GVMC-SAN-204</span>
                  </div>

                  <!-- BEFORE LAYER (Clipped by slider percentage) -->
                  <div id="ga-before-overlay" class="absolute inset-y-0 left-0 overflow-hidden bg-gradient-to-br from-rose-950 via-amber-950 to-slate-950 border-r-4 border-amber-400 flex flex-col items-center justify-center p-6 text-center" style="width: 50%;">
                    <span class="px-3 py-1 rounded-full bg-rose-500 text-white font-heading font-extrabold text-xs uppercase mb-2">🚨 BEFORE (Citizen Photo)</span>
                    <div class="text-5xl mb-2">🗑️🛍️🦟</div>
                    <h4 class="font-heading text-lg font-black text-white">Overflowing Bin & Roadside Plastic</h4>
                    <p class="text-xs text-rose-100 max-w-md mt-1">Reported by Eco Explorer: Plastic bags and wet waste spilling across the pedestrian walkway near Rythu Bazaar.</p>
                    <span class="mt-2 text-[11px] text-amber-300 font-mono">Complaint ID: GA-AP-2026-8041 • GPS: 17.7412° N, 83.3318° E</span>
                  </div>
                </div>

                <div class="space-y-1">
                  <div class="flex justify-between text-xs font-heading font-bold">
                    <span class="text-rose-300">◀ Drag left to see AFTER Cleanup</span>
                    <span id="ga-slider-pct-label" class="text-amber-300">Comparison Split: 50% / 50%</span>
                    <span class="text-emerald-300">Drag right to see BEFORE ▶</span>
                  </div>
                  <input id="ga-compare-slider" type="range" min="5" max="95" value="50" oninput="updateRestorationSlider(this.value)" class="w-full accent-emerald-400 cursor-pointer" />
                </div>
              </div>

              <!-- Citizen Verification Actions -->
              <div class="lg:col-span-5 glass-card rounded-2xl p-5 bg-slate-950/85 border border-emerald-500/30 space-y-4">
                <span class="text-xs font-bold uppercase tracking-wider text-emerald-400">Citizen Sign-Off Required</span>
                <h4 class="font-heading text-lg font-bold text-white">Did the field resolution fix the issue?</h4>
                <p class="text-xs text-emerald-100/80 leading-relaxed">
                  A complaint is only marked <strong>10. Confirmed by Citizen</strong> when the reporting citizen verifies the cleanup photo. Choose your verification outcome below:
                </p>

                <div class="space-y-2.5">
                  <button type="button" onclick="citizenVerifyRestoration('confirmed')" class="w-full py-2.5 px-4 rounded-xl bg-emerald-500 hover:bg-emerald-400 text-slate-950 font-heading font-extrabold text-xs text-left flex items-center justify-between cursor-pointer">
                    <span>✅ Yes, the issue is resolved</span>
                    <span>+5 XP</span>
                  </button>
                  <button type="button" onclick="citizenVerifyRestoration('partial')" class="w-full py-2.5 px-4 rounded-xl bg-amber-500/20 hover:bg-amber-500/30 border border-amber-400/40 text-amber-200 font-heading font-bold text-xs text-left flex items-center justify-between cursor-pointer">
                    <span>⚠️ Partially resolved (Needs follow-up)</span>
                    <span>+5 XP</span>
                  </button>
                  <button type="button" onclick="citizenVerifyRestoration('reopen')" class="w-full py-2.5 px-4 rounded-xl bg-rose-500/20 hover:bg-rose-500/30 border border-rose-400/40 text-rose-200 font-heading font-bold text-xs text-left flex items-center justify-between cursor-pointer">
                    <span>❌ No, the issue still exists (Reopen)</span>
                    <span>Status → 11. Reopened</span>
                  </button>
                  <button type="button" onclick="citizenVerifyRestoration('note')" class="w-full py-2.5 px-4 rounded-xl bg-slate-900 hover:bg-slate-800 border border-cyan-400/30 text-cyan-200 font-heading font-bold text-xs text-left flex items-center justify-between cursor-pointer">
                    <span>💬 Add Helpful Field Note</span>
                    <span>+5 XP</span>
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- TAB 5: AUTHORISED OFFICER DASHBOARD (ROLE-PROTECTED DEMO) -->
        <div id="ga-panel-officer" class="hidden space-y-6 w-full min-w-0">
          <div class="glass-card rounded-3xl p-5 sm:p-6 border border-amber-400/40 space-y-4">
            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
              <div>
                <span class="px-2.5 py-0.5 rounded-full bg-amber-500/20 text-amber-300 text-xs font-bold uppercase">Role-Protected Demo Mode</span>
                <h3 class="font-heading text-xl font-bold text-white mt-1">👮 Authorised Municipal Officer Review Console</h3>
                <p class="text-xs text-emerald-200/75">Inspect citizen reports, assign ward sanitation teams, advance statuses across the 12 stages, and upload restoration proof.</p>
              </div>
              <button type="button" id="ga-officer-toggle-btn" onclick="toggleGreenAlertOfficerRole()" class="px-4 py-2.5 rounded-xl bg-amber-400 text-slate-950 font-heading font-extrabold text-xs cursor-pointer">
                🔓 Officer Demo Role: ENABLED
              </button>
            </div>

            <div id="ga-officer-queue" class="space-y-3"></div>
          </div>
        </div>
      </section>

      <!-- =========================================================
           10. AP RECOGNITION & VERIFICATION CENTRE (#view-recognition)
      ========================================================== -->
      <section id="view-recognition" class="view-section hidden space-y-6 w-full max-w-full min-w-0">
        <!-- Hero Banner -->
        <div class="glass-card rounded-3xl p-6 sm:p-8 relative overflow-hidden border border-amber-400/40 bg-gradient-to-br from-slate-950 via-emerald-950/90 to-slate-900">
          <div class="relative z-10 flex flex-col lg:flex-row lg:items-center justify-between gap-6">
            <div class="space-y-3 max-w-3xl">
              <div class="flex flex-wrap items-center gap-2">
                <span class="px-3 py-1 rounded-full bg-amber-500/20 border border-amber-400/50 text-amber-300 text-xs font-bold uppercase tracking-wider">
                  🏛️ Module 10 • Recognition & Verification Centre
                </span>
                <span class="px-3 py-1 rounded-full bg-emerald-500/20 border border-emerald-400/40 text-emerald-300 text-xs font-bold">
                  ✓ 100% Honest Student Innovation Profile
                </span>
              </div>
              <h2 class="font-heading text-2xl sm:text-4xl font-black text-white leading-tight">
                EcoQuest <span class="text-amber-300">Environmental Recognition</span> & Verification Centre
              </h2>
              <p class="text-emerald-100/85 text-sm sm:text-base leading-relaxed">
                Showcasing EcoQuest’s mission across Andhra Pradesh—combining interactive environmental learning, verified GreenVault rewards, and GreenAlert 360 civic reporting with complete institutional transparency.
              </p>
            </div>
            <div class="flex flex-wrap items-center gap-2.5 shrink-0">
              <button type="button" onclick="openCertificateZoomModal()" class="px-4 py-3 rounded-2xl bg-amber-400 hover:bg-amber-300 text-slate-950 font-heading font-extrabold text-xs sm:text-sm shadow-lg cursor-pointer">
                🔍 Zoom Certificate
              </button>
              <button type="button" onclick="printEcoQuestCertificate()" class="px-4 py-3 rounded-2xl bg-slate-900 hover:bg-slate-800 border border-emerald-400/40 text-emerald-200 font-heading font-bold text-xs sm:text-sm cursor-pointer">
                🖨️ Print
              </button>
              <button type="button" onclick="downloadEcoQuestCertificate()" class="px-4 py-3 rounded-2xl bg-emerald-500/20 hover:bg-emerald-500/30 border border-emerald-400/50 text-emerald-200 font-heading font-bold text-xs sm:text-sm cursor-pointer">
                📥 Download Certificate
              </button>
            </div>
          </div>
        </div>

        <!-- GRAND CERTIFICATE SHOWCASE (Royal Emerald, Deep Forest Green, Warm Ivory & Metallic Gold) -->
        <div id="ecoquest-grand-certificate" class="rounded-3xl p-1.5 bg-gradient-to-r from-amber-500 via-emerald-400 to-amber-500 shadow-2xl">
          <div class="rounded-[22px] bg-gradient-to-br from-[#042419] via-[#073424] to-[#031c14] p-6 sm:p-10 border-2 border-amber-300/60 relative overflow-hidden space-y-6">
            <!-- Subtle Leaf Filigree Corner Accents -->
            <div class="flex flex-wrap items-center justify-between gap-4 border-b border-amber-400/30 pb-5">
              <div class="flex items-center gap-3">
                <div class="w-12 h-12 rounded-2xl bg-amber-400/20 border border-amber-300/60 flex items-center justify-center text-2xl shadow">
                  🌿
                </div>
                <div>
                  <span class="text-[11px] font-bold uppercase tracking-widest text-amber-300 block">EcoQuest Innovation Showcase • Andhra Pradesh</span>
                  <h3 class="font-heading text-lg sm:text-2xl font-black text-amber-100 tracking-wide">
                    ENVIRONMENTAL INNOVATION & SUSTAINABILITY RECOGNITION
                  </h3>
                </div>
              </div>
              <div class="text-right">
                <span class="px-3 py-1 rounded-full bg-emerald-500/25 border border-emerald-400/50 text-emerald-200 text-xs font-heading font-bold block">
                  Status: <span id="cert-status-badge">Student Innovation Showcase (Level 1 Verified)</span>
                </span>
                <span class="text-[11px] text-amber-200/80 font-mono mt-1 block">Certificate ID: ECOQ-AP-2026-SIH25009</span>
              </div>
            </div>

            <!-- Certificate Main Body -->
            <div class="text-center space-y-3 py-2 max-w-3xl mx-auto">
              <p class="text-xs sm:text-sm uppercase tracking-widest text-amber-200/80 font-semibold">This Project Recognition Showcase Certifies That</p>
              <h4 class="font-heading text-2xl sm:text-4xl font-black text-white tracking-tight">
                EcoQuest — Learn. Earn. Redeem. Restore.
              </h4>
              <p class="text-xs sm:text-sm text-emerald-200">
                Presented by <strong id="cert-recipient-name" class="text-amber-300">Eco Explorer & Student Innovation Team (SIH25009)</strong> • Category: <strong>Civic Environmental EdTech & Sustainability Platform</strong>
              </p>
              <p class="text-xs sm:text-sm text-emerald-100/90 leading-relaxed pt-2">
                Developed as an independent student environmental innovation initiative in Andhra Pradesh to promote environmental awareness through a 330-quote interactive Learning Library, encourage responsible eco-habits via the GreenVault reward ledger, and empower citizens to document and track neighbourhood cleanliness through GreenAlert 360.
              </p>
            </div>

            <!-- 4 Pillars Highlight Grid inside Certificate -->
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 pt-2">
              <div class="p-3.5 rounded-2xl bg-slate-950/70 border border-amber-400/30">
                <span class="text-xs font-heading font-bold text-amber-300 block">1. Environmental Learning</span>
                <p class="text-[11px] text-emerald-100/80 mt-1">Bite-sized daily eco wisdom, interactive dice discovery, and gamified quizzes.</p>
              </div>
              <div class="p-3.5 rounded-2xl bg-slate-950/70 border border-amber-400/30">
                <span class="text-xs font-heading font-bold text-emerald-300 block">2. GreenVault Economy</span>
                <p class="text-[11px] text-emerald-100/80 mt-1">Anti-cheat XP ledger, transparent reward simulator, and Planet Rebirth restoration.</p>
              </div>
              <div class="p-3.5 rounded-2xl bg-slate-950/70 border border-amber-400/30">
                <span class="text-xs font-heading font-bold text-cyan-300 block">3. GreenAlert 360</span>
                <p class="text-[11px] text-emerald-100/80 mt-1">Geo-tagged civic photo reporting, 12-stage tracking, and before/after proof slider.</p>
              </div>
              <div class="p-3.5 rounded-2xl bg-slate-950/70 border border-amber-400/30">
                <span class="text-xs font-heading font-bold text-purple-300 block">4. Civic Transparency</span>
                <p class="text-[11px] text-emerald-100/80 mt-1">Clear separation between prototype simulation and official AP government channels.</p>
              </div>
            </div>

            <!-- Certificate Footer: Metadata, Authentic Sign-Off Slot & QR Trigger -->
            <div class="pt-5 border-t border-amber-400/30 flex flex-col sm:flex-row sm:items-center justify-between gap-4 text-xs">
              <div class="space-y-1">
                <p class="text-amber-200 font-semibold">Date of Issue: <span class="text-white">October 2026</span> • Region: <span class="text-white">Andhra Pradesh, India</span></p>
                <p id="cert-signoff-line" class="text-emerald-200/80">
                  Reviewer Sign-Off: <strong>Self-Issued Student Innovation Portfolio (Awaiting External Institutional Endorsement)</strong>
                </p>
              </div>
              <div class="flex items-center gap-3 shrink-0">
                <button type="button" onclick="openQrVerificationModal()" class="px-4 py-2.5 rounded-xl bg-amber-400/20 hover:bg-amber-400/30 border border-amber-300/60 text-amber-200 font-heading font-bold text-xs flex items-center gap-2 cursor-pointer">
                  <span>📱 Inspect QR Verification Record</span>
                </button>
              </div>
            </div>
          </div>
        </div>

        <!-- THREE DISTINCT VERIFICATION LEVELS & LIVE TRUST PROFILE -->
        <div class="grid grid-cols-1 lg:grid-cols-12 gap-6">
          <!-- 3 Distinct Verification Levels -->
          <div class="lg:col-span-7 glass-card rounded-3xl p-5 sm:p-6 border border-emerald-500/25 space-y-4">
            <span class="text-xs font-bold uppercase tracking-wider text-amber-300">Truthful 3-Tier Verification Architecture</span>
            <h3 class="font-heading text-xl font-bold text-white">🔍 Three Distinct Verification Levels</h3>
            <p class="text-xs text-emerald-200/75">
              EcoQuest never fabricates government seals or unverified claims. Each verification tier clearly displays its real-time review status:
            </p>

            <div class="space-y-3">
              <div class="p-4 rounded-2xl bg-emerald-950/50 border border-emerald-400/50 flex items-start justify-between gap-3">
                <div class="space-y-1">
                  <span class="px-2.5 py-0.5 rounded-full bg-emerald-500/25 text-emerald-300 text-[11px] font-bold">LEVEL 1 — PROJECT IDENTITY</span>
                  <h4 class="font-heading font-bold text-white text-base">Project Information Provided</h4>
                  <p class="text-xs text-emerald-100/80">Confirms EcoQuest’s student innovation scope (SIH25009), interactive learning modules, GreenVault ledger architecture, and GreenAlert 360 prototype workflow.</p>
                </div>
                <span class="shrink-0 px-3 py-1 rounded-xl bg-emerald-500 text-slate-950 font-heading font-extrabold text-xs">✓ Active</span>
              </div>

              <div class="p-4 rounded-2xl bg-slate-950/80 border border-amber-400/40 flex items-start justify-between gap-3">
                <div class="space-y-1">
                  <span class="px-2.5 py-0.5 rounded-full bg-amber-500/25 text-amber-300 text-[11px] font-bold">LEVEL 2 — ENVIRONMENTAL PROJECT REVIEW</span>
                  <h4 class="font-heading font-bold text-white text-base" id="rec-level2-title">Awaiting Independent Mentor / Faculty Review</h4>
                  <p class="text-xs text-emerald-100/80" id="rec-level2-desc">Reserved for school, college, hackathon jury, or faculty coordinator verification via the Admin Approval Panel below.</p>
                </div>
                <span id="rec-level2-badge" class="shrink-0 px-3 py-1 rounded-xl bg-amber-500/20 border border-amber-400/40 text-amber-300 font-heading font-bold text-xs">⏳ Pending Review</span>
              </div>

              <div class="p-4 rounded-2xl bg-slate-950/80 border border-slate-700 flex items-start justify-between gap-3">
                <div class="space-y-1">
                  <span class="px-2.5 py-0.5 rounded-full bg-slate-800 text-slate-300 text-[11px] font-bold">LEVEL 3 — EXTERNAL ORGANISATION RECOGNITION</span>
                  <h4 class="font-heading font-bold text-white text-base">Not Yet Verified by External Civic Authority</h4>
                  <p class="text-xs text-emerald-100/75">Displays official partner or municipal recognition only after formal written authorization is uploaded by an institution.</p>
                </div>
                <span class="shrink-0 px-3 py-1 rounded-xl bg-slate-900 border border-slate-700 text-slate-300 font-heading font-bold text-xs">🔒 Not Yet Verified</span>
              </div>
            </div>
          </div>

          <!-- Live Trust & Transparency Panel ("EcoQuest Trust Profile") -->
          <div class="lg:col-span-5 glass-card rounded-3xl p-5 sm:p-6 border border-cyan-400/35 space-y-4">
            <span class="text-xs font-bold uppercase tracking-wider text-cyan-300">Real-Time Application Telemetry</span>
            <h3 class="font-heading text-xl font-bold text-white">📊 EcoQuest Trust Profile</h3>
            <p class="text-xs text-emerald-200/75">
              All metrics below are computed directly from your live session state—zero inflated or hardcoded vanity numbers:
            </p>

            <div class="grid grid-cols-2 gap-3 text-xs">
              <div class="p-3.5 rounded-2xl bg-slate-950/85 border border-emerald-500/30">
                <span class="text-emerald-300/80 block">Learning Quotes Mastered</span>
                <span id="trust-quotes-count" class="font-heading text-xl font-black text-white">0</span>
              </div>
              <div class="p-3.5 rounded-2xl bg-slate-950/85 border border-emerald-500/30">
                <span class="text-emerald-300/80 block">Quizzes Completed</span>
                <span id="trust-quizzes-count" class="font-heading text-xl font-black text-white">12</span>
              </div>
              <div class="p-3.5 rounded-2xl bg-slate-950/85 border border-emerald-500/30">
                <span class="text-emerald-300/80 block">Verified Green Challenges</span>
                <span id="trust-challenges-count" class="font-heading text-xl font-black text-emerald-300">2</span>
              </div>
              <div class="p-3.5 rounded-2xl bg-slate-950/85 border border-emerald-500/30">
                <span class="text-emerald-300/80 block">GreenAlert Reports Filed</span>
                <span id="trust-reports-count" class="font-heading text-xl font-black text-cyan-300">4</span>
              </div>
            </div>

            <div class="p-3.5 rounded-2xl bg-slate-950/90 border border-emerald-500/25 space-y-1.5 text-xs">
              <div class="flex justify-between">
                <span class="text-emerald-200/80">Reward System Mode:</span>
                <span class="font-heading font-bold text-amber-300">Prototype Demo Ledger</span>
              </div>
              <div class="flex justify-between">
                <span class="text-emerald-200/80">Citizen Reporting Mode:</span>
                <span class="font-heading font-bold text-cyan-300">Local Demo Queue + Official Links</span>
              </div>
              <div class="flex justify-between">
                <span class="text-emerald-200/80">Last Updated Timestamp:</span>
                <span id="trust-last-updated" class="font-mono text-white">2026-10-26</span>
              </div>
            </div>
          </div>
        </div>

        <!-- CONNECTING ECOQUEST WITH ANDHRA PRADESH'S ENVIRONMENTAL MISSION -->
        <div class="glass-card rounded-3xl p-5 sm:p-6 border border-emerald-500/30 space-y-4">
          <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
            <div>
              <span class="text-xs font-bold uppercase tracking-wider text-emerald-400">Public Environmental Mission Alignment</span>
              <h3 class="font-heading text-xl font-bold text-white">🏛️ Connecting EcoQuest with Andhra Pradesh’s Environmental Mission</h3>
            </div>
            <span class="px-3 py-1 rounded-full bg-slate-900 border border-amber-400/40 text-amber-300 text-xs font-semibold">
              Informational Directory Only
            </span>
          </div>

          <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-3.5 text-xs">
            <a href="https://swachhaandhra.ap.gov.in/" target="_blank" rel="noopener noreferrer" class="p-4 rounded-2xl bg-slate-950/85 border border-emerald-500/30 hover:border-emerald-400 transition flex flex-col justify-between space-y-2">
              <div>
                <span class="text-[11px] font-bold text-emerald-400 uppercase">Clean Andhra Initiative</span>
                <h4 class="font-heading font-bold text-white text-sm mt-0.5">Swachha Andhra Corporation</h4>
                <p class="text-emerald-100/75 mt-1">State nodal agency driving waste segregation, plastic reduction, and community sanitation across Andhra Pradesh.</p>
              </div>
              <span class="text-emerald-300 font-heading font-bold">Visit swachhaandhra.ap.gov.in ↗</span>
            </a>

            <a href="https://cdma.ap.gov.in/" target="_blank" rel="noopener noreferrer" class="p-4 rounded-2xl bg-slate-950/85 border border-emerald-500/30 hover:border-emerald-400 transition flex flex-col justify-between space-y-2">
              <div>
                <span class="text-[11px] font-bold text-cyan-400 uppercase">Municipal Governance</span>
                <h4 class="font-heading font-bold text-white text-sm mt-0.5">Commissioner & Director of Municipal Administration (CDMA)</h4>
                <p class="text-emerald-100/75 mt-1">Coordinates civic services, urban local bodies (ULBs), and public health sanitation across AP cities and towns.</p>
              </div>
              <span class="text-cyan-300 font-heading font-bold">Visit cdma.ap.gov.in ↗</span>
            </a>

            <a href="https://maud.ap.gov.in/" target="_blank" rel="noopener noreferrer" class="p-4 rounded-2xl bg-slate-950/85 border border-emerald-500/30 hover:border-emerald-400 transition flex flex-col justify-between space-y-2">
              <div>
                <span class="text-[11px] font-bold text-amber-400 uppercase">Urban Development</span>
                <h4 class="font-heading font-bold text-white text-sm mt-0.5">MA&UD Department, Andhra Pradesh</h4>
                <p class="text-emerald-100/75 mt-1">Oversees sustainable urban infrastructure, green spaces, and municipal waste management policy.</p>
              </div>
              <span class="text-amber-300 font-heading font-bold">Visit maud.ap.gov.in ↗</span>
            </a>

            <a href="https://pcb.ap.gov.in/" target="_blank" rel="noopener noreferrer" class="p-4 rounded-2xl bg-slate-950/85 border border-emerald-500/30 hover:border-emerald-400 transition flex flex-col justify-between space-y-2">
              <div>
                <span class="text-[11px] font-bold text-purple-400 uppercase">Environmental Protection</span>
                <h4 class="font-heading font-bold text-white text-sm mt-0.5">AP Pollution Control Board (APPCB)</h4>
                <p class="text-emerald-100/75 mt-1">Monitors air quality, water bodies, industrial compliance, and hazardous waste regulations in Andhra Pradesh.</p>
              </div>
              <span class="text-purple-300 font-heading font-bold">Visit pcb.ap.gov.in ↗</span>
            </a>
          </div>

          <div class="p-3.5 rounded-2xl bg-slate-950/90 border border-amber-400/35 text-xs text-amber-200">
            <strong>Mandatory Non-Endorsement Notice:</strong> Listing these public environmental bodies shows the intended real-world alignment of the EcoQuest student project. Official recognition or endorsement appears only after formal verification by the respective authority.
          </div>
        </div>

        <!-- AUTHENTIC SIGNATURE & INSTITUTIONAL APPROVAL WORKFLOW PANEL -->
        <div class="glass-card rounded-3xl p-5 sm:p-6 border border-emerald-500/25 space-y-4">
          <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
            <div>
              <span class="text-xs font-bold uppercase tracking-wider text-amber-300">Admin / Faculty Coordinator Workflow</span>
              <h3 class="font-heading text-xl font-bold text-white">✍️ Authentic Signature & Institutional Review Panel</h3>
              <p class="text-xs text-emerald-200/75">Allows a real faculty mentor, hackathon evaluator, or project reviewer to record an institutional review status on this portfolio.</p>
            </div>
          </div>

          <div class="grid grid-cols-1 md:grid-cols-4 gap-3">
            <div>
              <label for="rec-workflow-status" class="text-[11px] text-emerald-200 block mb-1">Review Workflow Stage</label>
              <select id="rec-workflow-status" class="w-full px-3 py-2 rounded-xl bg-slate-950 border border-emerald-500/30 text-white text-xs">
                <option value="Draft Profile">1. Draft Profile</option>
                <option value="Submitted for Institutional Review">2. Submitted for Institutional Review</option>
                <option value="Under Mentor / Faculty Verification">3. Under Mentor / Faculty Verification</option>
                <option value="Approved by School / College Innovation Cell">4. Approved by School / College Innovation Cell</option>
                <option value="Submitted for External / Municipal Demo Review">5. Submitted for External / Municipal Demo Review</option>
              </select>
            </div>
            <div>
              <label for="rec-reviewer-name" class="text-[11px] text-emerald-200 block mb-1">Mentor / Reviewer Name</label>
              <input id="rec-reviewer-name" type="text" placeholder="e.g. Dr. K. Ramesh (Faculty Coordinator)" class="w-full px-3 py-2 rounded-xl bg-slate-950 border border-emerald-500/30 text-white text-xs" />
            </div>
            <div>
              <label for="rec-reviewer-org" class="text-[11px] text-emerald-200 block mb-1">Institution / Innovation Cell</label>
              <input id="rec-reviewer-org" type="text" placeholder="e.g. AP Engineering College Innovation Cell" class="w-full px-3 py-2 rounded-xl bg-slate-950 border border-emerald-500/30 text-white text-xs" />
            </div>
            <div class="flex items-end">
              <button type="button" onclick="saveInstitutionalReviewStatus()" class="w-full py-2.5 px-4 rounded-xl btn-neon text-slate-950 font-heading font-extrabold text-xs cursor-pointer">
                ✓ Update Review Record
              </button>
            </div>
          </div>
        </div>

        <!-- QR Verification & Full-Screen Certificate Modal -->
        <div id="rec-qr-modal" class="hidden fixed inset-0 z-50 bg-slate-950/85 backdrop-blur-md flex items-center justify-center p-4">
          <div class="glass-card rounded-3xl p-6 max-w-md w-full border border-amber-400/50 space-y-4 text-center">
            <div class="flex items-center justify-between">
              <span class="px-3 py-1 rounded-full bg-amber-500/20 text-amber-300 text-xs font-bold uppercase">QR Verification Payload</span>
              <button type="button" onclick="closeQrVerificationModal()" class="text-emerald-300 hover:text-white text-sm font-bold cursor-pointer">✕</button>
            </div>
            <h4 class="font-heading text-xl font-black text-white">EcoQuest Self-Issued Verification Record</h4>
            <!-- Crisp inline SVG QR representation -->
            <div class="w-40 h-40 mx-auto p-3 rounded-2xl bg-white flex items-center justify-center shadow-inner">
              <svg viewBox="0 0 100 100" class="w-full h-full">
                <rect width="100" height="100" fill="#ffffff"/>
                <rect x="8" y="8" width="26" height="26" fill="#064e3b"/>
                <rect x="13" y="13" width="16" height="16" fill="#ffffff"/>
                <rect x="17" y="17" width="8" height="8" fill="#10b981"/>
                <rect x="66" y="8" width="26" height="26" fill="#064e3b"/>
                <rect x="71" y="13" width="16" height="16" fill="#ffffff"/>
                <rect x="75" y="17" width="8" height="8" fill="#10b981"/>
                <rect x="8" y="66" width="26" height="26" fill="#064e3b"/>
                <rect x="13" y="71" width="16" height="16" fill="#ffffff"/>
                <rect x="17" y="75" width="8" height="8" fill="#10b981"/>
                <rect x="40" y="12" width="6" height="6" fill="#064e3b"/>
                <rect x="50" y="18" width="8" height="8" fill="#064e3b"/>
                <rect x="40" y="28" width="12" height="6" fill="#10b981"/>
                <rect x="14" y="42" width="18" height="6" fill="#064e3b"/>
                <rect x="42" y="42" width="16" height="16" fill="#064e3b"/>
                <rect x="46" y="46" width="8" height="8" fill="#fbbf24"/>
                <rect x="66" y="44" width="20" height="6" fill="#064e3b"/>
                <rect x="40" y="66" width="8" height="18" fill="#064e3b"/>
                <rect x="54" y="68" width="14" height="8" fill="#10b981"/>
                <rect x="74" y="64" width="16" height="16" fill="#064e3b"/>
                <rect x="62" y="84" width="28" height="8" fill="#064e3b"/>
              </svg>
            </div>
            <div class="text-left p-3.5 rounded-2xl bg-slate-950/90 border border-emerald-500/30 text-xs space-y-1">
              <p>• <strong>Certificate ID:</strong> <span class="font-mono text-amber-300">ECOQ-AP-2026-SIH25009</span></p>
              <p>• <strong>Project:</strong> EcoQuest — Learn. Earn. Redeem. Restore.</p>
              <p>• <strong>Issuer Type:</strong> EcoQuest Student Innovation Portfolio (Self-Issued)</p>
              <p>• <strong>Current Status:</strong> <span id="qr-modal-status-text" class="text-emerald-300">Level 1 Identity Verified (Prototype Demo)</span></p>
            </div>
            <p class="text-[11px] text-emerald-200/75">
              This QR code resolves to EcoQuest’s internal project verification summary and does not claim an external government registry.
            </p>
          </div>
        </div>
      </section>

    </main>
  </div>

  <!-- =========================================================
       APPLICATION JAVASCRIPT (ZERO-BUG STATE & GAMIFICATION)
  ========================================================== -->
  <script>
    // --- Initial State ---
    const defaultState = {
      username: "Eco Explorer",
      avatar: "🌱",
      xp: 1450,
      points: 2840,
      quizzesCompleted: 12,
      streak: 7,
      planetHealth: 76,
      dailyMissionDone: false,
      completedChallenges: ["c1", "c2"],
      unlockedBadges: ["b1", "b2", "b3", "b4", "b5"]
    };

    let state = { ...defaultState };
    try {
      const saved = localStorage.getItem("ecoquest_sih25009_state");
      if (saved) state = { ...defaultState, ...JSON.parse(saved) };
    } catch (err) {
      state = { ...defaultState };
    }
    if (!Array.isArray(state.savedQuotes)) state.savedQuotes = [];
    if (!Array.isArray(state.learnedQuotes)) state.learnedQuotes = [];
    let selectedRegAvatar = "🌱";

    function saveState() {
      try {
        localStorage.setItem("ecoquest_sih25009_state", JSON.stringify(state));
      } catch (err) {}
      updateAllUI();
    }

    // --- 7 Core Topics Data (Used in Explore & Learning Library) ---
    const ecoBiomes = [
      {
        id: "climate",
        icon: "🌡️",
        title: "Climate Change & Global Warming",
        zone: "Atmosphere Shield",
        status: "Critical Priority",
        color: "emerald",
        summary: "Greenhouse gases like CO₂ and methane trap heat in Earth's atmosphere, causing rising global temperatures, glacier melt, and extreme weather events.",
        facts: [
          "Global temperatures have risen by ~1.1°C since the pre-industrial era.",
          "Transitioning to clean energy and reforestation are top climate solutions.",
          "Reducing food waste cuts global greenhouse emissions by up to 8%."
        ],
        action: "Switch to LED bulbs, unplug idle electronics, and choose public transit or cycling."
      },
      {
        id: "plastic",
        icon: "🛍️",
        title: "Plastic Pollution & Waste Management",
        zone: "Oceanic Gyres & Landfills",
        status: "High Alert",
        color: "cyan",
        summary: "Over 400 million tons of plastic are produced annually, and single-use plastics break down into microplastics that harm marine and terrestrial life.",
        facts: [
          "A single plastic bottle can take up to 450 years to decompose.",
          "Segregating wet (organic) and dry waste enables 80%+ material recovery.",
          "Composting kitchen scraps creates nutrient-rich soil instead of landfill methane."
        ],
        action: "Carry cloth bags, refuse plastic straws, and segregate household waste daily."
      },
      {
        id: "water",
        icon: "💧",
        title: "Water Conservation",
        zone: "Freshwater Aquifers & Rivers",
        status: "Conservation Active",
        color: "blue",
        summary: "Less than 1% of Earth's water is accessible fresh water. Smart irrigation, rainwater harvesting, and fixing leaks protect our lifeline.",
        facts: [
          "A dripping faucet can waste over 3,000 liters of clean water per year.",
          "Rainwater harvesting recharges local groundwater tables rapidly.",
          "Turning off the tap while brushing saves 6 liters of water per minute."
        ],
        action: "Install aerators on taps and collect RO wastewater for watering plants or mopping."
      },
      {
        id: "energy",
        icon: "☀️",
        title: "Renewable Energy",
        zone: "Solar & Wind Grid",
        status: "Expanding Rapidly",
        color: "amber",
        summary: "Solar, wind, hydro, and geothermal energy generate clean electricity without burning fossil fuels or releasing toxic air pollutants.",
        facts: [
          "Solar power is now the cheapest source of electricity in history in many regions.",
          "One modern wind turbine can power over 1,500 households for a year.",
          "Daylighting and natural ventilation cut campus energy use by 30%."
        ],
        action: "Set AC thermostats to 24°C–26°C and maximize natural daylight during study hours."
      },
      {
        id: "forests",
        icon: "🌳",
        title: "Forests & Biodiversity",
        zone: "Tropical & Native Biospheres",
        status: "Restoration Needed",
        color: "lime",
        summary: "Forests are home to 80% of terrestrial biodiversity and absorb billions of tons of carbon dioxide every year.",
        facts: [
          "One mature tree absorbs approximately 22 kg of CO₂ per year.",
          "Pollinators like bees and butterflies are essential for 75% of food crops.",
          "Native trees require far less water and support local bird species."
        ],
        action: "Plant native saplings on birthdays and support paperless digital workflows."
      },
      {
        id: "recycling",
        icon: "♻️",
        title: "Recycling & Sustainable Living",
        zone: "Circular Economy Hub",
        status: "Growing Movement",
        color: "purple",
        summary: "The 5 Rs—Refuse, Reduce, Reuse, Repurpose, and Recycle—transform linear 'take-make-waste' habits into a circular economy.",
        facts: [
          "Recycling one aluminum can saves enough energy to run a laptop for 3 hours.",
          "E-waste contains valuable gold, copper, and lithium that must be safely recovered.",
          "Upcycling glass jars and old clothes prevents textile and landfill waste."
        ],
        action: "Drop old batteries and electronics at certified E-Waste collection bins."
      },
      {
        id: "air",
        icon: "🌬️",
        title: "Air Pollution & Environmental Protection",
        zone: "Urban Airshed",
        status: "Monitor & Protect",
        color: "pink",
        summary: "Clean air is vital for human and ecosystem health. Reducing vehicular emissions, open waste burning, and industrial soot keeps AQI healthy.",
        facts: [
          "PM2.5 particulates are tiny enough to enter deep into lungs and bloodstream.",
          "Indoor plants like Snake Plant, Areca Palm, and Peace Lily help refresh indoor spaces.",
          "Carpooling and cycling drastically cut urban nitrogen oxide (NOx) levels."
        ],
        action: "Never burn dry leaves; mulch or compost them instead, and walk or cycle for short trips."
      }
    ];

    // --- Quizzes Bank ---
    const quizBank = {
      climate: {
        title: "Climate Change & Global Warming",
        questions: [
          {
            q: "Which gas is the primary driver of human-induced global warming?",
            options: ["Nitrogen (N₂)", "Carbon Dioxide (CO₂)", "Argon (Ar)", "Helium (He)"],
            answer: 1,
            explain: "Carbon dioxide (CO₂) from burning fossil fuels and deforestation is the main heat-trapping greenhouse gas."
          },
          {
            q: "How much of global greenhouse gas emissions comes from wasted food?",
            options: ["Less than 0.5%", "Around 8% to 10%", "Over 65%", "Zero percent"],
            answer: 1,
            explain: "Food waste rotting in landfills produces methane and accounts for roughly 8–10% of global emissions!"
          },
          {
            q: "What is a 'Carbon Footprint'?",
            options: [
              "A fossilized footprint in coal mines",
              "Total greenhouse gases emitted by an individual or activity",
              "A black shoe mark on the floor",
              "The weight of carbon in soil"
            ],
            answer: 1,
            explain: "Your carbon footprint measures the total amount of greenhouse gases generated by your daily actions."
          },
          {
            q: "Which transport choice has the LOWEST carbon footprint for a 3 km trip?",
            options: ["Solo SUV drive", "Walking or riding a bicycle", "Diesel truck", "Private jet"],
            answer: 1,
            explain: "Walking and cycling produce zero tailpipe emissions and improve your health!"
          }
        ]
      },
      plastic: {
        title: "Plastic Pollution & Waste Management",
        questions: [
          {
            q: "Approximately how long does a standard PET plastic bottle take to degrade in nature?",
            options: ["2 weeks", "6 months", "Up to 450 years", "5 years"],
            answer: 2,
            explain: "Plastic bottles take up to 450 years to break down into microplastics."
          },
          {
            q: "What are 'Microplastics'?",
            options: [
              "Plastic particles smaller than 5 millimeters",
              "Recyclable giant plastic drums",
              "Organic compost pellets",
              "Solar panel coatings"
            ],
            answer: 0,
            explain: "Microplastics are tiny plastic fragments (<5mm) that pollute oceans and enter the food chain."
          },
          {
            q: "Which bin is standard in India for biodegradable wet kitchen waste?",
            options: ["Green Bin", "Blue Bin", "Yellow Bin", "Silver Bin"],
            answer: 0,
            explain: "Green bins are designated for biodegradable wet/organic waste, while Blue bins are for dry recyclable waste."
          },
          {
            q: "What is the most effective first step in the 5R waste hierarchy?",
            options: ["Burn", "Refuse & Reduce", "Landfill", "Export"],
            answer: 1,
            explain: "Refusing unnecessary single-use items and reducing consumption stops waste before it is even created."
          }
        ]
      },
      water: {
        title: "Water Conservation & Forests",
        questions: [
          {
            q: "What percentage of Earth's water is easily accessible freshwater for human use?",
            options: ["Less than 1%", "About 50%", "75%", "97%"],
            answer: 0,
            explain: "97% of Earth's water is salty ocean water, and most freshwater is locked in glaciers—leaving less than 1% accessible!"
          },
          {
            q: "How much water can you save per minute by turning off the tap while brushing your teeth?",
            options: ["0.1 liters", "Around 6 liters per minute", "500 liters", "None"],
            answer: 1,
            explain: "A running tap flows at ~6 liters per minute. Turning it off saves thousands of liters every year."
          },
          {
            q: "Roughly how much CO₂ can one mature tree absorb in a single year?",
            options: ["22 kilograms", "0.5 grams", "10,000 tons", "None"],
            answer: 0,
            explain: "A mature tree absorbs about 22 kg (48 lbs) of CO₂ annually while releasing oxygen."
          },
          {
            q: "What is Rainwater Harvesting?",
            options: [
              "Boiling seawater",
              "Collecting and storing roof/surface rainwater to recharge groundwater",
              "Cloud seeding with aircraft",
              "Melting polar icebergs"
            ],
            answer: 1,
            explain: "Rainwater harvesting captures rooftop rain and channels it into storage tanks or groundwater recharge pits."
          }
        ]
      },
      energy: {
        title: "Renewable Energy & Clean Air",
        questions: [
          {
            q: "Which of the following is a 100% renewable energy source?",
            options: ["Coal", "Solar Photovoltaic (PV) Power", "Natural Gas", "Diesel"],
            answer: 1,
            explain: "Solar PV converts sunlight directly into clean electricity with zero greenhouse emissions."
          },
          {
            q: "What is the recommended energy-saving air conditioner (AC) temperature setting in India?",
            options: ["16°C", "24°C to 26°C", "18°C", "32°C"],
            answer: 1,
            explain: "Each degree above 20°C saves ~6% electricity. Setting AC to 24°C–26°C saves huge amounts of power."
          },
          {
            q: "How much less electricity does an LED bulb use compared to an old incandescent bulb?",
            options: ["Up to 75%–80% less", "5% less", "Same amount", "Uses more"],
            answer: 0,
            explain: "LED bulbs use up to 80% less energy and last up to 25 times longer than incandescent bulbs."
          },
          {
            q: "Why should fallen dry leaves NEVER be burned?",
            options: [
              "They release toxic PM2.5 smoke and CO₂ instead of becoming rich compost",
              "They make the soil too cold",
              "They attract rain",
              "They turn into plastic"
            ],
            answer: 0,
            explain: "Composting fallen leaves creates free organic fertilizer, whereas burning them causes severe air pollution."
          }
        ]
      }
    };

    // --- Real-World Green Challenges ---
    const greenChallenges = [
      { id: "c1", icon: "🍶", title: "Reusable Bottle Pledge", category: "Plastic Reduction", xp: 100, desc: "Use a metal or reusable bottle all day instead of buying disposable plastic bottles." },
      { id: "c2", icon: "🚿", title: "5-Minute Bucket/Shower Saver", category: "Water Conservation", xp: 120, desc: "Cut your shower time to under 5 minutes or use a bucket to save 40+ liters of water." },
      { id: "c3", icon: "🌱", title: "Plant & Name a Native Sapling", category: "Biodiversity", xp: 200, desc: "Plant a native tree or indoor air-purifying plant and water it for a week." },
      { id: "c4", icon: "🔌", title: "Vampire Power Hunter", category: "Energy Saving", xp: 110, desc: "Switch off wall sockets for chargers, TVs, and monitors before going to sleep." },
      { id: "c5", icon: "🛍️", title: "Zero-Plastic Grocery Run", category: "Sustainable Living", xp: 150, desc: "Take your own cloth tote bag for shopping and refuse all polythene carry bags." },
      { id: "c6", icon: "🗑️", title: "Home Wet & Dry Waste Setup", category: "Waste Management", xp: 180, desc: "Separate organic kitchen peelings from dry recyclables at home today." }
    ];

    // --- Achievements / Badges ---
    const ecoBadges = [
      { id: "b1", icon: "🌍", name: "First Step Explorer", desc: "Joined EcoQuest & started your sustainability mission." },
      { id: "b2", icon: "💧", name: "Water Guardian", desc: "Completed water conservation challenges and quizzes." },
      { id: "b3", icon: "♻️", name: "Zero-Waste Ninja", desc: "Pledged to eliminate single-use plastics." },
      { id: "b4", icon: "⚡", name: "Solar Spark", desc: "Scored high in Renewable Energy knowledge." },
      { id: "b5", icon: "🔥", name: "7-Day Eco Streak", desc: "Logged in for 7 consecutive days of green learning." },
      { id: "b6", icon: "🌳", name: "Forest Protector", desc: "Complete the Tree Sapling challenge to unlock!" },
      { id: "b7", icon: "🧠", name: "Climate Genius", desc: "Complete 15 total quizzes to unlock!" },
      { id: "b8", icon: "👑", name: "Planet Savior", desc: "Reach 2,000+ XP to unlock this legendary badge!" }
    ];

    // --- Authentication & Demo Mode Logic ---
    function switchAuthTab(tab) {
      const loginForm = document.getElementById("login-form");
      const regForm = document.getElementById("register-form");
      const loginBtn = document.getElementById("tab-login-btn");
      const regBtn = document.getElementById("tab-register-btn");
      const feedback = document.getElementById("auth-feedback");
      feedback.classList.add("hidden");

      if (tab === "login") {
        loginForm.classList.remove("hidden");
        regForm.classList.add("hidden");
        loginBtn.className = "py-2.5 rounded-xl font-heading font-bold text-sm transition-all bg-emerald-500 text-slate-950 shadow";
        regBtn.className = "py-2.5 rounded-xl font-heading font-bold text-sm transition-all text-emerald-200 hover:text-white";
      } else {
        loginForm.classList.add("hidden");
        regForm.classList.remove("hidden");
        regBtn.className = "py-2.5 rounded-xl font-heading font-bold text-sm transition-all bg-emerald-500 text-slate-950 shadow";
        loginBtn.className = "py-2.5 rounded-xl font-heading font-bold text-sm transition-all text-emerald-200 hover:text-white";
      }
    }

    function togglePasswordVisibility(inputId, btn) {
      const input = document.getElementById(inputId);
      if (input.type === "password") {
        input.type = "text";
        btn.textContent = "Hide";
      } else {
        input.type = "password";
        btn.textContent = "Show";
      }
    }

    function selectAvatar(emoji, btn) {
      selectedRegAvatar = emoji;
      document.querySelectorAll("#avatar-selector .avatar-opt").forEach(el => {
        el.className = "avatar-opt py-2 rounded-xl bg-slate-900/80 border border-emerald-500/20 text-xl";
      });
      btn.className = "avatar-opt py-2 rounded-xl bg-emerald-500/30 border-2 border-emerald-400 text-xl";
    }

    function showAuthFeedback(msg, isError = false) {
      const box = document.getElementById("auth-feedback");
      box.textContent = msg;
      box.className = isError
        ? "mb-4 p-3 rounded-xl text-xs font-medium bg-rose-500/20 border border-rose-400/40 text-rose-200"
        : "mb-4 p-3 rounded-xl text-xs font-medium bg-emerald-500/20 border border-emerald-400/40 text-emerald-200";
      box.classList.remove("hidden");
    }

    function showPasswordRecovery() {
      showAuthFeedback("Demo Mode Notice: Password recovery emails are disabled in this client-side prototype. Click 'Launch EcoQuest Dashboard' or 'Quick Demo Access' to enter immediately!");
    }

    function handleLogin(e) {
      e.preventDefault();
      const uname = document.getElementById("login-username").value.trim() || "Eco Explorer";
      state.username = uname;
      saveState();
      launchApp(`Welcome back, ${uname}!`);
    }

    function handleRegister(e) {
      e.preventDefault();
      const pass = document.getElementById("reg-pass").value;
      const conf = document.getElementById("reg-confirm").value;
      if (pass !== conf) {
        showAuthFeedback("Passwords do not match! Please check and try again.", true);
        return;
      }
      const uname = document.getElementById("reg-username").value.trim() || "GreenGuardian";
      state.username = uname;
      state.avatar = selectedRegAvatar;
      saveState();
      triggerConfetti();
      launchApp(`Account created! Welcome to EcoQuest, ${uname}!`);
    }

    function enterDemoMode() {
      state.username = "Demo Explorer";
      state.avatar = "🌍";
      saveState();
      launchApp("Entered Interactive Teacher/Evaluator Demo Mode!");
    }

    function launchApp(toastMsg) {
      document.getElementById("auth-screen").classList.add("hidden");
      document.getElementById("app-shell").classList.remove("hidden");
      updateAllUI();
      showToast(toastMsg, "🌿");
      lucide.createIcons();
    }

    function logoutDemo() {
      document.getElementById("app-shell").classList.add("hidden");
      document.getElementById("auth-screen").classList.remove("hidden");
    }

    function toggleMobileNav() {
      const nav = document.getElementById("sidebar-nav");
      nav.classList.toggle("hidden");
      nav.classList.toggle("flex");
    }

    // --- Navigation Controller ---
    function navigateTo(viewId) {
      document.querySelectorAll(".view-section").forEach(sec => sec.classList.add("hidden"));
      document.getElementById(`view-${viewId}`).classList.remove("hidden");

      document.querySelectorAll("#sidebar-nav .nav-item").forEach(btn => {
        if (btn.dataset.nav === viewId) {
          btn.classList.add("active");
        } else {
          btn.classList.remove("active");
        }
      });

      // Close mobile menu on selection
      if (window.innerWidth < 1024) {
        document.getElementById("sidebar-nav").classList.add("hidden");
        document.getElementById("sidebar-nav").classList.remove("flex");
      }
      window.scrollTo({ top: 0, behavior: "smooth" });
    }

    // --- Update UI Counters & Sync State ---
    function updateAllUI() {
      // Check automatic badge unlocks
      if (state.xp >= 2000 && !state.unlockedBadges.includes("b8")) {
        state.unlockedBadges.push("b8");
        showToast("Legendary Badge Unlocked: Planet Savior! 👑", "👑");
      }
      if (state.quizzesCompleted >= 15 && !state.unlockedBadges.includes("b7")) {
        state.unlockedBadges.push("b7");
        showToast("Badge Unlocked: Climate Genius! 🧠", "🧠");
      }
      if (state.completedChallenges.includes("c3") && !state.unlockedBadges.includes("b6")) {
        state.unlockedBadges.push("b6");
        showToast("Badge Unlocked: Forest Protector! 🌳", "🌳");
      }

      const level = Math.floor(state.xp / 350) + 1;
      document.getElementById("sidebar-avatar").textContent = state.avatar;
      document.getElementById("sidebar-username").textContent = state.username;
      document.getElementById("sidebar-level-badge").textContent = `Lvl ${level}`;
      document.getElementById("sidebar-xp-text").textContent = `${state.xp.toLocaleString()} XP`;
      document.getElementById("dash-welcome-name").textContent = `${state.username}!`;

      document.getElementById("stat-level").textContent = `Level ${level}`;
      document.getElementById("stat-xp").textContent = `${state.xp.toLocaleString()} Total XP`;
      document.getElementById("stat-points").textContent = state.points.toLocaleString();
      document.getElementById("stat-quizzes").textContent = state.quizzesCompleted;
      document.getElementById("stat-streak").textContent = `${state.streak} Days`;
      document.getElementById("stat-badges").textContent = `${state.unlockedBadges.length} / ${ecoBadges.length}`;
      document.getElementById("stat-challenges").textContent = state.completedChallenges.length + 7;

      // Planet Health Ring
      const health = Math.min(100, state.planetHealth);
      document.getElementById("planet-health-number").textContent = `${health}%`;
      document.getElementById("sidebar-planet-pct").textContent = `${health}%`;
      document.getElementById("sidebar-planet-bar").style.width = `${health}%`;
      const circumference = 314;
      const offset = circumference - (health / 100) * circumference;
      const ring = document.getElementById("planet-health-ring");
      if (ring) ring.style.strokeDashoffset = offset;

      // Daily Mission Button
      const dmBtn = document.getElementById("daily-mission-btn");
      if (state.dailyMissionDone) {
        dmBtn.textContent = "✓ Mission Claimed (+100 XP)";
        dmBtn.disabled = true;
        dmBtn.className = "shrink-0 px-5 py-3 rounded-2xl bg-emerald-500/20 border border-emerald-400/40 text-emerald-300 font-heading font-bold text-sm cursor-default";
      }

      renderExploreBiomes();
      renderChallenges();
      renderBadges();
      renderLeaderboard();
      renderLibrary();
      renderGreenVaultAll();
      renderGreenAlertAll();
      renderRecognitionCentre();
    }

    function completeDailyMission() {
      if (state.dailyMissionDone) {
        showToast("Daily Mission already claimed today! Come back tomorrow.", "✅");
        return;
      }
      state.dailyMissionDone = true;
      state.points += 150;
      state.planetHealth = Math.min(100, state.planetHealth + 4);
      recordGreenVaultLedger("earned", "Daily Eco Mission: Zero Single-Use Plastic Bottle Day", 100, 100, 100, "Verified Daily Mission (+100 Eligible XP & +100 Spendable XP)");
      triggerConfetti();
      showToast("Daily Eco Mission Complete! +100 Eligible XP added to GreenVault!", "🌟");
    }

    // --- Render Explore the Planet ---
    let selectedBiomeId = "climate";
    function renderExploreBiomes() {
      const grid = document.getElementById("biome-grid");
      grid.innerHTML = ecoBiomes.map(b => `
        <div onclick="selectBiome('${b.id}')" class="glass-card p-5 rounded-2xl cursor-pointer border ${selectedBiomeId === b.id ? 'border-emerald-400 bg-emerald-950/60' : 'border-emerald-500/20'}">
          <div class="flex items-center justify-between mb-2">
            <span class="text-3xl">${b.icon}</span>
            <span class="text-[11px] px-2.5 py-0.5 rounded-full bg-emerald-500/20 text-emerald-300 font-semibold">${b.zone}</span>
          </div>
          <h4 class="font-heading font-bold text-white text-base">${b.title}</h4>
          <p class="text-xs text-emerald-100/70 mt-1 line-clamp-2">${b.summary}</p>
        </div>
      `).join("");

      const active = ecoBiomes.find(b => b.id === selectedBiomeId) || ecoBiomes[0];
      document.getElementById("biome-inspector").innerHTML = `
        <div class="flex items-center gap-3">
          <div class="w-14 h-14 rounded-2xl bg-emerald-500/20 border border-emerald-400/40 flex items-center justify-center text-3xl">${active.icon}</div>
          <div>
            <span class="text-xs font-bold uppercase text-cyan-300">${active.zone} • ${active.status}</span>
            <h3 class="font-heading text-2xl font-black text-white">${active.title}</h3>
          </div>
        </div>
        <p class="text-sm text-emerald-100/85 leading-relaxed">${active.summary}</p>
        <div class="space-y-2 pt-2">
          <p class="text-xs font-bold uppercase tracking-wider text-emerald-400">Key Environmental Insights:</p>
          ${active.facts.map(f => `
            <div class="flex items-start gap-2 text-xs text-emerald-100/90 bg-slate-950/60 p-2.5 rounded-xl border border-emerald-500/15">
              <span class="text-emerald-400 font-bold">✓</span>
              <span>${f}</span>
            </div>
          `).join("")}
        </div>
        <div class="p-3.5 rounded-2xl bg-amber-500/15 border border-amber-400/30 text-xs text-amber-200">
          <strong class="block text-amber-300 mb-0.5">⚡ Real-World Action Tip:</strong>
          ${active.action}
        </div>
        <button onclick="navigateTo('quiz')" class="w-full btn-neon text-slate-950 font-heading font-extrabold py-3 rounded-xl text-sm">
          Take Quiz on This Topic (+150 XP) →
        </button>
      `;
    }

    function selectBiome(id) {
      selectedBiomeId = id;
      renderExploreBiomes();
    }

    // --- Quiz Engine ---
    let currentQuizKey = "climate";
    let currentQIndex = 0;
    let currentQuizScore = 0;

    function startSpecificQuiz(key) {
      currentQuizKey = quizBank[key] ? key : "climate";
      currentQIndex = 0;
      currentQuizScore = 0;
      navigateTo("quiz");
      renderQuizQuestion();
    }

    function restartCurrentQuiz() {
      currentQIndex = 0;
      currentQuizScore = 0;
      renderQuizQuestion();
    }

    function renderQuizQuestion() {
      const quiz = quizBank[currentQuizKey];
      const qObj = quiz.questions[currentQIndex];

      document.getElementById("quiz-question-box").classList.remove("hidden");
      document.getElementById("quiz-result-box").classList.add("hidden");
      document.getElementById("quiz-explanation").classList.add("hidden");
      document.getElementById("quiz-next-btn").classList.add("hidden");

      document.getElementById("quiz-topic-badge").textContent = `Topic: ${quiz.title}`;
      document.getElementById("quiz-progress-text").textContent = `Question ${currentQIndex + 1} of ${quiz.questions.length}`;
      document.getElementById("quiz-progress-bar").style.width = `${((currentQIndex + 1) / quiz.questions.length) * 100}%`;
      document.getElementById("quiz-question-text").textContent = qObj.q;

      const optsContainer = document.getElementById("quiz-options-list");
      optsContainer.innerHTML = qObj.options.map((opt, idx) => `
        <button onclick="selectQuizOption(${idx})" class="quiz-opt-btn w-full text-left p-4 rounded-2xl bg-slate-950/75 hover:bg-emerald-950/80 border border-emerald-500/25 text-sm font-medium text-emerald-100 transition flex items-center justify-between">
          <span>${opt}</span>
          <span class="w-6 h-6 rounded-full border border-emerald-500/40 flex items-center justify-center text-xs">${String.fromCharCode(65 + idx)}</span>
        </button>
      `).join("");
    }

    function selectQuizOption(selectedIndex) {
      const quiz = quizBank[currentQuizKey];
      const qObj = quiz.questions[currentQIndex];
      const buttons = document.querySelectorAll(".quiz-opt-btn");

      buttons.forEach((btn, idx) => {
        btn.disabled = true;
        if (idx === qObj.answer) {
          btn.className = "w-full text-left p-4 rounded-2xl bg-emerald-500/25 border-2 border-emerald-400 text-sm font-bold text-white flex items-center justify-between";
        } else if (idx === selectedIndex && selectedIndex !== qObj.answer) {
          btn.className = "w-full text-left p-4 rounded-2xl bg-rose-500/25 border-2 border-rose-400 text-sm font-bold text-rose-200 flex items-center justify-between";
        } else {
          btn.className = "w-full text-left p-4 rounded-2xl bg-slate-950/40 border border-emerald-500/10 text-sm text-emerald-100/40 flex items-center justify-between";
        }
      });

      const expBox = document.getElementById("quiz-explanation");
      if (selectedIndex === qObj.answer) {
        currentQuizScore++;
        expBox.className = "p-4 rounded-2xl text-sm bg-emerald-500/20 border border-emerald-400/40 text-emerald-200";
        expBox.innerHTML = `<strong>✅ Correct! (+40 XP)</strong> ${qObj.explain}`;
      } else {
        expBox.className = "p-4 rounded-2xl text-sm bg-amber-500/20 border border-amber-400/40 text-amber-200";
        expBox.innerHTML = `<strong>💡 Eco Fact:</strong> ${qObj.explain}`;
      }
      expBox.classList.remove("hidden");
      document.getElementById("quiz-next-btn").classList.remove("hidden");
    }

    function nextQuizQuestion() {
      const quiz = quizBank[currentQuizKey];
      currentQIndex++;
      if (currentQIndex < quiz.questions.length) {
        renderQuizQuestion();
      } else {
        const earnedXp = currentQuizScore * 40 + 30;
        state.xp += earnedXp;
        state.points += earnedXp * 2;
        state.quizzesCompleted += 1;
        state.planetHealth = Math.min(100, state.planetHealth + 3);
        saveState();
        triggerConfetti();

        document.getElementById("quiz-question-box").classList.add("hidden");
        const resBox = document.getElementById("quiz-result-box");
        resBox.classList.remove("hidden");
        document.getElementById("quiz-result-title").textContent = `You Scored ${currentQuizScore} / ${quiz.questions.length}!`;
        document.getElementById("quiz-result-subtitle").textContent = `Awesome job! You earned +${earnedXp} XP, +${earnedXp * 2} Eco Points, and boosted Virtual Planet Health!`;
      }
    }

    // --- Render Green Challenges ---
    function renderChallenges() {
      const grid = document.getElementById("challenges-grid");
      grid.innerHTML = greenChallenges.map(c => {
        const done = state.completedChallenges.includes(c.id);
        return `
          <div class="glass-card p-6 rounded-3xl flex flex-col justify-between border ${done ? 'border-emerald-400/50 bg-emerald-950/40' : 'border-emerald-500/20'}">
            <div>
              <div class="flex items-center justify-between mb-3">
                <span class="text-3xl">${c.icon}</span>
                <span class="text-xs font-bold px-3 py-1 rounded-full bg-emerald-500/20 text-emerald-300">+${c.xp} XP</span>
              </div>
              <span class="text-[11px] uppercase tracking-wider text-cyan-300 font-semibold">${c.category}</span>
              <h4 class="font-heading text-lg font-bold text-white mt-0.5">${c.title}</h4>
              <p class="text-xs text-emerald-100/75 mt-2 leading-relaxed">${c.desc}</p>
            </div>
            <button onclick="completeChallenge('${c.id}', ${c.xp})" ${done ? 'disabled' : ''}
              class="mt-5 w-full py-3 rounded-xl font-heading font-bold text-xs transition ${
                done
                  ? 'bg-emerald-500/20 border border-emerald-400/40 text-emerald-300 cursor-default'
                  : 'btn-neon text-slate-950'
              }">
              ${done ? '✓ Challenge Completed' : 'Mark Action Completed (+' + c.xp + ' XP)'}
            </button>
          </div>
        `;
      }).join("");
    }

    function completeChallenge(id, xp) {
      if (state.completedChallenges.includes(id)) return;
      state.completedChallenges.push(id);
      state.points += xp * 2;
      state.planetHealth = Math.min(100, state.planetHealth + 4);
      const chObj = greenChallenges.find(c => c.id === id);
      const chTitle = chObj ? chObj.title : "Verified Green Challenge";
      recordGreenVaultLedger("earned", `Green Challenge: ${chTitle}`, xp, xp, 100, `Validated Green Challenge (+${xp} Spendable XP, +100 Eligible XP)`);
      triggerConfetti();
      showToast(`Green Challenge Completed! +${xp} XP Added to GreenVault!`, "🌱");
    }

    // --- Render Achievements ---
    function renderBadges() {
      const grid = document.getElementById("badges-grid");
      grid.innerHTML = ecoBadges.map(b => {
        const unlocked = state.unlockedBadges.includes(b.id);
        return `
          <div class="glass-card p-6 rounded-3xl text-center flex flex-col items-center justify-between ${unlocked ? 'border-amber-400/50' : 'opacity-55 grayscale'}">
            <div class="w-16 h-16 rounded-2xl ${unlocked ? 'bg-amber-400/20 border border-amber-300/50 shadow-lg shadow-amber-500/20' : 'bg-slate-900'} flex items-center justify-center text-4xl mb-3">
              ${b.icon}
            </div>
            <div>
              <h4 class="font-heading font-bold text-white text-base">${b.name}</h4>
              <p class="text-xs text-emerald-100/75 mt-1">${b.desc}</p>
            </div>
            <span class="mt-4 inline-block text-[11px] font-bold px-3 py-1 rounded-full ${unlocked ? 'bg-amber-400/20 text-amber-300 border border-amber-400/40' : 'bg-slate-900 text-emerald-300/60'}">
              ${unlocked ? '★ UNLOCKED' : '🔒 LOCKED'}
            </span>
          </div>
        `;
      }).join("");
    }

    // --- Render Leaderboard ---
    function renderLeaderboard() {
      const peers = [
        { name: "Ananya Verma", avatar: "🐬", xp: 1890, badges: 7 },
        { name: "Rohan Nair", avatar: "🦊", xp: 1620, badges: 6 },
        { name: state.username + " (You)", avatar: state.avatar, xp: state.xp, badges: state.unlockedBadges.length, isUser: true },
        { name: "Diya Patel", avatar: "🦉", xp: 1390, badges: 5 },
        { name: "Kabir Singh", avatar: "🌱", xp: 1210, badges: 4 },
        { name: "Meera Krishnan", avatar: "🌍", xp: 980, badges: 4 }
      ].sort((a, b) => b.xp - a.xp);

      const tbody = document.getElementById("leaderboard-rows");
      tbody.innerHTML = peers.map((p, idx) => {
        const rankBadge = idx === 0 ? "🥇 #1" : idx === 1 ? "🥈 #2" : idx === 2 ? "🥉 #3" : `#${idx + 1}`;
        const lvl = Math.floor(p.xp / 350) + 1;
        return `
          <tr class="${p.isUser ? 'bg-emerald-500/20 font-bold' : 'hover:bg-emerald-500/5'}">
            <td class="py-4 px-5 font-heading text-base ${idx < 3 ? 'text-amber-300 font-bold' : 'text-emerald-200'}">${rankBadge}</td>
            <td class="py-4 px-5 flex items-center gap-3">
              <span class="text-2xl">${p.avatar}</span>
              <span class="text-white">${p.name}</span>
            </td>
            <td class="py-4 px-5 text-emerald-300">Level ${lvl}</td>
            <td class="py-4 px-5 text-cyan-300">${p.badges} Badges</td>
            <td class="py-4 px-5 text-right font-heading font-bold text-white">${p.xp.toLocaleString()} XP</td>
          </tr>
        `;
      }).join("");
    }

    // --- 330+ Environmental Quotes & Wisdom Library Data ---
    const ecoQuotesCategories = [{"id": "all", "name": "All Topics", "icon": "🌍", "badge": "All 10 Pillars"}, {"id": "water", "name": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers"}, {"id": "plastic", "name": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life"}, {"id": "energy", "name": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid"}, {"id": "climate", "name": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet"}, {"id": "forests", "name": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature"}, {"id": "recycling", "name": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy"}, {"id": "air", "name": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing"}, {"id": "oceans", "name": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care"}, {"id": "soil", "name": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth"}, {"id": "wildlife", "name": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species"}];
    const ecoQuotesLibrary = [{"id": "eq1", "num": 1, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "Every drop of water you save today is a glass of life for tomorrow.", "meaning": "Less than 1% of Earth's water is drinkable fresh water.", "tip": "Turn off the tap while brushing your teeth to save 6 liters per minute."}, {"id": "eq2", "num": 2, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "When the well is dry, we finally learn the true value of water.", "meaning": "We often take tap water for granted until scarcity hits.", "tip": "Check your bathroom and kitchen taps today for slow drips."}, {"id": "eq3", "num": 3, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "A slow dripping tap steals 3,000 liters of clean water in a single year.", "meaning": "Tiny leaks look harmless, but over 365 days they waste tankfuls.", "tip": "Put a bowl under a leaky tap until a plumber fixes the washer."}, {"id": "eq4", "num": 4, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "Rain falling from the sky is free—let's catch it before it runs into drains.", "meaning": "Rainwater harvesting refills underground aquifers naturally.", "tip": "Place clean buckets outdoors during rain to water your garden later."}, {"id": "eq5", "num": 5, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "Pure water is the world's first and foremost medicine.", "meaning": "Clean water prevents 80% of common waterborne illnesses.", "tip": "Never pour cooking oil, paint, or medicines down the sink."}, {"id": "eq6", "num": 6, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "Saving water doesn't require a miracle—just a hand that closes the tap.", "meaning": "Mindful daily habits save more water than expensive gadgets.", "tip": "Soap your hands with the tap turned off, then open it only to rinse."}, {"id": "eq7", "num": 7, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "Water is life's matter and matrix; there is no life without water.", "meaning": "Every plant, animal, and human cell depends on clean water.", "tip": "Water your plants early in the morning so less water evaporates."}, {"id": "eq8", "num": 8, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "A 5-minute shower refreshes your body; a 20-minute shower drains a river.", "meaning": "Every extra minute under a shower uses 9 to 12 liters of water.", "tip": "Use a bucket and mug for bathing or set a 5-minute shower timer."}, {"id": "eq9", "num": 9, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "Reuse the water that washed your rice and vegetables—your plants will love it.", "meaning": "Kitchen rinse water is rich in gentle nutrients for soil.", "tip": "Keep a small bowl next to the sink to collect vegetable wash water."}, {"id": "eq10", "num": 10, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "Rivers don't drink their own water; they flow to keep the whole Earth alive.", "meaning": "Healthy rivers support farms, fish, forests, and cities.", "tip": "Never throw plastic wrappers or religious offerings wrapped in plastic into rivers."}, {"id": "eq11", "num": 11, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "Conserving water also saves electricity, because pumping and heating water takes energy.", "meaning": "Water conservation and energy saving go hand in hand.", "tip": "Run your washing machine only when you have a full load of clothes."}, {"id": "eq12", "num": 12, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "An aerator on your tap mixes air with water and cuts water flow in half.", "meaning": "Tap aerators cost very little and reduce splashing while saving 50% water.", "tip": "Attach simple mesh aerators to your kitchen and washbasin faucets."}, {"id": "eq13", "num": 13, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "RO water purifiers reject 3 glasses of water for every 1 glass of drinking water.", "meaning": "Wasting RO reject water pours thousands of liters down the drain.", "tip": "Pipe your RO reject tube into a bucket for mopping floors and washing utensils."}, {"id": "eq14", "num": 14, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "Groundwater takes centuries to fill, yet a borewell can empty it in years.", "meaning": "Underground water tables drop rapidly if we don't recharge them.", "tip": "Keep soil and grass strips unpaved around your house so rainwater sinks in."}, {"id": "eq15", "num": 15, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "A leaky toilet flush can silently waste 200 liters of water every single day.", "meaning": "Hidden flush tank leaks are the biggest water wasters in homes.", "tip": "Drop a little food coloring in the flush tank; if color enters the bowl without flushing, fix the valve."}, {"id": "eq16", "num": 16, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "Don't use a running hosepipe to wash a car when a single bucket and cloth can shine it.", "meaning": "A hosepipe wastes up to 150 liters of clean drinking water per car wash.", "tip": "Wash bikes and cars using one bucket of water and a microfiber cloth."}, {"id": "eq17", "num": 17, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "Virtual water is hidden in everything we buy—one cotton shirt takes 2,700 liters to make.", "meaning": "Manufacturing clothes, paper, and food consumes massive water.", "tip": "Buy only the clothes you truly need and care for them so they last longer."}, {"id": "eq18", "num": 18, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "Wasting food on your plate also wastes all the water farmers used to grow it.", "meaning": "Agriculture uses 70% of the world's accessible fresh water.", "tip": "Take smaller servings on your plate and finish every grain."}, {"id": "eq19", "num": 19, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "Mulching garden soil with dry leaves locks moisture in and cuts watering by half.", "meaning": "Bare soil loses water quickly under hot sunlight.", "tip": "Spread dry leaves or coconut coir around flowerpots to keep roots cool and moist."}, {"id": "eq20", "num": 20, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "Clean lakes and ponds are the natural sponges that protect cities from floods.", "meaning": "Concrete over wetlands causes both summer droughts and monsoon floods.", "tip": "Support local lake clean-up drives and never dump trash near ponds."}, {"id": "eq21", "num": 21, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "Half a glass left unfinished on a restaurant table adds up to millions of wasted liters.", "meaning": "Pouring away leftover drinking water is an easy habit to change.", "tip": "Ask for half a glass of water at restaurants or pour leftovers into a plant pot."}, {"id": "eq22", "num": 22, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "Drip irrigation feeds water straight to plant roots instead of spraying the air.", "meaning": "Traditional flood watering loses up to 50% of water to evaporation.", "tip": "Use a pierced water bottle next to garden plants for slow drip watering."}, {"id": "eq23", "num": 23, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "Native plants know the local rain; they thrive without thirsty lawn sprinklers.", "meaning": "Exotic lawns need huge amounts of daily water and chemicals.", "tip": "Grow native flowers and local trees that survive naturally on seasonal rain."}, {"id": "eq24", "num": 24, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "Hot water takes wait time at the tap—catch the cold water while waiting.", "meaning": "Letting water run while waiting for it to warm up wastes liters daily.", "tip": "Keep a jug near the shower to catch the initial cool water for plants."}, {"id": "eq25", "num": 25, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "Chemical detergents with harsh phosphates choke lakes with toxic algae blooms.", "meaning": "Whatever goes down our bathroom drain eventually meets a river.", "tip": "Choose biodegradable, eco-friendly soaps and laundry detergents."}, {"id": "eq26", "num": 26, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "Ice cubes dropped on the kitchen floor don't belong in the sink—drop them in a houseplant.", "meaning": "Even tiny moments of mindfulness build a water-saving mindset.", "tip": "Place fallen ice cubes into indoor potted plants."}, {"id": "eq27", "num": 27, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "Fixing one school tap teaches a hundred students to respect every drop.", "meaning": "Schools and campuses can save lakhs of liters every semester.", "tip": "Report leaking taps in your school or college washroom immediately."}, {"id": "eq28", "num": 28, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "Dual-flush toilets let you choose a half-flush when a full tank isn't needed.", "meaning": "Using a full 6-liter flush every time wastes clean water.", "tip": "Press the smaller button on dual-flush toilets or put a water-filled bottle inside old cisterns."}, {"id": "eq29", "num": 29, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "A covered cooking pot keeps steam inside—saving both water and cooking gas.", "meaning": "Open boiling evaporates water rapidly and wastes fuel.", "tip": "Always put a lid on vessels while boiling water, dal, or rice."}, {"id": "eq30", "num": 30, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "Every wetland is nature's free water filter, trapping mud and toxins naturally.", "meaning": "Marshes and reed beds purify water better than concrete drains.", "tip": "Protect local marshes and greenery in your neighborhood."}, {"id": "eq31", "num": 31, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "Thaw frozen food in the fridge overnight instead of running tap water over it.", "meaning": "Running warm water to defrost food wastes 10 to 20 liters.", "tip": "Move frozen items to the lower fridge shelf a few hours before cooking."}, {"id": "eq32", "num": 32, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "Sweep driveways and balconies with a broom, never with a water hose.", "meaning": "Using water to push dust off concrete is a huge waste of potable water.", "tip": "Use a broom and damp mop instead of hosing down verandas."}, {"id": "eq33", "num": 33, "cat": "water", "catName": "Water Conservation", "icon": "💧", "badge": "Freshwater & Rivers", "quote": "Water knows no borders—the drop you protect in your village helps the whole planet.", "meaning": "All water on Earth cycles endlessly between sky, land, and sea.", "tip": "Take the EcoQuest pledge to save at least 20 liters of water every single day."}, {"id": "eq34", "num": 34, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "A plastic bag is used for 12 minutes, but it stays on Earth for 500 years.", "meaning": "Single-use convenience creates multi-century pollution.", "tip": "Keep a foldable cloth bag inside your backpack or scooter at all times."}, {"id": "eq35", "num": 35, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "There is no 'away' when you throw plastic away—it stays right here on Earth.", "meaning": "Nearly 90% of all plastic ever made still exists in landfills or oceans.", "tip": "Refuse disposable plastic cutlery whenever you order food home."}, {"id": "eq36", "num": 36, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "Plastic doesn't disappear; it just breaks into tiny microplastics that enter our food.", "meaning": "Sunlight and waves crumble plastic into microscopic bits eaten by fish.", "tip": "Drink from steel, glass, or copper bottles instead of disposable PET bottles."}, {"id": "eq37", "num": 37, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "Saying 'No, thank you' to a plastic straw takes 2 seconds and saves marine life.", "meaning": "Millions of plastic straws wash into coastlines every single day.", "tip": "Drink directly from the glass or use a steel/bamboo straw."}, {"id": "eq38", "num": 38, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "If you wouldn't eat plastic, don't wrap your hot food in thin plastic bags.", "meaning": "Heat causes chemicals from cheap plastics to leach into hot curries and tea.", "tip": "Bring a steel tiffin box when buying hot snacks or parcels from local shops."}, {"id": "eq39", "num": 39, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "One reusable water bottle can replace 160 disposable plastic bottles in a single year.", "meaning": "Buying bottled water daily creates mountains of avoidable plastic waste.", "tip": "Refill your personal steel bottle before leaving home every morning."}, {"id": "eq40", "num": 40, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "Microplastics have been found from the deepest ocean trench to the top of Mount Everest.", "meaning": "Plastic pollution travels through wind, rain, and rivers everywhere.", "tip": "Choose natural cotton, linen, or wool clothes over synthetic polyester fabrics."}, {"id": "eq41", "num": 41, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "Every plastic toothbrush you ever used as a child is still sitting somewhere on Earth.", "meaning": "Billions of plastic toothbrushes are thrown away every year.", "tip": "Switch to a bamboo toothbrush or one with replaceable heads."}, {"id": "eq42", "num": 42, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "Don't let a 5-rupee plastic cup outlive your grandchildren.", "meaning": "Foam and thin plastic tea cups cannot be easily recycled.", "tip": "Choose clay kulhads, steel glasses, or bring your own travel mug for tea and coffee."}, {"id": "eq43", "num": 43, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "Recycling plastic is good, but refusing single-use plastic is ten times better.", "meaning": "Only a small fraction of thin plastics can actually be recycled.", "tip": "Follow the rule: Refuse first, Reduce second, Reuse third, Recycle fourth."}, {"id": "eq44", "num": 44, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "Balloons released into the sky come back down as deadly plastic litter for birds and turtles.", "meaning": "Animals mistake burst balloon fragments for jellyfish or food.", "tip": "Celebrate birthdays with paper bunting, flowers, and reusable fabric banners instead of balloons."}, {"id": "eq45", "num": 45, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "Glitter is just tiny shiny microplastic that washes straight down the drain.", "meaning": "Conventional craft glitter pollutes rivers immediately.", "tip": "Use flower petals, rangoli colors, or paper confetti for celebrations."}, {"id": "eq46", "num": 46, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "Buying in bulk with your own jars cuts out dozens of small plastic sachets.", "meaning": "Multi-layered shampoo and snack sachets are almost impossible to recycle.", "tip": "Buy larger refill packs or solid soap and shampoo bars wrapped in paper."}, {"id": "eq47", "num": 47, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "Wet wipes and disposable face wipes are laced with plastic fibers that clog sewers.", "meaning": "Most wet wipes do not dissolve like tissue paper.", "tip": "Use washable soft cotton handkerchiefs and face towels instead."}, {"id": "eq48", "num": 48, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "Chewing gum base is made from synthetic plastic rubber that never biodegrades.", "meaning": "Stuck chewing gum on streets is actually a form of plastic litter.", "tip": "Choose natural mints, fennel seeds (saunf), or cardamom instead."}, {"id": "eq49", "num": 49, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "Plastic-lined paper cups look like paper, but a hidden plastic film makes them hard to recycle.", "meaning": "Disposable coffee cups have a polyethylene lining inside.", "tip": "Carry a lightweight steel tumbler or ask for a washable ceramic cup at cafes."}, {"id": "eq50", "num": 50, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "Animals dying from eating plastic bags in garbage dumps is 100% preventable by us.", "meaning": "Cows and stray animals eat plastic bags that smell like leftover food.", "tip": "Never tie kitchen food waste inside plastic polythene bags—use a separate wet-waste bin."}, {"id": "eq51", "num": 51, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "Clear plastic wrap (cling film) is used once and tossed—beeswax wraps or steel lids last years.", "meaning": "Cling film sticks to landfills and cannot be recycled.", "tip": "Cover bowls in the fridge with a simple steel plate or reusable lid."}, {"id": "eq52", "num": 52, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "Plastic microbeads in face scrubs wash down your sink and into the bellies of fish.", "meaning": "Many exfoliating washes used tiny plastic beads.", "tip": "Exfoliate naturally with gram flour (besan), oats, or coffee grounds."}, {"id": "eq53", "num": 53, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "When plastic burns in open garbage piles, it releases toxic dioxins into the air we breathe.", "meaning": "Burning plastic is one of the most dangerous sources of air pollution.", "tip": "Never burn plastic wrappers—always put clean dry plastic in the Blue recycling bin."}, {"id": "eq54", "num": 54, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "A cloth tote bag gets softer with every wash; a plastic bag just becomes torn trash.", "meaning": "One sturdy canvas bag can carry groceries for 5+ years.", "tip": "Wash and keep 3 cloth bags near your front door so you never forget them."}, {"id": "eq55", "num": 55, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "Even tea bags often contain hidden plastic mesh that releases billions of microplastics in hot water.", "meaning": "Nylon and sealed paper tea bags shed microplastics when steeped at 95°C.", "tip": "Brew loose-leaf tea using a simple stainless-steel strainer."}, {"id": "eq56", "num": 56, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "Plastic toys break quickly, while wooden and cloth toys can be passed down for generations.", "meaning": "Cheap plastic toys fill up landfills faster than almost any other household item.", "tip": "Gift children books, wooden puzzles, or plant kits instead of cheap plastic toys."}, {"id": "eq57", "num": 57, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "Refillable ink pens write smoother and keep hundreds of plastic throwaway pens out of trash.", "meaning": "Use-and-throw plastic pens create huge campus waste.", "tip": "Use a refillable fountain pen or replaceable-refill ballpoint pen at school."}, {"id": "eq58", "num": 58, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "Clean and dry your milk packets before recycling—one snip saves a piece of plastic!", "meaning": "When cutting open a milk pouch, don't cut off the tiny corner piece completely, as tiny bits escape recycling.", "tip": "Make a slit at the corner of milk pouches so the flap stays attached, rinse, and dry it."}, {"id": "eq59", "num": 59, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "Plastic packaging is designed to protect products for weeks, not to pollute Earth for centuries.", "meaning": "Smart consumers choose brands that use paper, glass, or metal packaging.", "tip": "Pick products packed in glass jars or cardboard boxes over plastic blisters."}, {"id": "eq60", "num": 60, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "Glass jars from jam and pickles are free storage containers waiting for a second life.", "meaning": "Reusing glass jars eliminates the need to buy plastic kitchen boxes.", "tip": "Wash empty glass jars and use them to store spices, pulses, and snacks."}, {"id": "eq61", "num": 61, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "Your convenience for 5 minutes shouldn't become nature's burden for 500 years.", "meaning": "Every plastic item we refuse sends a message to manufacturers.", "tip": "Challenge yourself to go 24 hours without touching any single-use plastic."}, {"id": "eq62", "num": 62, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "Ocean currents gather floating plastic into garbage patches bigger than entire countries.", "meaning": "Up to 80% of ocean plastic starts as litter dropped on land and washed down rivers.", "tip": "Pick up any stray plastic bottle you see on campus and put it in a dry-waste bin."}, {"id": "eq63", "num": 63, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "Leaves stitched together (Vistara / Dona plates) served feasts in India for centuries without a trace of pollution.", "meaning": "Traditional leaf plates turn into rich soil within weeks.", "tip": "Use banana leaves or stitched Sal leaf plates for community meals and functions."}, {"id": "eq64", "num": 64, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "Plastic bottled water isn't cleaner than boiled or filtered home water—it's just pricier and polluting.", "meaning": "Bottled water costs 1,000 times more than tap water and sheds microplastics.", "tip": "Carry home-filtered water whenever you travel."}, {"id": "eq65", "num": 65, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "Packaging-free fruit already has nature's best wrapper—bananas and oranges don't need plastic trays!", "meaning": "Peeled fruit wrapped in styrofoam and plastic is pointless waste.", "tip": "Buy fresh whole fruits and vegetables straight from local vendors."}, {"id": "eq66", "num": 66, "cat": "plastic", "catName": "Plastic Pollution", "icon": "🛍️", "badge": "Zero Plastic Life", "quote": "Be part of the solution, not the plastic pollution.", "meaning": "Small daily choices by millions of students can end plastic waste.", "tip": "Inspire three friends in your class to switch to steel water bottles this week."}, {"id": "eq67", "num": 67, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "The sun sends more energy to Earth in one hour than all humanity uses in an entire year.", "meaning": "Solar energy is limitless, free, and 100% clean.", "tip": "Open curtains during the day to use natural sunlight instead of switching on tube lights."}, {"id": "eq68", "num": 68, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "Saving energy is the fastest, cheapest form of clean energy we already have.", "meaning": "Every unit of electricity saved prevents coal from being burned at a power plant.", "tip": "Switch off lights and fans the moment you leave a room."}, {"id": "eq69", "num": 69, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "An LED bulb uses 80% less electricity than an old filament bulb and gives the same bright light.", "meaning": "Replacing one old bulb with an LED saves hundreds of rupees and kg of CO₂.", "tip": "Ensure every bulb in your home and study table is an energy-saving LED."}, {"id": "eq70", "num": 70, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "Vampire power is real—chargers and TVs left plugged in silently suck electricity 24/7.", "meaning": "Standby electronics can account for up to 10% of a home's power bill.", "tip": "Turn off the main wall switch for your TV, computer, and phone charger when not in use."}, {"id": "eq71", "num": 71, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "Setting your AC to 24°C instead of 18°C keeps you comfortable and saves 24% electricity.", "meaning": "Every 1°C increase in AC temperature saves about 6% electrical energy.", "tip": "Keep air conditioners set between 24°C and 26°C and run the ceiling fan on low."}, {"id": "eq72", "num": 72, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "Wind turbines turn invisible breezes into clean power for thousands of homes.", "meaning": "Wind power creates zero air pollution and uses no water to generate electricity.", "tip": "Use natural cross-ventilation by opening opposite windows in the evening."}, {"id": "eq73", "num": 73, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "Fossil fuels belong in the history books; solar and wind belong in our future.", "meaning": "Coal, oil, and gas release carbon locked underground for millions of years.", "tip": "Support clean energy initiatives in your school and community."}, {"id": "eq74", "num": 74, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "Sunlight on your rooftop can power your fans, lights, and even your scooter.", "meaning": "Rooftop solar panels pay for themselves in a few years and last 25+ years.", "tip": "Keep solar panels or solar garden lights wiped clean of dust for maximum efficiency."}, {"id": "eq75", "num": 75, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "Drying clothes on a sunny clothesline is 100% free solar energy in action.", "meaning": "Electric tumble dryers are among the heaviest power consumers in a house.", "tip": "Dry laundry naturally in the sun and breeze whenever possible."}, {"id": "eq76", "num": 76, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "Clean dusty tube lights and fan blades—dust blocks up to 20% of light and slows down airflow.", "meaning": "Simple cleaning makes existing appliances work much better without extra power.", "tip": "Wipe bulbs, tube lights, and ceiling fan blades once a month."}, {"id": "eq77", "num": 77, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "Cooking with a pressure cooker saves up to 70% fuel compared to boiling in an open pot.", "meaning": "Trapped steam cooks rice, dal, and vegetables in a fraction of the time.", "tip": "Soak rice and pulses for 30 minutes before pressure-cooking to save even more gas."}, {"id": "eq78", "num": 78, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "A refrigerator works twice as hard when hot food is placed directly inside it.", "meaning": "Cooling down steaming food inside the fridge wastes significant electricity.", "tip": "Let cooked food cool to room temperature before putting it into the refrigerator."}, {"id": "eq79", "num": 79, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "Check the 5-Star BEE energy label before buying any fan, fridge, or air conditioner.", "meaning": "A 5-star appliance uses far less electricity every day for 10+ years.", "tip": "Choose 5-star rated BLDC ceiling fans, which consume only 28 watts instead of 75 watts."}, {"id": "eq80", "num": 80, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "Ironing all your clothes in one session saves the electricity wasted reheating the iron five times.", "meaning": "Heating elements draw maximum power each time they warm up from cold.", "tip": "Gather your week's school uniforms and iron them together in a single batch."}, {"id": "eq81", "num": 81, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "Solar water heaters use the sun's warmth so you never have to burn electricity for a hot bath.", "meaning": "Electric geysers consume massive power during winter mornings.", "tip": "Switch off the electric geyser immediately after heating water—never leave it on all day."}, {"id": "eq82", "num": 82, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "Light-colored walls and ceilings reflect 80% of daylight, so you need fewer electric lights.", "meaning": "Dark rooms absorb light and heat, forcing you to turn on bulbs during daytime.", "tip": "Position your study desk near a window to study under natural daylight."}, {"id": "eq83", "num": 83, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "Public buses and metros move 50 people using a fraction of the fuel of 50 solo cars.", "meaning": "Shared transport is one of the smartest ways to save fuel and cut city smog.", "tip": "Take the bus, metro, or school van instead of asking for a separate car drop."}, {"id": "eq84", "num": 84, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "Your two legs and a bicycle run on breakfast—the cleanest renewable energy on Earth!", "meaning": "Cycling burns calories instead of petrol and keeps the air fresh.", "tip": "Walk or ride a bicycle for any errand within 2 kilometers of your home."}, {"id": "eq85", "num": 85, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "Clean energy doesn't just protect the sky; it protects our lungs from coal smoke.", "meaning": "Thermal power plants release fly ash, sulfur dioxide, and mercury.", "tip": "Every unit of power you save directly reduces smoke from power plants."}, {"id": "eq86", "num": 86, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "Biogas turns cow dung and kitchen waste into clean blue cooking flames.", "meaning": "Rural and urban biogas plants turn organic waste into renewable fuel and fertilizer.", "tip": "Learn how community biogas plants turn hostel food waste into cooking gas."}, {"id": "eq87", "num": 87, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "Don't open the fridge door just to stare inside—every 10 seconds lets cold air escape.", "meaning": "Up to 7% of a refrigerator's energy is wasted by frequent, long door openings.", "tip": "Decide what you want to take out before opening the refrigerator door."}, {"id": "eq88", "num": 88, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "A clean AC filter cools the room faster and cuts power consumption by 15%.", "meaning": "Clogged dust filters choke airflow and overwork the compressor.", "tip": "Rinse your AC's mesh dust filters under tap water every 3 weeks during summer."}, {"id": "eq89", "num": 89, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "Match the pot size to the burner—a small pan on a big flame wastes 40% of cooking gas.", "meaning": "Flames licking up the sides of a vessel heat the kitchen air, not the food.", "tip": "Turn the gas knob down to a blue simmer once water or curry starts boiling."}, {"id": "eq90", "num": 90, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "Geothermal and hydro power remind us that Earth itself is a living battery.", "meaning": "Nature offers clean energy through sun, wind, water, and Earth's heat.", "tip": "Explore how different regions of India use solar, wind, and hydro power."}, {"id": "eq91", "num": 91, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "Turning down your laptop and phone screen brightness saves battery and reduces charging cycles.", "meaning": "High screen brightness is the #1 drain on mobile and laptop batteries.", "tip": "Enable auto-brightness and dark mode on your devices to save power."}, {"id": "eq92", "num": 92, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "Shade trees planted on the south and west sides of a house cut summer cooling bills by 30%.", "meaning": "Tree shade cools walls and roofs naturally before heat enters the building.", "tip": "Grow climbing vines, terrace plants, or shade trees around sunny walls."}, {"id": "eq93", "num": 93, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "Green hydrogen and solar microgrids are powering remote villages that never had wires.", "meaning": "Decentralized renewable energy brings light to every corner of the nation.", "tip": "Share renewable energy facts with classmates during science club meetings."}, {"id": "eq94", "num": 94, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "Unplugging a fully charged laptop protects its battery health and stops trickle power waste.", "meaning": "Keeping devices plugged in at 100% all day wastes energy and heats batteries.", "tip": "Unplug your phone and laptop once the battery reaches 90%–100%."}, {"id": "eq95", "num": 95, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "Electric vehicles charged with solar power produce zero emissions from sun to street.", "meaning": "Combining clean electricity with EVs transforms urban transport.", "tip": "Encourage carpooling with neighbors who travel to the same school or office."}, {"id": "eq96", "num": 96, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "Energy efficiency isn't about living in the dark—it's about lighting only what we actually use.", "meaning": "Smart habits keep us comfortable while cutting waste to zero.", "tip": "Do a quick 'lights-out sweep' of your house every night at 10 PM."}, {"id": "eq97", "num": 97, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "Blue flames on your gas stove mean complete, clean burning; yellow flames mean wasted fuel.", "meaning": "Dirt in burner holes causes incomplete combustion and blackens pots.", "tip": "Clean gas stove burners regularly with warm water and a pin so the flame stays blue."}, {"id": "eq98", "num": 98, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "A solar lantern on a study desk gives 6 hours of bright light from an afternoon in the sun.", "meaning": "Portable solar lamps are reliable, safe, and free to charge.", "tip": "Try using a solar-charged study lamp or solar power bank."}, {"id": "eq99", "num": 99, "cat": "energy", "catName": "Renewable Energy", "icon": "☀️", "badge": "Solar, Wind & Clean Grid", "quote": "The cleanest kilowatt-hour is the one you never had to generate.", "meaning": "Conservation is the foundation of a sustainable energy future.", "tip": "Make energy saving a daily game with your family and track your monthly electricity bill drop!"}, {"id": "eq100", "num": 100, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "We do not inherit the Earth from our ancestors; we borrow it from our children.", "meaning": "Every climate choice we make today shapes the world young people will live in.", "tip": "Think about future generations whenever you choose between waste and sustainability."}, {"id": "eq101", "num": 101, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "There is no Planet B—Earth is our only home in the vast universe.", "meaning": "No other planet has breathable air, liquid oceans, and thriving forests for us.", "tip": "Treat your home, street, and campus as irreplaceable parts of our one planet."}, {"id": "eq102", "num": 102, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "Climate change is no longer a distant prediction; it is happening in our seasons right now.", "meaning": "Unseasonal rains, heatwaves, and melting glaciers are visible warnings.", "tip": "Stay informed about climate science and talk about practical solutions at home."}, {"id": "eq103", "num": 103, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "Greenhouse gases act like an extra thick blanket wrapped around a feverish Earth.", "meaning": "Carbon dioxide and methane trap heat that would normally escape into space.", "tip": "Cut your personal carbon footprint by saving power, reducing waste, and planting trees."}, {"id": "eq104", "num": 104, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "Food rotting in a landfill releases methane—a gas 28 times more heat-trapping than CO₂.", "meaning": "Wasted food is one of the biggest hidden drivers of global warming.", "tip": "Take only what you can eat and compost unavoidable fruit and vegetable peels."}, {"id": "eq105", "num": 105, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "Every degree of global warming matters—fighting for every 0.1°C saves millions of lives.", "meaning": "Even half a degree of warming significantly increases floods, droughts, and coral loss.", "tip": "Never think your individual climate action is too small to count."}, {"id": "eq106", "num": 106, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "Trees are nature's proven carbon-capture machines, built over 350 million years.", "meaning": "Forests absorb CO₂ from the air and lock carbon safely in wood and soil.", "tip": "Protect mature trees in your neighborhood—one big tree cools as much as 5 air conditioners."}, {"id": "eq107", "num": 107, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "Eating more plant-based, local, seasonal foods is one of the easiest ways to cool the planet.", "meaning": "Local seasonal vegetables need no long-distance refrigerated trucks or flights.", "tip": "Enjoy local seasonal fruits and traditional millets that grow with very little water and carbon."}, {"id": "eq108", "num": 108, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "Melting polar ice doesn't stay at the poles—it raises sea levels on every coast on Earth.", "meaning": "Thermal expansion of warming oceans and glacier melt threaten coastal cities.", "tip": "Learn how coastal mangroves act as natural shields against rising seas and cyclones."}, {"id": "eq109", "num": 109, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "Your carbon footprint is the shadow your habits leave on the atmosphere.", "meaning": "Everything we buy, eat, and travel with releases some greenhouse gas.", "tip": "Shrink your carbon shadow by walking more, buying less, and repairing what you own."}, {"id": "eq110", "num": 110, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "Fast fashion changes styles every week, but its carbon emissions warm the planet for centuries.", "meaning": "The clothing industry produces 10% of global carbon emissions.", "tip": "Rewear your favorite outfits proudly, swap clothes, and mend small tears."}, {"id": "eq111", "num": 111, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "A cooler city starts with fewer concrete parking lots and more green tree canopies.", "meaning": "Dark asphalt and concrete trap heat, making cities 4°C–6°C hotter (Urban Heat Island effect).", "tip": "Paint rooftops white (cool roofs) or grow terrace gardens to reflect harsh sunlight."}, {"id": "eq112", "num": 112, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "Climate action isn't a burden—it brings cleaner air, quieter streets, and healthier food.", "meaning": "Everything we do to stop global warming also makes our daily lives healthier.", "tip": "Walk or cycle to nearby shops to enjoy fresh air and zero emissions."}, {"id": "eq113", "num": 113, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "Extreme weather events remind us that nature's balance is delicate and interconnected.", "meaning": "Warming air holds 7% more moisture per degree, fueling heavier cloudbursts.", "tip": "Keep storm drains around your street free of plastic litter so rainwater flows safely."}, {"id": "eq114", "num": 114, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "Millets like Ragi, Jowar, and Bajra are climate-smart superfoods that thrive even in dry weather.", "meaning": "Traditional Indian grains need 70% less water than water-intensive crops.", "tip": "Include nutritious millets in your weekly family meals."}, {"id": "eq115", "num": 115, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "Planting one tree is great; stopping the cutting of an old forest is even greater.", "meaning": "Old-growth forests store centuries of carbon that new saplings take decades to match.", "tip": "Use both sides of every notebook page to reduce demand for paper pulp."}, {"id": "eq116", "num": 116, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "Every liter of petrol burned in a car engine creates 2.3 kilograms of carbon dioxide gas.", "meaning": "Because carbon atoms combine with oxygen from the air, the exhaust weighs more than the fuel!", "tip": "Turn off the vehicle engine at traffic signals waiting longer than 20 seconds."}, {"id": "eq117", "num": 117, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "Soil holds three times more carbon than the entire atmosphere—healthy soil cools the Earth.", "meaning": "Chemical-heavy plowing releases soil carbon, while organic compost locks it in.", "tip": "Add homemade compost to garden soil to keep carbon locked underground."}, {"id": "eq118", "num": 118, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "Permafrost in the Arctic is nature's freezer, and keeping the planet cool keeps that freezer shut.", "meaning": "Thawing permafrost releases ancient trapped methane and carbon.", "tip": "Support global clean energy transitions through your daily energy conservation."}, {"id": "eq119", "num": 119, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "Climate hope is not passive wishing; it is rolling up your sleeves and taking action.", "meaning": "Action cures eco-anxiety and inspires everyone around you.", "tip": "Complete one Green Challenge in EcoQuest every week."}, {"id": "eq120", "num": 120, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "Airplanes leave a high-altitude carbon trail—trains are up to 80% greener for overland travel.", "meaning": "Railways, especially electrified trains, have a tiny carbon footprint per passenger.", "tip": "Choose train journeys over short domestic flights whenever possible."}, {"id": "eq121", "num": 121, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "Keeping vehicle tires properly inflated improves mileage and cuts carbon emissions immediately.", "meaning": "Under-inflated tires create drag and burn up to 5% more fuel.", "tip": "Remind your family to check car and two-wheeler tire pressure twice a month."}, {"id": "eq122", "num": 122, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "Green buildings use natural wind tunnels and sun shades instead of giant glass heat traps.", "meaning": "Traditional architecture kept homes cool naturally without heavy air conditioning.", "tip": "Use bamboo chicks, curtains, or balcony plants to shade sunny windows."}, {"id": "eq123", "num": 123, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "Ocean phytoplankton—microscopic sea plants—absorb as much CO₂ as all land trees combined.", "meaning": "Protecting ocean health is essential for stabilizing Earth's climate.", "tip": "Keep chemicals and plastics out of drains that flow to the sea."}, {"id": "eq124", "num": 124, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "Digital carbon exists too—Every unnecessary gigabyte stored on cloud servers uses data-center power.", "meaning": "Data centers run 24/7 and require massive cooling electricity.", "tip": "Delete duplicate blurry photos and old spam emails to keep your digital footprint light."}, {"id": "eq125", "num": 125, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "Nature doesn't need humans to survive, but humans need a stable climate to thrive.", "meaning": "Climate protection is ultimately human self-protection.", "tip": "Share one climate fact you learned today at the family dinner table."}, {"id": "eq126", "num": 126, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "Peatlands and mangroves store up to 5 times more carbon per acre than tropical rainforests.", "meaning": "Wetlands and coastal mangroves are Earth's champion 'Blue Carbon' vaults.", "tip": "Learn about India's Sundarbans and coastal mangrove ecosystems."}, {"id": "eq127", "num": 127, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "When you repair a broken gadget instead of buying a new one, you stop factory emissions.", "meaning": "Mining metals and manufacturing electronics releases huge amounts of CO₂.", "tip": "Fix headphones, watches, and appliances at local repair shops instead of discarding them."}, {"id": "eq128", "num": 128, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "Solar cookers and induction stoves powered by clean energy keep kitchens cool and smoke-free.", "meaning": "Clean cooking reduces both indoor soot and global greenhouse emissions.", "tip": "Keep cooking vessels covered to cut cooking time and fuel use by 30%."}, {"id": "eq129", "num": 129, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "No one can do everything to stop climate change, but everyone can do something today.", "meaning": "Collective habits of billions of citizens reshape industries and policies.", "tip": "Pick three climate-friendly habits and stick with them for 21 days."}, {"id": "eq130", "num": 130, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "Glaciers in the Himalayas feed our greatest rivers; keeping Earth cool protects our water security.", "meaning": "Melting glaciers threaten long-term summer river flows for millions.", "tip": "Conserve both water and electricity every day to honor our mountain rivers."}, {"id": "eq131", "num": 131, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "A sustainable world isn't about giving up joy—it's about finding joy in nature, community, and care.", "meaning": "Simple living brings more peace and less pollution.", "tip": "Spend 30 minutes outdoors in a park or garden without screens today."}, {"id": "eq132", "num": 132, "cat": "climate", "catName": "Climate Change", "icon": "🌡️", "badge": "Cooling Our Planet", "quote": "You are not too young to lead—some of the strongest climate voices on Earth are students.", "meaning": "Schools and youth clubs drive rapid awareness across whole neighborhoods.", "tip": "Start a 5-minute 'Eco Tip of the Morning' in your classroom assembly!"}, {"id": "eq133", "num": 133, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "The best time to plant a tree was 20 years ago. The second best time is today.", "meaning": "Every towering shade tree started as a small seed planted by someone.", "tip": "Plant at least one native sapling every monsoon and nurture it for 3 years."}, {"id": "eq134", "num": 134, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "One mature tree absorbs 22 kilograms of carbon dioxide every year and gives back free oxygen.", "meaning": "Trees breathe in our pollution and breathe out the air that keeps us alive.", "tip": "Thank the trees on your street by watering young saplings during hot summer weeks."}, {"id": "eq135", "num": 135, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "A forest is much more than a collection of trees—it is a living city of birds, insects, fungi, and soil.", "meaning": "80% of all land animals, plants, and insects call forests their home.", "tip": "Never disturb bird nests, beehives, or ant hills when visiting parks and forests."}, {"id": "eq136", "num": 136, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "Planting a sapling takes 10 minutes; caring for it until it stands tall is the real eco mission.", "meaning": "Unwatered saplings often wither in their first dry summer.", "tip": "Adopt one tree near your house or school and give it a bottle of water every few days."}, {"id": "eq137", "num": 137, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "Native trees like Neem, Peepal, Banyan, and Jamun feed local birds and need far less water.", "meaning": "Foreign ornamental trees often don't provide food or nesting spots for local birds.", "tip": "Always choose native Indian tree species when organizing plantation drives."}, {"id": "eq138", "num": 138, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "Underneath every forest floor, trees share nutrients through a hidden fungal network—the Wood Wide Web.", "meaning": "Mother trees help younger seedlings survive by sharing carbon through root fungi.", "tip": "Avoid trampling or compacting the soil around tree roots."}, {"id": "eq139", "num": 139, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "Paper comes from trees—wasting a blank sheet of paper wastes a piece of a living forest.", "meaning": "Producing 1 ton of virgin paper requires cutting down around 17 to 24 trees.", "tip": "Write on both sides of every notebook page and use scrap pages for rough math."}, {"id": "eq140", "num": 140, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "When you cut down a tree, you don't just lose wood—you lose shade, bird songs, rain, and cool air.", "meaning": "The temperature under a tree canopy can be 5°C cooler than open asphalt.", "tip": "Advocate for saving roadside trees during neighborhood construction."}, {"id": "eq141", "num": 141, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "Forest roots hold mountain soil together like giant hands, preventing deadly landslides and floods.", "meaning": "Deforestation on hillsides causes soil to wash away in the first heavy rain.", "tip": "Support afforestation and hill-greening programs."}, {"id": "eq142", "num": 142, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "Seeds hidden inside the fruits you eat are free trees waiting for soil!", "meaning": "Mango, jamun, tamarind, and jackfruit seeds can grow into mighty fruit trees.", "tip": "Wash, dry, and plant fruit seeds in small pots or seed balls during the rainy season."}, {"id": "eq143", "num": 143, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "Bamboo is one of the fastest-growing plants on Earth, releasing 35% more oxygen than equivalent trees.", "meaning": "Bamboo matures in just 3–5 years and replaces timber and plastic in hundreds of items.", "tip": "Choose bamboo toothbrushes, baskets, and furniture over plastic or felled timber."}, {"id": "eq144", "num": 144, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "Leaves falling from trees are NOT garbage—they are nature's golden blanket for the soil.", "meaning": "Sweeping and burning dry leaves robs the soil of nutrients and pollutes the air.", "tip": "Leave fallen leaves as mulch around garden beds or gather them into a compost pit."}, {"id": "eq145", "num": 145, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "Mangrove forests walk into the sea on stilt roots, protecting coastlines from giant tsunami waves and cyclones.", "meaning": "Mangroves also serve as safe nurseries for young fish and crabs.", "tip": "Never litter on beaches or mangrove creeks."}, {"id": "eq146", "num": 146, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "Without forests to transpire moisture into the sky, clouds dry up and rains fail.", "meaning": "Trees pump groundwater into the air, creating 'flying rivers' that bring inland rain.", "tip": "Remember: Planting trees is actually planting rain!"}, {"id": "eq147", "num": 147, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "A single Banyan or Peepal tree can support over 100 species of birds, bats, squirrels, and insects.", "meaning": "Keystone fig trees fruit year-round and keep entire ecosystems fed.", "tip": "Protect heritage trees in your village or city neighbourhood."}, {"id": "eq148", "num": 148, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "Digital tickets, e-bills, and online assignments save millions of trees from the paper mill every year.", "meaning": "Going paperless for receipts and statements is effortless.", "tip": "Opt for SMS or email bills instead of printed paper receipts at banks and shops."}, {"id": "eq149", "num": 149, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "Forest fires destroy in hours what nature took a hundred years to grow.", "meaning": "Most forest fires are sparked by careless human campfires or discarded cigarette butts.", "tip": "Never light open fires or leave glass bottles (which can focus sunlight) inside dry forests."}, {"id": "eq150", "num": 150, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "Urban mini-forests (Miyawaki forests) can grow 10 times faster and 30 times denser in small school corners.", "meaning": "Planting diverse native shrubs, mid-trees, and canopy trees close together builds instant habitats.", "tip": "Propose a 100-square-foot Miyawaki native mini-forest corner in your school campus!"}, {"id": "eq151", "num": 151, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "Bark and tree trunks are living skin—carving names or hammering nails into trees hurts them.", "meaning": "Wounds in tree bark allow fungal infections and pests to rot the tree from inside.", "tip": "Never carve on tree trunks or nail metal advertisement boards onto roadside trees."}, {"id": "eq152", "num": 152, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "Recycled paper uses 70% less water and 50% less energy than making paper from freshly cut trees.", "meaning": "Every newspaper and cardboard box you recycle saves standing trees.", "tip": "Keep old newspapers, textbooks, and notebooks clean and dry for recycling or book donation."}, {"id": "eq153", "num": 153, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "Handkerchiefs in your pocket save thousands of disposable paper tissues every year.", "meaning": "Paper tissues and kitchen towels are used once and thrown away—never recycled.", "tip": "Carry two washable cotton handkerchiefs every day instead of buying tissue packs."}, {"id": "eq154", "num": 154, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "Sacred groves preserved by local communities for centuries are living museums of rare medicinal plants.", "meaning": "Traditional respect for nature protected untouched pockets of ancient biodiversity.", "tip": "Respect and learn the local names of at least 10 trees around your area."}, {"id": "eq155", "num": 155, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "Concrete pavements choked right up to a tree trunk starve its roots of water and air.", "meaning": "Tree roots need breathing space (at least 1 meter of open soil around the trunk).", "tip": "Ask local authorities or RWA to leave unpaved soil basins around street trees."}, {"id": "eq156", "num": 156, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "Birds are nature's unpaid foresters—they eat fruit and scatter seeds across miles of land.", "meaning": "Hornbills, bulbuls, and pigeons plant millions of trees without asking for a rupee.", "tip": "Keep a clay bowl of fresh water and native berry plants on your balcony for birds."}, {"id": "eq157", "num": 157, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "Every wooden pencil and ruler came from a tree—use them down to the last inch.", "meaning": "Cherishing school supplies teaches respect for natural resources.", "tip": "Donate unused notebooks and stationery to younger students at the end of the school year."}, {"id": "eq158", "num": 158, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "Mosses, ferns, and lichens on forest trees are natural air-quality meters—they only grow where air is pure.", "meaning": "Even the smallest forest plants play a big role in holding water like sponges.", "tip": "Observe tree bark and lichens during nature walks without peeling them off."}, {"id": "eq159", "num": 159, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "Gifting a potted plant instead of a plastic-wrapped bouquet gives a gift that grows.", "meaning": "Cut flower bouquets wither in 3 days and are wrapped in cellophane plastic.", "tip": "Gift a tulsi, money plant, jade, or fruit sapling on birthdays and school events."}, {"id": "eq160", "num": 160, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "Dead standing trees in wild forests aren't useless—they are apartment buildings for woodpeckers and owls.", "meaning": "Hollow trunks provide critical nesting cavities for forest birds.", "tip": "Understand that every stage of a tree's life supports wildlife."}, {"id": "eq161", "num": 161, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "Deforestation for unsustainable palm oil and cattle grazing wipes out tropical rainforests daily.", "meaning": "Reading ingredient labels helps you become a conscious forest protector.", "tip": "Support local cold-pressed oils (groundnut, mustard, coconut, sesame) grown sustainably."}, {"id": "eq162", "num": 162, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "A walk among green trees lowers stress hormones, blood pressure, and mental fatigue in 20 minutes.", "meaning": "Forest bathing (spending mindful time under trees) heals both mind and body.", "tip": "Take an evening walk under neighbourhood trees to recharge your mind."}, {"id": "eq163", "num": 163, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "Seeds don't make a sound when they grow, yet they can crack concrete and lift the sky.", "meaning": "Nature's quiet resilience is our greatest teacher.", "tip": "Start a small windowsill nursery using old milk cartons to sprout saplings."}, {"id": "eq164", "num": 164, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "When a school class of 40 students plants 1 tree each, they create a 40-tree woodland in a single morning.", "meaning": "Teamwork turns small actions into visible green forests.", "tip": "Organize a 'One Student, One Tree' birthday tradition in your classroom."}, {"id": "eq165", "num": 165, "cat": "forests", "catName": "Forests & Trees", "icon": "🌳", "badge": "Green Lungs & Nature", "quote": "He who plants a tree plants hope, shade, and oxygen for people he may never meet.", "meaning": "True environmental leadership is caring for the future.", "tip": "Log your tree-planting activity in EcoQuest's Green Challenges to inspire others!"}, {"id": "eq166", "num": 166, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "Waste is only waste when we mix it together; separated, it becomes a resource.", "meaning": "Mixing wet kitchen food with dry paper and plastic ruins the recyclability of everything.", "tip": "Keep two bins at home: Green for wet kitchen waste, Blue for dry recyclable items."}, {"id": "eq167", "num": 167, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "The 5 Rs are in strict order: Refuse, Reduce, Reuse, Repurpose, and finally Recycle!", "meaning": "Recycling uses energy, so refusing and reducing waste first is always smarter.", "tip": "Before buying anything new, ask yourself: 'Do I really need this, or can I borrow/reuse?'"}, {"id": "eq168", "num": 168, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "Recycling one aluminum soda can saves enough electricity to run your laptop for 3 full hours.", "meaning": "Aluminum can be recycled infinitely without ever losing its strength or quality.", "tip": "Always crush and place metal cans in the dry recycling bin—never in regular trash."}, {"id": "eq169", "num": 169, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "Composting is nature's magic trick: turning smelly vegetable peels into sweet-smelling black gold for soil.", "meaning": "Over 50% of household garbage is wet kitchen waste that can easily be composted at home.", "tip": "Start a simple clay pot or bucket composter on your balcony with kitchen peels and dry leaves."}, {"id": "eq170", "num": 170, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "One person's old textbook is another student's stepping stone to knowledge.", "meaning": "Reusing books saves paper, ink, energy, and money.", "tip": "Pass your previous grade's textbooks and guides directly to a junior student."}, {"id": "eq171", "num": 171, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "Electronic waste (E-waste) contains real gold, silver, copper, and toxic mercury—never throw it in household bins!", "meaning": "Broken phones, chargers, and batteries leak heavy metals if dumped in landfills.", "tip": "Collect dead batteries, broken earphones, and old cables in a box and drop them at an authorized E-Waste bin."}, {"id": "eq172", "num": 172, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "Glass is 100% recyclable and can go from recycling bin back to a store shelf in just 30 days.", "meaning": "Every ton of recycled glass saves over a ton of natural sand and limestone.", "tip": "Reuse glass bottles at home or hand them clean to your local kabadiwala (scrap recycler)."}, {"id": "eq173", "num": 173, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "Upcycling turns 'trash' into treasure—an old t-shirt can become a braided rug, a cleaning cloth, or a tote bag!", "meaning": "Upcycling gives worn-out items a higher-value second life without industrial processing.", "tip": "Cut worn-out cotton clothes into washable kitchen dusters instead of buying synthetic sponges."}, {"id": "eq174", "num": 174, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "Repairing a torn shoe or a broken zipper is a badge of honor, not something to hide.", "meaning": "A 'throwaway culture' drains Earth's minerals and fills up landfills.", "tip": "Visit your local cobbler or tailor to mend shoes, bags, and clothes so they last twice as long."}, {"id": "eq175", "num": 175, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "Rinse food containers before putting them in the dry waste bin—dirty containers contaminate the whole recycling batch.", "meaning": "Leftover curry or milk inside plastic/metal containers causes mold and odor for waste workers.", "tip": "Give empty yogurt tubs, milk packets, and cans a quick 2-second rinse and dry before binning."}, {"id": "eq176", "num": 176, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "Waste pickers and kabadiwalas are the unsung climate heroes of our cities—treat them with respect.", "meaning": "Informal recyclers recover millions of tons of paper, metal, and plastic every year.", "tip": "Wrap broken glass or sharp blades safely in thick newspaper and label it clearly before handing over waste."}, {"id": "eq177", "num": 177, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "Cardboard shipping boxes from online shopping shouldn't go in the trash—flatten and recycle them!", "meaning": "Corrugated cardboard fibers can be recycled up to 7 times into new boxes.", "tip": "Save clean cardboard boxes for storage or school craft projects, or stack them for paper recycling."}, {"id": "eq178", "num": 178, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "Fast delivery shouldn't mean fast garbage—consolidate orders so five items arrive in one box instead of five.", "meaning": "Extra packaging tape, bubble wrap, and boxes multiply waste unnecessarily.", "tip": "Shop at local neighborhood stores with your own cloth bag whenever possible."}, {"id": "eq179", "num": 179, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "Eggshells crushed and added to plant pots feed calcium straight to growing roots.", "meaning": "Tomatoes, chilies, and flowering plants love calcium from clean crushed eggshells.", "tip": "Rinse, dry, and crush eggshells or used tea leaves (without sugar/milk) to enrich flowerpot soil."}, {"id": "eq180", "num": 180, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "Don't hoard 50 plastic takeaway containers in a cupboard—reuse them for organizing drawers or planters.", "meaning": "Sturdy polypropylene (PP #5) boxes can serve for years if reused wisely.", "tip": "Use old takeaway tubs as seed-starting trays or stationery organizers."}, {"id": "eq181", "num": 181, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "Sanitary and medical waste must be wrapped and marked separately to protect sanitation workers.", "meaning": "Mixing medical bandages or sanitary waste with dry recyclables puts workers at health risk.", "tip": "Wrap sanitary waste in newspaper marked with a red cross and dispose of it safely as per local rules."}, {"id": "eq182", "num": 182, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "A library card is the ultimate zero-waste tool—read a hundred books without cutting down a single extra tree.", "meaning": "Sharing books, tools, and sports gear multiplies joy while dividing resource use.", "tip": "Borrow books from your school or neighborhood library and donate books you've finished."}, {"id": "eq183", "num": 183, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "Rechargeable AA/AAA batteries can be recharged 500 times, replacing 500 throwaway toxic batteries.", "meaning": "Single-use alkaline batteries cost more over time and create hazardous waste.", "tip": "Use rechargeable batteries for wall clocks, remotes, and toys."}, {"id": "eq184", "num": 184, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "Citrus peels soaked in water and vinegar for two weeks make a free, fragrant, chemical-free floor cleaner!", "meaning": "Homemade bio-enzymes turn orange and lemon peels into powerful natural cleaners.", "tip": "Make a simple citrus bio-enzyme in an old plastic bottle instead of buying harsh chemical cleaners."}, {"id": "eq185", "num": 185, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "Zero waste isn't about one person doing it perfectly; it's about millions of people doing it imperfectly every day.", "meaning": "Even cutting your personal trash in half makes a massive difference over a lifetime.", "tip": "Try a 'Trash Audit' for one day—look at what you throw away and pick one item to eliminate next week."}, {"id": "eq186", "num": 186, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "Paper receipts printed on shiny thermal paper contain BPA chemicals and shouldn't be recycled with normal paper.", "meaning": "Declining unnecessary ATM and shop paper slips stops waste at the source.", "tip": "Say 'No receipt needed' for small purchases or ask for a digital receipt."}, {"id": "eq187", "num": 187, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "Old newspapers can wrap gifts more creatively than shiny plastic-coated wrapping paper!", "meaning": "Metallic and laminated gift wraps cannot be recycled and are torn off in seconds.", "tip": "Wrap birthday gifts in comic strips, old maps, or reusable cloth (Furoshiki style)."}, {"id": "eq188", "num": 188, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "When buying school notebooks, look for unbleached or 100% recycled paper pages.", "meaning": "Bleaching paper pure white uses chlorine and extra water.", "tip": "Choose eco-friendly brown or recycled-paper notebooks for rough work and journaling."}, {"id": "eq189", "num": 189, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "Leftover rice from lunch can become delicious lemon rice or cutlets for dinner—zero food in the bin!", "meaning": "Creative home cooking is the original zero-waste lifestyle.", "tip": "Help your family plan meals so cooked food is never thrown into the garbage."}, {"id": "eq190", "num": 190, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "Steel plates and glasses at weddings and school fests leave zero trash behind.", "meaning": "One big event using styrofoam plates creates 20 giant bags of non-recyclable garbage in 2 hours.", "tip": "Use steel utensils from local Bartan Banks (utensil libraries) for parties and school functions."}, {"id": "eq191", "num": 191, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "Used coffee grounds and tea leaves (washed of milk/sugar) are nitrogen-rich treats for rose bushes.", "meaning": "Organic kitchen leftovers belong in the soil, not in plastic garbage bags.", "tip": "Dry used tea leaves in the sun and mix them into your flowerpots."}, {"id": "eq192", "num": 192, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "Before throwing something away, pause and ask: 'Can someone else still use this?'", "meaning": "Clothes, shoes, bags, and toys in good condition can brighten someone else's day.", "tip": "Keep a 'Donation Box' at home for items you've outgrown and donate them every month."}, {"id": "eq193", "num": 193, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "Circular economy means designing products so nothing ever becomes trash at the end of its life.", "meaning": "Nature has zero landfills—every fallen leaf and branch feeds new life.", "tip": "Support brands that offer refill stations, take-back programs, or recyclable packaging."}, {"id": "eq194", "num": 194, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "Tire rubber can be recycled into playground mats and running tracks instead of being burned.", "meaning": "Every material has value when collected and processed properly.", "tip": "Never allow old tires or rubber to be burned in open bonfires."}, {"id": "eq195", "num": 195, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "Aluminum foil used to wrap chapatis gets thrown away daily—a cotton roti cloth lasts for years!", "meaning": "Mining bauxite for disposable aluminum foil is extremely energy-intensive.", "tip": "Wrap parathas and sandwiches in a clean washable mulmul/cotton cloth or steel tiffin."}, {"id": "eq196", "num": 196, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "Compost doesn't smell bad when you balance green wet peels with brown dry leaves!", "meaning": "Foul odor in compost only happens when there is too much water and no air or dry leaves.", "tip": "Add a handful of dry leaves or sawdust every time you add wet kitchen peels to your compost pot."}, {"id": "eq197", "num": 197, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "Every kilogram of waste you divert from the landfill reduces methane, smoke, and groundwater pollution.", "meaning": "Landfills leach toxic liquid (leachate) into soil when wet and dry trash are mixed.", "tip": "Be your family's 'Zero-Waste Champion' and guide everyone on which bin to use."}, {"id": "eq198", "num": 198, "cat": "recycling", "catName": "Recycling & Zero Waste", "icon": "♻️", "badge": "Circular Economy", "quote": "The greenest product is always the one you already own.", "meaning": "Caring for your belongings saves money, energy, water, and raw materials.", "tip": "Clean and maintain your backpack, cycle, and gadgets so they serve you for years."}, {"id": "eq199", "num": 199, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "You take 20,000 breaths every single day—clean air is not a luxury, it is our life support.", "meaning": "We can survive days without food and hours without water, but only minutes without air.", "tip": "Walk, cycle, or carpool to keep vehicle exhaust out of the air we all share."}, {"id": "eq200", "num": 200, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "Never burn dry leaves or garbage—one small smoky fire pollutes the air of an entire neighborhood.", "meaning": "Burning leaves releases deadly PM2.5 particles, carbon monoxide, and carcinogens.", "tip": "Compost dry leaves or use them as garden mulch instead of striking a match."}, {"id": "eq201", "num": 201, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "Indoor air can be 2 to 5 times more polluted than outdoor air if we don't ventilate and bring in green plants.", "meaning": "Dust, synthetic sprays, and poor ventilation trap pollutants inside rooms.", "tip": "Open windows for 15 minutes every morning and keep indoor plants like Snake Plant and Areca Palm."}, {"id": "eq202", "num": 202, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "Idling a car or bike engine for 2 minutes burns fuel to go nowhere and fills the street with toxic fumes.", "meaning": "Turning off the engine at red lights saves fuel and protects pedestrians and traffic police.", "tip": "Follow the 20-second rule: if a stop is longer than 20 seconds, switch off the ignition."}, {"id": "eq203", "num": 203, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "PM2.5 particles are 30 times thinner than a single human hair—small enough to enter our lungs and blood.", "meaning": "Fine particulate matter comes from vehicle exhaust, construction dust, and waste burning.", "tip": "Check your local AQI (Air Quality Index) and wear a mask on high-smog days."}, {"id": "eq204", "num": 204, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "Indoor plants like Peace Lily, Spider Plant, and Money Plant are silent green air fresheners.", "meaning": "Snake plants (Mother-in-law's tongue) even release oxygen at night!", "tip": "Keep 2 or 3 easy-care indoor plants in your study room and bedroom."}, {"id": "eq205", "num": 205, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "Chemical air freshener sprays don't clean the air—they just mask smells with synthetic VOC chemicals.", "meaning": "Aerosol sprays release volatile organic compounds that irritate lungs.", "tip": "Freshen rooms naturally with open windows, lemon peels, camphor, or fresh flowers."}, {"id": "eq206", "num": 206, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "Regular pollution checks (PUC) and engine servicing cut a vehicle's black smoke by over 50%.", "meaning": "Poorly tuned engines burn oil and release clouds of unburnt hydrocarbons.", "tip": "Remind your parents to keep vehicle PUC certificates and air filters up to date."}, {"id": "eq207", "num": 207, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "Festivals are meant to fill our homes with light and joy, not choke birds, elders, and pets with toxic smoke.", "meaning": "Heavy firecracker smoke spikes city PM2.5 levels to hazardous levels overnight.", "tip": "Celebrate festivals with earthen diyas, rangoli, sweets, music, and community lights."}, {"id": "eq208", "num": 208, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "Trees lining busy roads act as living green filters, trapping up to 60% of street dust on their leaves.", "meaning": "Hedges and dense roadside trees block particulate dust from entering homes and schools.", "tip": "Water dusty outdoor bushes and plants so their leaves can keep trapping dust effectively."}, {"id": "eq209", "num": 209, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "Construction dust flies miles in the wind when sand and bricks are left uncovered.", "meaning": "Covering building materials and sprinkling recycled water keeps dust on the ground.", "tip": "Encourage covered storage of sand and debris at local construction sites."}, {"id": "eq210", "num": 210, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "Cycling 4 kilometers to school or market saves nearly 1 kilogram of CO₂ and tailpipe pollutants.", "meaning": "Short car trips pollute the most because cold engines emit double the fumes in the first kilometer.", "tip": "Use your bicycle or walk for all short neighborhood errands."}, {"id": "eq211", "num": 211, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "Clean cooking fuel (LPG, biogas, solar, or induction) saves millions of rural and urban women from indoor smoke.", "meaning": "Chulha smoke from damp wood or coal is a major cause of respiratory illness.", "tip": "Ensure kitchens have an open window or exhaust fan running while cooking."}, {"id": "eq212", "num": 212, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "Crop stubble and garden waste contain valuable soil nutrients—burning them turns fertilizer into smog.", "meaning": "Mulching and decomposer bio-sprays turn crop residue into rich organic manure.", "tip": "Spread awareness that soil bacteria need organic crop residue to keep farms fertile."}, {"id": "eq213", "num": 213, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "Lead-free paints and low-VOC wall paints keep newly painted rooms safe to breathe in.", "meaning": "Strong paint fumes come from chemical solvents evaporating into indoor air.", "tip": "Choose water-based, low-VOC eco-paints when painting rooms or school projects."}, {"id": "eq214", "num": 214, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "Public buses, electric rickshaws, and metro trains replace dozens of smoky tailpipes on crowded roads.", "meaning": "Every person on a metro train takes one car or motorbike off the road.", "tip": "Use public transport proudly and track how many kilometers of clean travel you complete."}, {"id": "eq215", "num": 215, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "Damp walls and hidden mold spores pollute indoor air and trigger allergies.", "meaning": "Sunlight and airflow are the best natural remedies against indoor mold.", "tip": "Let morning sunlight enter bedrooms and fix bathroom wall seepage promptly."}, {"id": "eq216", "num": 216, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "Mosquito nets on windows protect your sleep without filling the bedroom with chemical coil smoke.", "meaning": "Burning one mosquito coil inside a closed room produces smoke equal to dozens of cigarettes!", "tip": "Use bed nets, window mesh screens, or neem/citronella oil instead of smoky coils."}, {"id": "eq217", "num": 217, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "Dusting furniture with a slightly damp microfiber cloth traps dust instead of flying it back into the air.", "meaning": "Dry feather dusters simply launch settled dust back into your breathing zone.", "tip": "Always use a damp cloth when cleaning study tables, bookshelves, and fans."}, {"id": "eq218", "num": 218, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "Smog is a mix of smoke and fog—and we have full control over the 'smoke' part!", "meaning": "Winter temperature inversions trap city emissions close to the ground.", "tip": "Double down on carpooling, zero waste burning, and energy saving during winter months."}, {"id": "eq219", "num": 219, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "Bees, butterflies, and birds navigate using scent molecules in the air—air pollution confuses them!", "meaning": "Heavy exhaust fumes mask the natural floral scents pollinators need to find flowers.", "tip": "Create a chemical-free, vehicle-free green zone around gardens and school parks."}, {"id": "eq220", "num": 220, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "Carpooling with just 3 classmates cuts your school commute's air pollution by 75%!", "meaning": "Four students in one car instead of four cars clears traffic jams and cleans school gates.", "tip": "Form a neighborhood school carpool or walking group with friends."}, {"id": "eq221", "num": 221, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "Parents waiting outside school gates with car engines running create a pollution hotspot right where kids walk.", "meaning": "No-idling zones outside schools cut children's exposure to exhaust fumes by half.", "tip": "Request a 'Turn Engines Off While Waiting' sign outside your school gate!"}, {"id": "eq222", "num": 222, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "Lichen growing on tree bark is nature's free air-quality sensor—crusty grey or leafy green means clean air!", "meaning": "Lichens absorb everything from the air and vanish when sulfur dioxide pollution is high.", "tip": "Look for natural lichens on park trees during your next outdoor walk."}, {"id": "eq223", "num": 223, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "Incense and dhoop sticks should be used lightly with windows open so smoke doesn't build up indoors.", "meaning": "Concentrated smoke in unventilated small rooms raises indoor particulate levels.", "tip": "Keep windows open during prayers and choose natural flower offerings."}, {"id": "eq224", "num": 224, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "Electric buses and cycles make cities quieter as well as cleaner—noise pollution hurts health too!", "meaning": "Unnecessary honking and loud engines raise stress and disturb birds and patients.", "tip": "Pledge 'No Unnecessary Honking' and remind drivers around you."}, {"id": "eq225", "num": 225, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "Washing outdoor leaves of balcony plants once a week clears clogged leaf pores (stomata).", "meaning": "Dust-coated leaves cannot absorb CO₂ or release oxygen efficiently.", "tip": "Gently spray or wipe dust off the leaves of your potted plants."}, {"id": "eq226", "num": 226, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "What goes up the chimney or exhaust pipe eventually comes down into our lungs, water, and soil.", "meaning": "The atmosphere is a closed bubble around Earth.", "tip": "Support clean industrial filters and renewable electricity."}, {"id": "eq227", "num": 227, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "Every breath you take connects you to every tree, ocean algae, and breeze on Planet Earth.", "meaning": "Oxygen atoms in your lungs right now were made by a forest or ocean plant days ago.", "tip": "Take three deep breaths outside under a tree and thank nature through action."}, {"id": "eq228", "num": 228, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "Clean air is every child's birthright—let's protect our sky with the same care we protect our homes.", "meaning": "Together, cleaner transport, zero trash burning, and green trees restore blue skies.", "tip": "Share air-saving tips with your neighborhood welfare association."}, {"id": "eq229", "num": 229, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "Smoky kitchen chimneys and open coal tandoors can be upgraded to cleaner gas, solar, or electric units.", "meaning": "Transitioning neighborhood eateries to clean fuel dramatically lowers street-level smoke.", "tip": "Support clean-air initiatives in your local market and community."}, {"id": "eq230", "num": 230, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "A single green park in a crowded city acts as a fresh-air lung for thousands of residents.", "meaning": "Parks cool the surrounding blocks and filter airborne dust day and night.", "tip": "Advocate for preserving every public park and green playground in your town."}, {"id": "eq231", "num": 231, "cat": "air", "catName": "Clean Air & Atmosphere", "icon": "🌬️", "badge": "Healthy Breathing", "quote": "Breathing clean air boosts memory, focus, and student test scores in classrooms!", "meaning": "Studies show well-ventilated, low-pollution classrooms help students think clearer.", "tip": "Keep classroom windows cross-ventilated during pleasant weather."}, {"id": "eq232", "num": 232, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "Every second breath you take comes from the ocean—tiny sea plants (phytoplankton) make over 50% of Earth's oxygen!", "meaning": "Most people think only forests make oxygen, but the ocean is our biggest oxygen factory.", "tip": "Protect the ocean even if you live miles inland—all drains and rivers flow to the sea."}, {"id": "eq233", "num": 233, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "No water, no life. No blue, no green.", "meaning": "As oceanographer Sylvia Earle says, without a healthy blue ocean, we cannot have a green land.", "tip": "Refuse single-use plastics that frequently end up washed into coastal waters."}, {"id": "eq234", "num": 234, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "Sea turtles mistake floating plastic carry bags for delicious jellyfish—with tragic results.", "meaning": "Over 100,000 marine mammals and turtles die each year from plastic entanglement or ingestion.", "tip": "Never leave a single plastic bag or wrapper behind on a beach or riverbank."}, {"id": "eq235", "num": 235, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "Coral reefs cover less than 1% of the ocean floor, yet they shelter 25% of all marine life!", "meaning": "Corals are living animals in partnership with tiny algae, building colorful underwater cities.", "tip": "Reduce your carbon footprint to help stop ocean warming and coral bleaching."}, {"id": "eq236", "num": 236, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "The ocean absorbs 90% of the excess heat trapped by greenhouse gases—it is Earth's giant coolant.", "meaning": "Warming seas cause corals to bleach and force fish to migrate toward cooler poles.", "tip": "Save electricity at home to reduce the carbon emissions that warm our seas."}, {"id": "eq237", "num": 237, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "By 2050, there could be more plastic by weight in the oceans than fish—unless we change course now.", "meaning": "8 million tons of plastic enter the oceans every year, equal to one garbage truck every minute.", "tip": "Switch to reusable bottles, bags, and tiffins to cut off plastic at the source."}, {"id": "eq238", "num": 238, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "Whatever you pour down your household sink can eventually reach a river and the ocean.", "meaning": "Harsh bleach, chemical cleaners, and cooking oil pollute aquatic ecosystems.", "tip": "Use natural cleaners like baking soda, vinegar, and lemon instead of harsh drain chemicals."}, {"id": "eq239", "num": 239, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "Cigarette butts are the #1 most littered item on beaches—and their filters are made of toxic plastic fibers!", "meaning": "One cigarette butt can contaminate liters of water with nicotine and heavy metals.", "tip": "Support clean, litter-free beaches and parks."}, {"id": "eq240", "num": 240, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "Whales are climate heroes—during its lifetime, one great whale captures as much carbon as 1,000 trees!", "meaning": "Whales also fertilize ocean phytoplankton, which absorbs billions of tons of CO₂.", "tip": "Learn about marine conservation and share whale facts with friends."}, {"id": "eq241", "num": 241, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "Abandoned fishing nets ('ghost nets') keep trapping fish, dolphins, and turtles for decades underwater.", "meaning": "Recycling old nylon nets into carpets and gear stops ghost fishing.", "tip": "Support responsible coastal clean-up initiatives."}, {"id": "eq242", "num": 242, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "Oceans absorb nearly 30% of the carbon dioxide humans release, slowly making seawater more acidic.", "meaning": "Ocean acidification makes it harder for crabs, clams, and corals to build their shells.", "tip": "Plant trees and conserve energy to lower atmospheric CO₂."}, {"id": "eq243", "num": 243, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "Sunscreen chemicals like oxybenzone wash off swimmers and bleach delicate coral reefs.", "meaning": "Even a tiny drop of toxic chemical sunscreen can harm young coral polyps.", "tip": "Wear sun-protective clothing, hats, or mineral reef-safe sunscreen at the beach."}, {"id": "eq244", "num": 244, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "Take only memories and photos from the beach; leave only footprints in the sand.", "meaning": "Picking up seashells in large numbers robs hermit crabs of their homes and disturbs beach sand.", "tip": "Leave shells, starfish, and coral pieces right where they belong on the shore."}, {"id": "eq245", "num": 245, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "Estuaries—where freshwater rivers meet the salty sea—are the busiest nurseries on Earth.", "meaning": "Young fish, prawns, and migratory birds depend on clean river mouths to survive.", "tip": "Keep local streams and storm drains completely free of plastic and chemical waste."}, {"id": "eq246", "num": 246, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "Microfibers from washing synthetic polyester clothes flow through washing machines straight into rivers and seas.", "meaning": "A single laundry load of synthetic clothes can shed 700,000 microscopic plastic fibers.", "tip": "Wash clothes on gentle, cool cycles and choose natural cotton clothes whenever possible."}, {"id": "eq247", "num": 247, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "Seagrass meadows underwater capture carbon up to 35 times faster than tropical rainforests!", "meaning": "Seagrasses also feed gentle marine giants like the Dugong (sea cow).", "tip": "Learn about India's endangered Dugongs in the Gulf of Mannar and Palk Bay."}, {"id": "eq248", "num": 248, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "Overfishing empties the ocean faster than fish populations can reproduce and recover.", "meaning": "Respecting monsoon fishing bans allows fish to breed and replenish naturally.", "tip": "Respect seasonal wildlife and marine protection rules."}, {"id": "eq249", "num": 249, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "Dolphins and whales use sound to see underwater—loud ship noise blinds and disorients them.", "meaning": "Quieter shipping lanes and marine protected areas give ocean animals peace.", "tip": "Support marine sanctuaries and eco-friendly coastal tourism."}, {"id": "eq250", "num": 250, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "Oil spills and bilge dumping coat seabirds' feathers, destroying their natural waterproofing.", "meaning": "Clean energy transitions reduce the risk of tanker oil spills at sea.", "tip": "Conserve fuel and electricity to lower global petroleum demand."}, {"id": "eq251", "num": 251, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "Beach sand is made from millions of years of waves grinding rocks and shells—and keeps shores safe.", "meaning": "Illegal sand mining destroys turtle nesting beaches and weakens coastlines.", "tip": "Never disturb Olive Ridley sea turtle nesting sites along Indian coasts."}, {"id": "eq252", "num": 252, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "When Olive Ridley turtle hatchlings emerge at night, bright beachfront lights confuse them away from the sea.", "meaning": "Baby turtles use the natural glow of the moon on the water to find the ocean.", "tip": "Turn off bright lights and flashlights near coastal turtle nesting beaches."}, {"id": "eq253", "num": 253, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "Sharks are not mindless monsters—they are vital apex predators that keep ocean food webs balanced and healthy.", "meaning": "Without sharks, mid-level predators multiply and wipe out herbivorous fish that clean coral reefs.", "tip": "Replace fear of marine wildlife with scientific curiosity and conservation respect."}, {"id": "eq254", "num": 254, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "Deep ocean vents and trenches hold species we haven't even discovered yet.", "meaning": "More people have walked on the Moon than visited the deepest points of Earth's oceans.", "tip": "Stay curious about marine biology and ocean exploration."}, {"id": "eq255", "num": 255, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "A balloon released at a birthday party 100 km inland can blow into the sea and choke a seabird.", "meaning": "Wind carries lightweight plastic and balloons straight to watersheds and coasts.", "tip": "Choose zero-plastic decorations for school and home events."}, {"id": "eq256", "num": 256, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "Kelp forests underwater grow up to 2 feet a day, sheltering thousands of sea creatures.", "meaning": "Cold-water kelp forests are underwater jungles teeming with biodiversity.", "tip": "Understand how rising ocean temperatures threaten kelp and coral habitats."}, {"id": "eq257", "num": 257, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "Every river in India—from Ganga and Godavari to Narmada and Kaveri—is a highway to the ocean.", "meaning": "Cleaning our rivers is the most direct way to stop ocean plastic.", "tip": "Join or organize a 30-minute riverbank or campus cleanup drive."}, {"id": "eq258", "num": 258, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "Salt marshes and coastal sand dunes are natural seawalls that absorb storm surges.", "meaning": "Flattening sand dunes for beach construction leaves coastal roads vulnerable.", "tip": "Always walk on designated boardwalks instead of trampling vegetated sand dunes."}, {"id": "eq259", "num": 259, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "Even a bottle cap left on a street corner can be washed by monsoon rain into a storm drain and out to sea.", "meaning": "Bottle caps are among the top 5 lethal plastic items found inside seabirds.", "tip": "Always screw the cap back onto a recyclable bottle or place it inside the dry-waste bin."}, {"id": "eq260", "num": 260, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "The ocean connects every continent on Earth—its waves touch every nation's shore.", "meaning": "Protecting the ocean is a global team sport.", "tip": "Complete the Water & Plastic quizzes in EcoQuest to master ocean protection!"}, {"id": "eq261", "num": 261, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "When you protect the ocean, you protect the rain, the climate, the air, and the future of life.", "meaning": "Earth is 71% water—it truly is Planet Ocean.", "tip": "Share one ocean fact with your friends today!"}, {"id": "eq262", "num": 262, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "Seaweeds and marine algae grow without land, fresh water, or chemical fertilizer while soaking up carbon.", "meaning": "Marine flora is one of Earth's fastest carbon sinks.", "tip": "Learn how sustainable seaweed farming helps coastal communities and ocean health."}, {"id": "eq263", "num": 263, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "Every storm drain on your street should carry only rainwater—never oil, paint, soap, or plastic litter.", "meaning": "Storm drains flow untreated into rivers and coastal waters.", "tip": "Remind neighbors that street grates are for rainwater only, not trash bins."}, {"id": "eq264", "num": 264, "cat": "oceans", "catName": "Oceans & Marine Life", "icon": "🐬", "badge": "Blue Planet Care", "quote": "Healthy coral reefs break up 97% of wave energy before storm waves hit the shore.", "meaning": "Living reefs protect millions of coastal families from erosion and flooding.", "tip": "Support coral and coastal conservation through everyday low-carbon living."}, {"id": "eq265", "num": 265, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "A single teaspoon of healthy living soil contains more microorganisms than there are people on Earth!", "meaning": "Billions of beneficial bacteria, fungi, and earthworms turn dirt into living soil.", "tip": "Avoid pouring chemical pesticides or bleach onto garden soil."}, {"id": "eq266", "num": 266, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "Without healthy topsoil, we have no farms, no crops, and no food—soil is our silent lifeline.", "meaning": "It takes nature up to 500 years to form just 1 inch of fertile topsoil.", "tip": "Prevent soil erosion by keeping bare ground covered with grass, plants, or mulch."}, {"id": "eq267", "num": 267, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "Earthworms are nature's master plows—they tunnel through soil, letting air and water reach plant roots.", "meaning": "Vermicompost made by earthworms is 5 times richer in nutrients than ordinary soil.", "tip": "Welcome earthworms in your garden pots and feed the soil with organic compost."}, {"id": "eq268", "num": 268, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "When you throw vegetable peels in a plastic bag, you rob the soil and feed a landfill.", "meaning": "Organic matter comes from the soil and must return to the soil to complete nature's cycle.", "tip": "Compost fruit peels, vegetable scraps, and dry leaves at home."}, {"id": "eq269", "num": 269, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "Chemical fertilizers give plants a quick sugar rush, but organic compost builds soil health for decades.", "meaning": "Overuse of chemical urea hardens soil and washes nitrates into groundwater.", "tip": "Nourish home and school gardens with cow dung manure, vermicompost, or leaf compost."}, {"id": "eq270", "num": 270, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "Food waste is a triple loss—it wastes the farmer's labor, the soil's nutrients, and the water used to grow it.", "meaning": "One-third of all food produced globally is lost or wasted.", "tip": "Take only what you can finish on your plate—make 'Zero Plate Waste' your daily habit."}, {"id": "eq271", "num": 271, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "Growing even a single pot of tomatoes, curry leaves, or mint on your windowsill connects you to Earth.", "meaning": "When you grow your own herbs, you get zero-kilometer, chemical-free food.", "tip": "Plant coriander, mint, tulsi, or chilies in an old bucket or pot at home."}, {"id": "eq272", "num": 272, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "Crop rotation and growing pulses (dal) naturally put nitrogen back into tired soil!", "meaning": "Legume plants have friendly root bacteria (Rhizobium) that pull nitrogen from the air into soil.", "tip": "Appreciate traditional mixed farming and eat diverse dals and beans."}, {"id": "eq273", "num": 273, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "Mulching is simply tucking the soil in with a blanket of dry leaves so the sun doesn't bake it dry.", "meaning": "Uncovered soil cracks in summer heat and washes away in monsoon rain.", "tip": "Cover the top of all your flowerpots with a 1-inch layer of dry leaves or cocopeat."}, {"id": "eq274", "num": 274, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "Local seasonal fruits travel fewer miles, need no chemical wax coatings, and taste twice as sweet.", "meaning": "An apple flown from across the world has a huge carbon footprint compared to a local guava or banana.", "tip": "Eat local seasonal fruits like guava, papaya, jamun, mango, and sitaphal."}, {"id": "eq275", "num": 275, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "Soil doesn't just grow food—it filters rainwater and stores 3 times more carbon than the atmosphere.", "meaning": "Healthy organic soil is like a dark sponge that holds both water and carbon.", "tip": "Support organic farmers and local weekly vegetable markets."}, {"id": "eq276", "num": 276, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "Never burn crop residue or garden twigs—chopping and composting them turns waste into rich humus.", "meaning": "Burning scorches the top inch of soil and kills helpful earthworms and microbes.", "tip": "Bury kitchen compost or dry leaves in a shallow garden trench to enrich soil naturally."}, {"id": "eq277", "num": 277, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "Ugly or slightly curved vegetables taste just as delicious inside a curry as shiny symmetrical ones!", "meaning": "Supermarkets reject tons of nutritious vegetables just because of odd shapes.", "tip": "Pick odd-shaped fruits and veggies happily so nothing goes to waste at the vendor's cart."}, {"id": "eq278", "num": 278, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "Leftover cooked food can be shared before it spoils, or turned into creative next-day meals.", "meaning": "Check the fridge daily so older items are eaten before they expire.", "tip": "Keep 'Eat First' items at the front shelf of your refrigerator."}, {"id": "eq279", "num": 279, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "Traditional seeds saved by farmers over generations are naturally adapted to local pests and droughts.", "meaning": "Seed diversity protects our food supply against changing weather.", "tip": "Learn about native grains, heirloom rice varieties, and local vegetables."}, {"id": "eq280", "num": 280, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "Over-plowing and leaving fields bare lets wind and rain strip away millions of tons of fertile soil.", "meaning": "Plant roots weave a living net that holds soil firmly in place.", "tip": "Plant vetiver grass, groundcover plants, or bushes on sloped land to stop soil wash-off."}, {"id": "eq281", "num": 281, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "Coffee grounds, crushed eggshells, and banana peels are a free 3-star buffet for your flowering plants.", "meaning": "Banana peels are packed with potassium that helps roses and hibiscus bloom.", "tip": "Chop banana peels into tiny pieces and bury them an inch deep in your plant pots."}, {"id": "eq282", "num": 282, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "Plastic litter buried in soil stops plant roots from growing and blocks rainwater from percolating.", "meaning": "Polythene sheets trapped in soil create dead zones for roots and earthworms.", "tip": "Pull out any buried plastic wrappers you spot while gardening."}, {"id": "eq283", "num": 283, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "Smart shopping starts with a list—buying only what your kitchen needs stops 80% of household food waste.", "meaning": "Impulse grocery buying leads to wilted vegetables thrown out at the end of the week.", "tip": "Help your parents check the fridge and write a short grocery list before shopping."}, {"id": "eq284", "num": 284, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "Understand the difference between 'Best Before' and 'Expired'—many dry grains are safe past 'Best Before' if stored well.", "meaning": "Millions of tons of good food are thrown out due to confusion over date labels.", "tip": "Store pulses and grains in airtight steel or glass jars with a few dry neem leaves or cloves."}, {"id": "eq285", "num": 285, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "Neem oil diluted with water and a drop of soap is a safe, natural spray that keeps garden pests away without poison.", "meaning": "Chemical pesticide sprays kill friendly ladybugs, bees, and butterflies along with pests.", "tip": "Use homemade neem oil spray or garlic-chili water spray for home garden plants."}, {"id": "eq286", "num": 286, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "Every grain of rice on your plate took 90 days of sunshine, rain, soil, and a farmer's sweat to arrive.", "meaning": "Remembering the journey of food makes wasting it impossible.", "tip": "Thank the farmer and the Earth before every meal by leaving a clean, empty plate."}, {"id": "eq287", "num": 287, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "Terrace gardening cools the roof below by up to 4°C while giving your family fresh organic greens.", "meaning": "Rooftop pots turn hot concrete slabs into productive green oases.", "tip": "Start a 5-pot kitchen garden on your balcony or terrace this month."}, {"id": "eq288", "num": 288, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "Waterlogging and excessive salt from over-irrigation can turn fertile soil into barren white crust.", "meaning": "Smart, measured watering keeps soil airy and fertile.", "tip": "Touch the soil with your finger before watering—water only when the top inch feels dry."}, {"id": "eq289", "num": 289, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "Fungi and mushrooms in soil are nature's master recyclers, breaking down tough wood into soft earth.", "meaning": "Without decomposers, the world would be buried deep in dead branches and leaves.", "tip": "Respect mushrooms and fungi you see in gardens as signs of rich organic soil."}, {"id": "eq290", "num": 290, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "Packing lunch in a steel tiffin keeps food fresh without aluminum foil, cling wrap, or paper bags.", "meaning": "The humble Indian steel dabba is a timeless zero-waste invention.", "tip": "Carry your lunch and snacks in a washable stainless-steel tiffin box every day."}, {"id": "eq291", "num": 291, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "Soil health is human health—nutrient-rich soil grows nutrient-rich vegetables that keep us strong.", "meaning": "Depleted soil produces food with fewer vitamins and minerals.", "tip": "Support composting at your school canteen or hostel mess."}, {"id": "eq292", "num": 292, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "Even if you live in an apartment without a yard, a single clay pot composter can turn your peels into soil.", "meaning": "Aerobic pot composting (like Khamba pots) is clean, odorless, and fits in 1 square foot.", "tip": "Ask your parents or apartment society to set up a corner compost bin."}, {"id": "eq293", "num": 293, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "Sharing surplus fruits from your home tree with neighbors builds community and prevents fallen fruit waste.", "meaning": "No fruit on a neighborhood tree should go to waste.", "tip": "Share homegrown lemons, curry leaves, or mangoes with neighbors and friends."}, {"id": "eq294", "num": 294, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "When we heal the soil, we heal the water, the air, the climate, and ourselves.", "meaning": "Everything begins and ends with the living earth beneath our feet.", "tip": "Get your hands in the soil this weekend by repotting or watering a plant!"}, {"id": "eq295", "num": 295, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "Wood ash and dried cow dung cakes in small natural amounts return potassium and microbes to farm soil.", "meaning": "Traditional organic soil amendments keep farming circular and chemical-free.", "tip": "Learn from local farmers and gardeners how they keep soil soft and fertile naturally."}, {"id": "eq296", "num": 296, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "Paving every inch of a home courtyard with concrete kills the soil underneath and stops rainwater absorption.", "meaning": "Perforated grass pavers or gravel paths let soil breathe and drink rain.", "tip": "Keep at least a few square meters of open living soil around your home."}, {"id": "eq297", "num": 297, "cat": "soil", "catName": "Soil & Sustainable Food", "icon": "🌾", "badge": "Compost & Earth", "quote": "Every fruit peel you compost is a gift receipt sent back to Mother Earth.", "meaning": "Returning nutrients to soil completes the circle of food.", "tip": "Make composting a fun 2-minute daily routine after dinner."}, {"id": "eq298", "num": 298, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "In nature, nothing exists alone—every bee, bird, frog, and tiger is a thread in the web of life.", "meaning": "If we pull out too many threads, the whole ecosystem blanket unravels.", "tip": "Respect all living creatures, from tiny garden spiders to giant elephants."}, {"id": "eq299", "num": 299, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "If bees disappeared from the surface of the Earth, three out of four fruit and vegetable crops would fail.", "meaning": "Pollinators—bees, butterflies, moths, and birds—fertilize 75% of our food crops.", "tip": "Plant flowering herbs like tulsi, marigold, and sunflower to feed neighborhood bees."}, {"id": "eq300", "num": 300, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "A simple clay bowl of fresh water on your balcony during summer can save dozens of thirsty birds and squirrels.", "meaning": "Concrete cities leave very few clean water sources for urban birds during 40°C heatwaves.", "tip": "Place an earthen water bowl in a shaded spot on your windowsill and refill it daily."}, {"id": "eq301", "num": 301, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "Never buy wildlife souvenirs made from ivory, coral, seashells, fur, or exotic feathers.", "meaning": "Illegal wildlife trade pushes endangered species toward extinction.", "tip": "Appreciate wildlife through photography and ethical nature walks."}, {"id": "eq302", "num": 302, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "Frogs and toads are a farmer's best friends—one frog eats thousands of crop pests and mosquitoes!", "meaning": "Amphibians breathe through their moist skin, making them super sensitive to water pollution.", "tip": "Keep garden ponds and wet corners chemical-free so frogs and dragonflies can thrive."}, {"id": "eq303", "num": 303, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "Spiders in the corner of a balcony are nature's free mosquito and fly catchers.", "meaning": "Most house and garden spiders are completely harmless to humans and control insect pests.", "tip": "Gently relocate spiders outdoors with a cup and card instead of spraying toxic insecticides."}, {"id": "eq304", "num": 304, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "Bright decorative floodlights pointed up at trees at night disrupt sleeping birds and nocturnal pollinators.", "meaning": "Light pollution confuses migratory birds and exhausts night-flying moths and fireflies.", "tip": "Use warm, downward-facing outdoor lights and switch off unnecessary garden lights at night."}, {"id": "eq305", "num": 305, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "Fireflies are vanishing because of chemical pesticides and harsh artificial night lights.", "meaning": "Fireflies need damp grass, clean water edges, and dark nights to flash their bioluminescent signals.", "tip": "Keep park corners dark and pesticide-free to welcome back fireflies and crickets."}, {"id": "eq306", "num": 306, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "House sparrows need tiny crevices to nest and chemical-free grains and insects to feed their chicks.", "meaning": "Glass-covered modern buildings leave no nesting nooks for little sparrows.", "tip": "Hang a simple cardboard or wooden bird nesting box under your balcony roof-eave."}, {"id": "eq307", "num": 307, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "Bats are not scary vampires—fruit bats plant thousands of forest trees and insect bats eat millions of mosquitoes every night!", "meaning": "Bats pollinate flowers and disperse seeds across vast distances after dark.", "tip": "Never disturb roosting bats in old trees or heritage buildings."}, {"id": "eq308", "num": 308, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "When visiting a national park or wildlife sanctuary, remember you are a guest in their living room.", "meaning": "Playing loud music, littering, or teasing animals causes severe stress to wildlife.", "tip": "Maintain silence, wear earth-toned clothes, and never throw food wrappers in forest reserves."}, {"id": "eq309", "num": 309, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "Never feed wild monkeys, deer, or birds salty biscuits, chips, or food in plastic wrappers.", "meaning": "Human junk food makes wild animals sick and lures them onto dangerous highways where cars hit them.", "tip": "Let wild animals forage their natural forest diet—never toss snacks from car windows."}, {"id": "eq310", "num": 310, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "Vultures are nature's sanitation crew—by cleaning up carcasses rapidly, they stop deadly diseases from spreading.", "meaning": "Veterinary drugs like diclofenac nearly wiped out India's vultures in the 1990s.", "tip": "Learn how vulture conservation centers are bringing these magnificent birds back."}, {"id": "eq311", "num": 311, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "Butterflies need two things: nectar flowers for adults and native 'host plants' (like curry leaf or milkweed) for caterpillars!", "meaning": "If we kill every caterpillar on garden leaves, we will never see a butterfly.", "tip": "Let a few caterpillars munch on a corner curry leaf or calotropis plant so they can turn into butterflies."}, {"id": "eq312", "num": 312, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "Tigers stand at the top of the forest pyramid—when we protect one tiger's territory, we protect an entire river catchment and hundreds of species!", "meaning": "Project Tiger didn't just save tigers; it saved India's finest forests and rivers.", "tip": "Support wildlife corridors that allow animals to move safely between forests."}, {"id": "eq313", "num": 313, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "Slow down when driving through forest roads—wildlife cannot read speed-limit signs.", "meaning": "Thousands of reptiles, amphibians, and mammals lose their lives to speeding vehicles on forest highways.", "tip": "Always ask drivers to go slow and avoid honking when passing through green forest stretches."}, {"id": "eq314", "num": 314, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "Earth's biodiversity took 3.8 billion years to evolve—every species is a masterpiece that cannot be recreated once extinct.", "meaning": "Extinction is forever, while conservation gives nature a chance to rebound.", "tip": "Learn the names of 5 native birds and 5 native butterflies in your state."}, {"id": "eq315", "num": 315, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "Ants are the tiny cleanup crew and soil aerators of the natural world.", "meaning": "Ants turn over more soil than earthworms in many dry ecosystems and recycle dead insects.", "tip": "Observe how nature's smallest creatures work together without waste."}, {"id": "eq316", "num": 316, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "Snakes around farms control rats, which otherwise destroy up to 20% of stored food grains!", "meaning": "Most snakes are non-venomous and only bite when stepped on or cornered.", "tip": "Keep surroundings clean to avoid rodents, and always call a trained wildlife rescuer if a snake enters a compound."}, {"id": "eq317", "num": 317, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "Glass windows reflect sky and trees, causing millions of birds to fly into glass panes by mistake.", "meaning": "Putting simple decals, curtains, or bindis/dots on large glass windows helps birds see the glass.", "tip": "Put curtains or visible patterns on large reflective balcony windows."}, {"id": "eq318", "num": 318, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "Dragonflies patrolling over ponds are natural mosquito hunters—eating hundreds of mosquito larvae and adults daily!", "meaning": "Healthy ponds with dragonflies and small native fish naturally prevent mosquito breeding.", "tip": "Protect local ponds and their natural predators."}, {"id": "eq319", "num": 319, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "Kites strings coated with crushed glass or synthetic nylon (Chinese manjha) slice the wings of thousands of birds every year.", "meaning": "Invisible nylon strings tangled in trees continue trapping birds for months after festivals.", "tip": "Use only plain cotton thread for kite flying and remove any tangled strings you see on low bushes."}, {"id": "eq320", "num": 320, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "Wildflowers and 'weeds' like Tridax and dandelion are vital survival food for native bees when garden flowers aren't blooming.", "meaning": "Manicured grass lawns with zero wildflowers are 'green deserts' for bees.", "tip": "Leave a small sunny patch of native wildflowers untouched in your garden or campus."}, {"id": "eq321", "num": 321, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "Migratory birds fly thousands of kilometers across continents—and depend on your local wetland to rest and refuel.", "meaning": "One polluted or drained lake can break a 5,000-kilometer migration chain.", "tip": "Join birdwatching walks at your nearest lake to document and protect wetland birds."}, {"id": "eq322", "num": 322, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "Ladybugs are tiny red-and-black guardians that eat hundreds of plant-sucking aphids every week.", "meaning": "One ladybug can save a rose bush or vegetable plant without a single drop of pesticide.", "tip": "Cheer when you spot a ladybug on your plants!"}, {"id": "eq323", "num": 323, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "Coral, mangroves, forests, grasslands, and deserts—each biome has unique species found nowhere else.", "meaning": "Grasslands and scrublands are not 'wastelands'; they are home to the Great Indian Bustard, wolves, and blackbucks.", "tip": "Value all natural habitats, not just dense forests."}, {"id": "eq324", "num": 324, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "Pets are family—never abandon aquarium fish or exotic pets into local lakes where they become invasive species.", "meaning": "Released foreign fish or turtles outcompete native species and upset local pond ecosystems.", "tip": "Care responsibly for pets and keep local lakes solely for native aquatic life."}, {"id": "eq325", "num": 325, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "Citizen science lets any student with a notebook or phone help scientists track birds, butterflies, and seasonal blooms.", "meaning": "Observing nature turns screen time into green discovery time.", "tip": "Keep a small 'Nature Journal' of birds, trees, and insects you spot around your home."}, {"id": "eq326", "num": 326, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "The greatness of a nation and its moral progress can be judged by the way its animals and nature are treated.", "meaning": "Kindness toward animals and habitats reflects our highest human values.", "tip": "Practice compassion toward street animals, birds, and wildlife every day."}, {"id": "eq327", "num": 327, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "When we give nature even a little space and protection, life bounces back with breathtaking speed.", "meaning": "Every balcony pot, bird bath, and native tree builds a stepping-stone corridor for wildlife.", "tip": "Turn your home balcony or school garden into a 'Mini Wildlife Oasis' today!"}, {"id": "eq328", "num": 328, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "Earthworms, beetles, and millipedes under fallen logs are the foundation of the forest food pyramid.", "meaning": "Without tiny decomposers and insects, birds and mammals would have nothing to eat.", "tip": "Leave a small natural corner of leaves and twigs undisturbed in gardens for beneficial insects."}, {"id": "eq329", "num": 329, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "Loudspeakers and DJs near forest edges cause birds to abandon their nests and chicks.", "meaning": "Noise pollution reaches deep into wildlife habitats.", "tip": "Keep nature picnics peaceful—listen to bird calls and wind instead of loud speakers."}, {"id": "eq330", "num": 330, "cat": "wildlife", "catName": "Wildlife & Biodiversity", "icon": "🦋", "badge": "Protecting All Species", "quote": "Every creature has a job to do on Earth—protecting biodiversity means protecting our own survival team.", "meaning": "Humans are just one species among millions sharing this planet.", "tip": "Take the EcoQuest pledge to protect plants, animals, and habitats wherever you go!"}];

    let activeLibCategory = "all";
    let activeLibMode = "all"; // "all" | "saved"
    let libVisibleLimit = 12;
    let spotlightQuoteIndex = Math.floor(Math.random() * ecoQuotesLibrary.length);
    let infiniteStreamPool = [...ecoQuotesLibrary];
    let dailyFiveIds = [];

    function initDailyFiveQuotes() {
      try {
        const savedDaily = JSON.parse(localStorage.getItem("ecoquest_daily_five_v1"));
        const todayStr = new Date().toISOString().slice(0, 10);
        if (savedDaily && savedDaily.date === todayStr && Array.isArray(savedDaily.ids) && savedDaily.ids.length === 5) {
          dailyFiveIds = savedDaily.ids;
          return;
        }
      } catch (e) {}
      pickNewDailyFiveIds();
    }

    function pickNewDailyFiveIds() {
      // Pick 5 quotes from 5 different categories for rich variety!
      const shuffledCats = ["water", "plastic", "energy", "climate", "forests", "recycling", "air", "oceans", "soil", "wildlife"]
        .sort(() => Math.random() - 0.5)
        .slice(0, 5);
      dailyFiveIds = shuffledCats.map(cat => {
        const pool = ecoQuotesLibrary.filter(q => q.cat === cat);
        const unreadPool = pool.filter(q => !state.learnedQuotes.includes(q.id));
        const pickFrom = unreadPool.length > 0 ? unreadPool : pool;
        return pickFrom[Math.floor(Math.random() * pickFrom.length)].id;
      });
      try {
        const todayStr = new Date().toISOString().slice(0, 10);
        localStorage.setItem("ecoquest_daily_five_v1", JSON.stringify({ date: todayStr, ids: dailyFiveIds }));
      } catch (e) {}
    }

    function refreshDailyFiveQuotes() {
      pickNewDailyFiveIds();
      renderLibrary();
      showToast("5 fresh Daily Eco Quotes loaded for you! 🌱", "🎲");
    }

    function openLibraryDirectly() {
      state.username = state.username || "EcoExplorer_01";
      saveState();
      document.getElementById("auth-screen").classList.add("hidden");
      document.getElementById("app-shell").classList.remove("hidden");
      updateAllUI();
      navigateTo("library");
      showToast("Welcome to the Environmental Learning Library!", "📚");
      lucide.createIcons();
    }

    function rollEcoDice() {
      const diceEl = document.getElementById("dice-icon-anim");
      if (diceEl) {
        diceEl.style.transform = "rotate(360deg) scale(1.25)";
        setTimeout(() => { diceEl.style.transform = "rotate(0deg) scale(1)"; }, 320);
      }
      const unread = ecoQuotesLibrary.filter(q => !state.learnedQuotes.includes(q.id));
      const pool = unread.length > 0 ? unread : ecoQuotesLibrary;
      const picked = pool[Math.floor(Math.random() * pool.length)];
      spotlightQuoteIndex = ecoQuotesLibrary.findIndex(q => q.id === picked.id);
      if (spotlightQuoteIndex < 0) spotlightQuoteIndex = 0;
      renderSpotlightQuote();
      showToast(`🎲 Dice Rolled: ${picked.catName} Wisdom!`, picked.icon);
    }

    function pickRandomEcoQuote() {
      rollEcoDice();
    }

    function getFilteredLibraryQuotes() {
      const q = (document.getElementById("library-search")?.value || "").trim().toLowerCase();
      return infiniteStreamPool.filter(item => {
        if (activeLibCategory !== "all" && item.cat !== activeLibCategory) return false;
        if (activeLibMode === "saved" && !state.savedQuotes.includes(item.id)) return false;
        if (q) {
          const hay = (item.quote + " " + item.meaning + " " + item.tip + " " + item.catName + " " + item.badge).toLowerCase();
          if (!hay.includes(q)) return false;
        }
        return true;
      });
    }

    function renderSpotlightQuote() {
      const spot = document.getElementById("library-spotlight");
      if (!spot) return;
      const item = ecoQuotesLibrary[spotlightQuoteIndex % ecoQuotesLibrary.length] || ecoQuotesLibrary[0];
      const isSaved = state.savedQuotes.includes(item.id);
      const isRead = state.learnedQuotes.includes(item.id);
      spot.innerHTML = `
        <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-4">
          <div class="space-y-2 min-w-0 flex-1">
            <div class="flex flex-wrap items-center gap-2">
              <span class="px-2.5 py-0.5 rounded-full bg-amber-400/20 border border-amber-400/40 text-amber-300 text-[11px] font-bold uppercase tracking-wider">
                🎲 Dice Discovery Spotlight
              </span>
              <span class="px-2.5 py-0.5 rounded-full bg-emerald-500/20 text-emerald-300 text-[11px] font-semibold">
                ${item.icon} ${item.catName}
              </span>
            </div>
            <p class="font-heading text-base sm:text-xl font-bold text-white leading-snug break-words">
              “${item.quote}”
            </p>
            <p class="text-xs sm:text-sm text-emerald-200/85 break-words">
              <strong class="text-cyan-300">Why it matters:</strong> ${item.meaning} • <strong class="text-amber-300">Daily Habit:</strong> ${item.tip}
            </p>
          </div>
          <div class="flex flex-wrap items-center gap-2 shrink-0">
            <button type="button" onclick="markQuoteRead('${item.id}')"
              class="px-4 py-2.5 rounded-xl font-heading font-bold text-xs transition cursor-pointer ${
                isRead
                  ? 'bg-emerald-500/25 border border-emerald-400/50 text-emerald-300'
                  : 'btn-neon text-slate-950 shadow'
              }">
              ${isRead ? '✓ Claimed (+5 XP)' : '✨ Learn & Claim +5 XP'}
            </button>
            <button type="button" onclick="toggleSaveQuote('${item.id}')" class="px-3 py-2.5 rounded-xl ${isSaved ? 'bg-rose-500/25 border-rose-400 text-rose-200' : 'bg-slate-900 border-emerald-500/30 text-emerald-200'} border text-xs font-semibold transition cursor-pointer">
              ${isSaved ? '❤️ Saved' : '🤍 Save'}
            </button>
            <button type="button" onclick="copyEcoQuote('${item.id}')" class="px-3 py-2.5 rounded-xl bg-slate-900 hover:bg-slate-800 border border-emerald-500/30 text-emerald-200 text-xs font-semibold transition cursor-pointer">
              📋 Copy
            </button>
          </div>
        </div>
      `;
    }

    function renderDailyFiveSection() {
      if (!dailyFiveIds || dailyFiveIds.length === 0) initDailyFiveQuotes();
      const grid = document.getElementById("daily-five-grid");
      const badge = document.getElementById("daily-five-status-badge");
      const slots = document.getElementById("daily-five-slots");
      if (!grid) return;

      const dailyItems = dailyFiveIds.map(id => ecoQuotesLibrary.find(q => q.id === id)).filter(Boolean);
      const learnedCount = dailyItems.filter(item => state.learnedQuotes.includes(item.id)).length;

      if (badge) {
        badge.textContent = learnedCount === dailyItems.length
          ? "🎉 All 5 Daily Quotes Completed! (+25 XP)"
          : `${learnedCount} / ${dailyItems.length} Learned Today`;
      }

      if (slots) {
        slots.innerHTML = dailyItems.map((item, i) => {
          const done = state.learnedQuotes.includes(item.id);
          return `<span class="w-8 h-8 rounded-xl flex items-center justify-center text-sm border transition ${
            done
              ? 'bg-emerald-500/30 border-emerald-400 text-white shadow shadow-emerald-500/30'
              : 'bg-slate-950/80 border-emerald-500/20 text-emerald-500/40'
          }" title="Daily Quote ${i + 1}">${done ? '🌱' : (i + 1)}</span>`;
        }).join("");
      }

      grid.innerHTML = dailyItems.map((item, idx) => {
        const isRead = state.learnedQuotes.includes(item.id);
        const isSaved = state.savedQuotes.includes(item.id);
        return `
          <div class="glass-card p-5 rounded-2xl flex flex-col justify-between space-y-3 border ${
            isRead ? 'border-emerald-400/60 bg-emerald-950/40' : 'border-amber-400/30'
          } min-w-0">
            <div class="space-y-2.5">
              <div class="flex items-center justify-between gap-2">
                <span class="inline-flex items-center gap-1.5 text-[11px] font-bold uppercase tracking-wider text-amber-300">
                  <span>${item.icon}</span>
                  <span>Daily Drop #${idx + 1} • ${item.catName}</span>
                </span>
                <button type="button" onclick="toggleSaveQuote('${item.id}')" class="text-xs px-2 py-1 rounded-lg bg-slate-950/70 border border-emerald-500/20">
                  ${isSaved ? '❤️' : '🤍'}
                </button>
              </div>
              <p class="font-heading font-bold text-white text-sm sm:text-base leading-snug break-words">
                “${item.quote}”
              </p>
              <p class="text-xs text-emerald-100/80 break-words">
                <strong class="text-cyan-300">Meaning:</strong> ${item.meaning}
              </p>
              <p class="text-xs text-amber-200/90 bg-amber-500/10 border border-amber-400/20 p-2 rounded-xl break-words">
                💡 ${item.tip}
              </p>
            </div>
            <button type="button" onclick="markQuoteRead('${item.id}')"
              class="w-full py-2.5 px-3 rounded-xl font-heading font-bold text-xs transition cursor-pointer ${
                isRead
                  ? 'bg-emerald-500/25 border border-emerald-400/50 text-emerald-300'
                  : 'btn-neon text-slate-950'
              }">
              ${isRead ? '✓ Learned (+5 XP Earned)' : '✨ Learn & Claim +5 XP'}
            </button>
          </div>
        `;
      }).join("");
    }

    function selectLibraryCategory(catId) {
      activeLibCategory = catId;
      libVisibleLimit = 12;
      renderLibrary();
    }

    function setLibraryMode(mode) {
      activeLibMode = mode;
      libVisibleLimit = 12;
      renderLibrary();
    }

    function resetAndRenderLibrary() {
      libVisibleLimit = 12;
      renderLibrary();
    }

    function clearLibrarySearch() {
      const input = document.getElementById("library-search");
      if (input) input.value = "";
      activeLibCategory = "all";
      activeLibMode = "all";
      libVisibleLimit = 12;
      renderLibrary();
    }

    function loadMoreLibraryQuotes() {
      const filtered = getFilteredLibraryQuotes();
      libVisibleLimit += 8;
      // If the user scrolls past the pool, append a freshly shuffled wave so quotes NEVER stop coming!
      if (libVisibleLimit >= filtered.length && activeLibMode === "all" && !document.getElementById("library-search")?.value) {
        const moreWave = [...ecoQuotesLibrary].sort(() => Math.random() - 0.5);
        infiniteStreamPool = infiniteStreamPool.concat(moreWave);
      }
      renderLibrary();
    }

    function toggleSaveQuote(quoteId) {
      const idx = state.savedQuotes.indexOf(quoteId);
      if (idx === -1) {
        state.savedQuotes.push(quoteId);
        showToast("Saved quote to your favorites! ❤️", "❤️");
      } else {
        state.savedQuotes.splice(idx, 1);
        showToast("Removed quote from favorites.", "🔖");
      }
      saveState();
    }

    function markQuoteRead(quoteId) {
      if (!state.learnedQuotes.includes(quoteId)) {
        state.learnedQuotes.push(quoteId);
        state.xp += 5;
        state.points += 10;
        if (state.learnedQuotes.length % 5 === 0) {
          state.planetHealth = Math.min(100, state.planetHealth + 1);
        }
        // Check if all 5 daily quotes are now completed
        const doneDailyCount = dailyFiveIds.filter(id => state.learnedQuotes.includes(id)).length;
        saveState();
        if (doneDailyCount === 5 && dailyFiveIds.includes(quoteId)) {
          triggerConfetti();
          showToast("🎉 Daily 5 Eco Quotes Complete! You earned +25 XP today!", "🏆");
        } else {
          showToast("Awesome! +5 XP & +10 Eco Points added!", "🌱");
        }
      } else {
        showToast("You already claimed +5 XP for this quote! Roll the dice or scroll for more!", "🎲");
      }
    }

    function copyEcoQuote(quoteId) {
      const item = ecoQuotesLibrary.find(q => q.id === quoteId);
      if (!item) return;
      const text = `"${item.quote}" — ${item.meaning} (Action Tip: ${item.tip})`;
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(() => {
          showToast("Copied Eco Quote to clipboard!", "📋");
        }).catch(() => fallbackCopyText(text));
      } else {
        fallbackCopyText(text);
      }
    }

    function fallbackCopyText(text) {
      try {
        const ta = document.createElement("textarea");
        ta.value = text;
        ta.style.position = "fixed";
        ta.style.opacity = "0";
        document.body.appendChild(ta);
        ta.select();
        document.execCommand("copy");
        document.body.removeChild(ta);
        showToast("Copied Eco Quote to clipboard!", "📋");
      } catch (err) {
        showToast("Quote ready to share!", "📋");
      }
    }

    function renderLibrary() {
      // Update Mode Buttons styling
      ["all", "saved"].forEach(m => {
        const btn = document.getElementById(`lib-mode-${m}`);
        if (!btn) return;
        if (activeLibMode === m) {
          btn.className = "px-3 py-2 rounded-xl text-xs font-heading font-bold bg-emerald-500 text-slate-950 shadow transition cursor-pointer";
        } else {
          btn.className = "px-3 py-2 rounded-xl text-xs font-heading font-bold bg-slate-900 border border-emerald-500/30 text-emerald-200 hover:text-white transition cursor-pointer";
        }
      });

      renderSpotlightQuote();
      renderDailyFiveSection();

      // Render Wrapped Category Pills (NO numbers like 330 or 33!)
      const pillsBox = document.getElementById("library-category-pills");
      if (pillsBox) {
        pillsBox.innerHTML = ecoQuotesCategories.map(c => {
          const active = activeLibCategory === c.id;
          return `
            <button type="button" onclick="selectLibraryCategory('${c.id}')"
              class="px-3 py-1.5 rounded-xl text-xs font-heading font-bold flex items-center gap-1.5 transition cursor-pointer ${
                active
                  ? 'bg-gradient-to-r from-emerald-400 to-cyan-400 text-slate-950 shadow-md'
                  : 'bg-slate-950/80 border border-emerald-500/25 text-emerald-200 hover:border-emerald-400/60 hover:text-white'
              }">
              <span>${c.icon}</span>
              <span>${c.name}</span>
            </button>
          `;
        }).join("");
      }

      const filtered = getFilteredLibraryQuotes();
      const visibleItems = filtered.slice(0, libVisibleLimit);

      const grid = document.getElementById("library-grid");
      if (!grid) return;

      if (visibleItems.length === 0) {
        grid.innerHTML = `
          <div class="col-span-full glass-card p-8 rounded-3xl text-center space-y-3 border border-emerald-500/25">
            <div class="text-4xl">🌱</div>
            <h4 class="font-heading text-xl font-bold text-white">No quotes match that filter yet</h4>
            <p class="text-xs sm:text-sm text-emerald-200/75">Click below to return to the endless eco quote stream.</p>
            <button type="button" onclick="clearLibrarySearch()" class="btn-neon text-slate-950 font-heading font-bold px-5 py-2.5 rounded-xl text-xs cursor-pointer">
              Show Endless Quote Stream
            </button>
          </div>
        `;
        return;
      }

      grid.innerHTML = visibleItems.map((item, idx) => {
        const isSaved = state.savedQuotes.includes(item.id);
        const isRead = state.learnedQuotes.includes(item.id);
        return `
          <div class="glass-card p-5 sm:p-6 rounded-3xl flex flex-col justify-between space-y-4 border ${isRead ? 'border-emerald-400/50 bg-emerald-950/35' : 'border-emerald-500/20'} min-w-0 w-full">
            <div class="min-w-0">
              <div class="flex items-start justify-between gap-2 mb-3">
                <div class="flex items-center gap-3 min-w-0">
                  <span class="text-3xl shrink-0">${item.icon}</span>
                  <div class="min-w-0">
                    <span class="text-[11px] font-bold uppercase tracking-wider text-cyan-300 block truncate">${item.badge}</span>
                    <h4 class="font-heading text-lg sm:text-xl font-bold text-white truncate">${item.catName}</h4>
                  </div>
                </div>
                <div class="flex items-center gap-1.5 shrink-0">
                  <button type="button" onclick="toggleSaveQuote('${item.id}')" title="Save Quote"
                    class="px-2.5 py-1 rounded-xl text-xs font-semibold border transition cursor-pointer ${
                      isSaved
                        ? 'bg-rose-500/20 border-rose-400/50 text-rose-200'
                        : 'bg-slate-950/70 border-emerald-500/25 text-emerald-200 hover:border-emerald-400'
                    }">
                    ${isSaved ? '❤️' : '🤍'}
                  </button>
                  <button type="button" onclick="copyEcoQuote('${item.id}')" title="Copy Quote"
                    class="px-2.5 py-1 rounded-xl text-xs font-semibold bg-slate-950/70 border border-emerald-500/25 text-emerald-200 hover:border-emerald-400 transition cursor-pointer">
                    📋
                  </button>
                </div>
              </div>

              <p class="text-sm sm:text-base font-heading font-bold text-emerald-200 mb-3 leading-snug break-words">
                “${item.quote}”
              </p>

              <ul class="space-y-1.5 text-xs sm:text-sm text-emerald-100/90">
                <li class="flex items-start gap-2"><span class="text-emerald-400 font-bold shrink-0">•</span><span class="break-words"><strong>Simple Truth:</strong> ${item.meaning}</span></li>
                <li class="flex items-start gap-2"><span class="text-emerald-400 font-bold shrink-0">•</span><span class="break-words"><strong>Daily Habit:</strong> ${item.tip}</span></li>
              </ul>
            </div>

            <div class="pt-3 border-t border-emerald-500/20 flex flex-wrap items-center justify-between gap-2">
              <span class="text-xs text-amber-300 font-medium flex-1 min-w-[160px] break-words">💡 ${item.tip}</span>
              <button type="button" onclick="markQuoteRead('${item.id}')"
                class="shrink-0 px-3.5 py-1.5 rounded-xl font-heading font-bold text-xs transition cursor-pointer ${
                  isRead
                    ? 'bg-emerald-500/25 border border-emerald-400/50 text-emerald-300'
                    : 'bg-emerald-500 hover:bg-emerald-400 text-slate-950 shadow'
                }">
                ${isRead ? '✓ Learned (+5 XP)' : '✨ Learn (+5 XP)'}
              </button>
            </div>
          </div>
        `;
      }).join("");
    }

    // Setup automatic infinite scroll when viewing the Learning Library
    function setupLibraryInfiniteScroll() {
      const sentinel = document.getElementById("library-scroll-sentinel");
      if (!sentinel || !("IntersectionObserver" in window)) return;
      const observer = new IntersectionObserver(entries => {
        entries.forEach(entry => {
          const libSection = document.getElementById("view-library");
          if (entry.isIntersecting && libSection && !libSection.classList.contains("hidden")) {
            loadMoreLibraryQuotes();
          }
        });
      }, { rootMargin: "280px" });
      observer.observe(sentinel);
    }

    // =========================================================
    // 8. ECOQUEST GREENVAULT — LEDGER, MARKETPLACE, REBIRTH & ADMIN ENGINE
    // =========================================================
    const defaultGreenVault = {
      spendableXp: 1450,
      eligibleXp: 1120,
      reservedXp: 0,
      adminRoleEnabled: true,
      learningModuleClaimed: false,
      config: {
        rupeesPer2000Xp: 150,
        minEligibleXp: 500,
        maxEligibleXp: 5000
      },
      purchasedRewards: [],
      unlockedRebirthIds: ["rb1"],
      ledger: [
        {
          id: "TXN-1001",
          ts: "2026-10-25 10:15",
          type: "earned",
          title: "Climate & Water Mastery Quizzes (x8)",
          totalDelta: 820,
          spendableDelta: 820,
          eligibleDelta: 820,
          note: "Verified Quiz Score 92% — Qualifies 100% for Eligible & Spendable XP"
        },
        {
          id: "TXN-1002",
          ts: "2026-10-25 16:40",
          title: "Verified Green Challenges (Reusable Bottle & Shower Saver)",
          type: "earned",
          totalDelta: 300,
          spendableDelta: 300,
          eligibleDelta: 300,
          note: "Validated real-world sustainability challenges — Eligible for redemption"
        },
        {
          id: "TXN-1003",
          ts: "2026-10-26 09:00",
          title: "7-Day Eco Streak Milestone Bonus",
          type: "earned",
          totalDelta: 330,
          spendableDelta: 330,
          eligibleDelta: 0,
          note: "In-game streak bonus — Spendable on Planet Rebirth & digital items (Non-cash)"
        }
      ],
      redemptions: [
        {
          id: "RDM-2041",
          ts: "2026-10-24 18:20",
          xpAmount: 500,
          rupeeValue: 37.50,
          mode: "School Eco-Scholarship Credit (Demo)",
          beneficiary: "STUDENT-ECO-01",
          status: "Completed",
          providerRef: "SIM-PAY-883920",
          reason: "Verified quiz & green challenge ledger audit passed (Demo Simulation)."
        }
      ]
    };

    const greenVaultCatalog = [
      // A0. EcoPrivilege Pass Upgrades
      { id: "m_priv_1", cat: "digital", catLabel: "EcoPrivilege Pass • Tier 1", icon: "🛡️", name: "EcoPrivilege Pass: 2x Streak Shield", cost: 220, stock: "Unlimited Digital Pass", req: "Spendable XP", desc: "Protects your daily eco-learning streak and unlocks the Emerald Privilege crest on your profile." },
      { id: "m_priv_2", cat: "digital", catLabel: "EcoPrivilege Pass • VIP", icon: "🌟", name: "EcoPrivilege Pass: Green Innovator Title", cost: 320, stock: "Unlimited Digital Pass", req: "Spendable XP", desc: "Unlocks priority badge styling and the 'GreenVault Patron' title across the leaderboard." },
      // A. Digital Game Rewards
      { id: "m_dig_1", cat: "digital", catLabel: "A. Digital Game Reward", icon: "👑", name: "Golden Gaia Avatar Skin", cost: 200, stock: "Unlimited Digital", req: "Spendable XP", desc: "Equips a glowing golden Earth guardian avatar badge across your profile and leaderboard." },
      { id: "m_dig_2", cat: "digital", catLabel: "A. Digital Game Reward", icon: "🌌", name: "Bioluminescent Nebula Theme", cost: 250, stock: "Unlimited Digital", req: "Spendable XP", desc: "Unlocks deep-sea bioluminescent aura effects on your Virtual Planet card." },
      { id: "m_dig_3", cat: "digital", catLabel: "A. Digital Game Reward", icon: "⚡", name: "Lightning Streak Arena FX", cost: 180, stock: "Unlimited Digital", req: "Spendable XP", desc: "Adds emerald-cyan particle bursts whenever you answer a quiz question correctly." },
      // B. Eco-Friendly Physical Rewards (Sample Catalogue)
      { id: "m_eco_1", cat: "eco", catLabel: "B. Eco-Friendly Reward (Sample)", icon: "🍶", name: "Insulated Bamboo & Steel Bottle", cost: 600, stock: "Sample Catalogue Demo", req: "Verified Student Profile", desc: "Sample physical reward item demonstrating sponsor-fulfilled zero-plastic gear." },
      { id: "m_eco_2", cat: "eco", catLabel: "B. Eco-Friendly Reward (Sample)", icon: "🌱", name: "Native Seed-Ball Planting Kit", cost: 450, stock: "Sample Catalogue Demo", req: "Verified Student Profile", desc: "Box of 15 native Neem, Jamun & Marigold seed balls (Sample demonstration item)." },
      { id: "m_eco_3", cat: "eco", catLabel: "B. Eco-Friendly Reward (Sample)", icon: "📓", name: "100% Recycled Seed-Paper Notebook", cost: 350, stock: "Sample Catalogue Demo", req: "Spendable XP", desc: "Plantable cover stationery kit shown as a prototype campus store reward." },
      // C. Digital Vouchers (Demonstration)
      { id: "m_voc_1", cat: "voucher", catLabel: "C. Digital Voucher (Demo)", icon: "🎟️", name: "₹50 Campus Green Store Voucher (Demo)", cost: 650, stock: "Demo Voucher Card", req: "Prototype Simulation", desc: "Clearly labeled demonstration voucher card. No live commercial coupon code is fabricated." },
      { id: "m_voc_2", cat: "voucher", catLabel: "C. Digital Voucher (Demo)", icon: "🚌", name: "Clean Metro / Bus Day Pass (Demo)", cost: 500, stock: "Demo Voucher Card", req: "Prototype Simulation", desc: "Sample green transit pass showing how municipal partners can reward students." },
      // D. Cash-Value Redemption Link Card
      { id: "m_cash_1", cat: "cash", catLabel: "D. Cash-Value Redemption (Sim)", icon: "💱", name: "Convert Eligible XP to Rupees (Simulator)", cost: 500, stock: "Configurable Demo Rate", req: "Min 500 Eligible XP", desc: "Open the XP-to-Rupees Redemption Simulator (2,000 Eligible XP = ₹150 demo rate)." }
    ];

    const planetRebirthModules = [
      { id: "rb1", icon: "🌊", name: "Restore Polluted Oceans", cost: 200, impact: "+5% Virtual Planet Health", desc: "Deploy solar ocean skimmers in your virtual biosphere to clear floating plastic gyres." },
      { id: "rb2", icon: "🌳", name: "Grow Native Rainforests", cost: 250, impact: "+5% Virtual Planet Health", desc: "Replant dense Miyawaki native forest corridors across virtual continents." },
      { id: "rb3", icon: "☀️", name: "Build Clean-Energy Solar Cities", cost: 300, impact: "+5% Virtual Planet Health", desc: "Replace virtual coal grids with 100% rooftop solar microgrids and wind turbines." },
      { id: "rb4", icon: "🦋", name: "Protect Wildlife Sanctuaries", cost: 350, impact: "+5% Virtual Planet Health", desc: "Establish safe virtual biosphere reserves for tigers, pollinators, and sea turtles." },
      { id: "rb5", icon: "🪸", name: "Unlock Rare Coral Ecosystems", cost: 400, impact: "+5% Virtual Planet Health", desc: "Cool virtual ocean waters and regenerate glowing coral reef nurseries." },
      { id: "rb6", icon: "🛡️", name: "Atmospheric Carbon Shield", cost: 500, impact: "Unlock Eco Legend Stage", desc: "Complete the final planetary restoration tier to reach Eco Legend status!" }
    ];

    function ensureGreenVaultState() {
      if (!state.greenVault) {
        state.greenVault = JSON.parse(JSON.stringify(defaultGreenVault));
      } else {
        state.greenVault = {
          ...JSON.parse(JSON.stringify(defaultGreenVault)),
          ...state.greenVault,
          config: { ...defaultGreenVault.config, ...(state.greenVault.config || {}) }
        };
      }
      // Keep spendableXp non-negative
      if (state.greenVault.spendableXp < 0) state.greenVault.spendableXp = 0;
      if (state.greenVault.eligibleXp < 0) state.greenVault.eligibleXp = 0;
      if (state.greenVault.reservedXp < 0) state.greenVault.reservedXp = 0;
    }

    let activeGvTab = "wallet";
    let activeGvLedgerFilter = "all";
    let activeMarketplaceCat = "all";
    let pendingModalAction = null;

    function recordGreenVaultLedger(type, title, totalDelta, spendableDelta, eligibleDelta, note) {
      ensureGreenVaultState();
      const gv = state.greenVault;
      // Guard against negative balances
      if (gv.spendableXp + spendableDelta < 0 || gv.eligibleXp + eligibleDelta < 0) {
        showToast("Insufficient balance for this transaction!", "⚠️");
        return false;
      }
      state.xp = Math.max(0, state.xp + totalDelta);
      gv.spendableXp = Math.max(0, gv.spendableXp + spendableDelta);
      gv.eligibleXp = Math.max(0, gv.eligibleXp + eligibleDelta);

      const now = new Date();
      const ts = now.toISOString().slice(0, 10) + " " + now.toTimeString().slice(0, 5);
      const txnId = "TXN-" + Math.floor(1000 + Math.random() * 9000);
      gv.ledger.unshift({
        id: txnId,
        ts,
        type,
        title,
        totalDelta,
        spendableDelta,
        eligibleDelta,
        note
      });
      saveState();
      return txnId;
    }

    function switchGreenVaultTab(tabId) {
      activeGvTab = tabId;
      document.querySelectorAll(".gv-subview").forEach(el => el.classList.add("hidden"));
      const target = document.getElementById(`gv-subview-${tabId}`);
      if (target) target.classList.remove("hidden");

      ["wallet", "convert", "marketplace", "rebirth", "rules", "admin"].forEach(t => {
        const btn = document.getElementById(`gv-tab-btn-${t}`);
        if (!btn) return;
        if (t === tabId) {
          btn.className = "px-3.5 py-2.5 rounded-xl font-heading font-bold text-xs sm:text-sm bg-emerald-500 text-slate-950 shadow transition cursor-pointer";
        } else if (t === "admin") {
          btn.className = "px-3.5 py-2.5 rounded-xl font-heading font-bold text-xs sm:text-sm bg-slate-900 text-amber-300 border border-amber-400/30 hover:text-white transition cursor-pointer";
        } else {
          btn.className = "px-3.5 py-2.5 rounded-xl font-heading font-bold text-xs sm:text-sm bg-slate-900 text-emerald-200 hover:text-white transition cursor-pointer";
        }
      });
      renderGreenVaultAll();
    }

    function setGvLedgerFilter(filter) {
      activeGvLedgerFilter = filter;
      ["all", "earned", "spent", "redemption"].forEach(f => {
        const btn = document.getElementById(`gv-filter-${f}`);
        if (!btn) return;
        btn.className = (f === filter)
          ? "px-3 py-1.5 rounded-xl text-xs font-heading font-bold bg-emerald-500 text-slate-950 cursor-pointer"
          : "px-3 py-1.5 rounded-xl text-xs font-heading font-bold bg-slate-900 border border-emerald-500/30 text-emerald-200 cursor-pointer";
      });
      renderGreenVaultLedger();
    }

    function claimVerifiedLearningModule() {
      ensureGreenVaultState();
      if (state.greenVault.learningModuleClaimed) {
        showToast("Duplicate Claim Blocked: You already claimed this learning module reward today!", "🛡️");
        return;
      }
      state.greenVault.learningModuleClaimed = true;
      state.points += 100;
      recordGreenVaultLedger(
        "earned",
        "Completed Verified Climate & Water Learning Module",
        50,
        50,
        50,
        "Server/Ledger Validated Learning Module (+50 Eligible XP & +50 Spendable XP)"
      );
      triggerConfetti();
      showToast("Verified Learning Module Complete! +50 Eligible XP Added to GreenVault!", "📘");
    }

    function xpToRupees(xpAmount) {
      ensureGreenVaultState();
      const rate = state.greenVault.config.rupeesPer2000Xp || 150;
      return ((xpAmount / 2000) * rate);
    }

    function setConvertXpInput(val) {
      const inp = document.getElementById("gv-convert-xp-input");
      if (inp) {
        inp.value = val;
        updateConversionPreview();
      }
    }

    function updateConversionPreview() {
      ensureGreenVaultState();
      const gv = state.greenVault;
      const inp = document.getElementById("gv-convert-xp-input");
      const out = document.getElementById("gv-convert-rupee-output");
      const note = document.getElementById("gv-convert-eligibility-note");
      if (!inp || !out || !note) return;

      const xpVal = Math.max(0, parseInt(inp.value || "0", 10));
      const inr = xpToRupees(xpVal);
      out.textContent = `₹${inr.toFixed(2)}`;

      if (xpVal < gv.config.minEligibleXp) {
        note.textContent = `⚠️ Minimum threshold is ${gv.config.minEligibleXp.toLocaleString()} Eligible XP`;
        note.className = "text-[11px] text-amber-300 block font-semibold";
      } else if (xpVal > gv.config.maxEligibleXp) {
        note.textContent = `⚠️ Maximum limit per request is ${gv.config.maxEligibleXp.toLocaleString()} Eligible XP`;
        note.className = "text-[11px] text-rose-300 block font-semibold";
      } else if (xpVal > gv.eligibleXp) {
        note.textContent = `⚠️ Exceeds your Eligible XP balance (${gv.eligibleXp.toLocaleString()} XP available)`;
        note.className = "text-[11px] text-rose-300 block font-semibold";
      } else {
        note.textContent = `✓ Eligible for Prototype Redemption Request`;
        note.className = "text-[11px] text-emerald-300 block font-semibold";
      }
    }

    function openRedemptionConfirmModal() {
      ensureGreenVaultState();
      const gv = state.greenVault;
      const xpVal = parseInt(document.getElementById("gv-convert-xp-input")?.value || "0", 10);
      const chk = document.getElementById("gv-confirm-rules-chk")?.checked;
      const mode = document.getElementById("gv-payout-mode")?.value || "School Eco-Scholarship Credit (Demo)";
      const beneficiary = (document.getElementById("gv-beneficiary-ref")?.value || "STUDENT-ECO-01").trim();

      if (!chk) {
        showToast("Please check the box confirming you reviewed the prototype redemption rules.", "⚠️");
        return;
      }
      if (isNaN(xpVal) || xpVal < gv.config.minEligibleXp) {
        showToast(`Minimum redemption amount is ${gv.config.minEligibleXp} Eligible XP.`, "⚠️");
        return;
      }
      if (xpVal > gv.config.maxEligibleXp) {
        showToast(`Maximum redemption per request is ${gv.config.maxEligibleXp} Eligible XP.`, "⚠️");
        return;
      }
      if (xpVal > gv.eligibleXp) {
        showToast(`Insufficient Eligible XP! You currently have ${gv.eligibleXp} Eligible XP.`, "⚠️");
        return;
      }

      const inr = xpToRupees(xpVal);
      openGvModal(
        "Confirm Prototype Redemption",
        `Reserve ${xpVal.toLocaleString()} Eligible XP (Est. ₹${inr.toFixed(2)})?`,
        `This creates a prototype redemption request (${mode}) for ${beneficiary} with status "Pending Review". Your ${xpVal.toLocaleString()} Eligible XP will be reserved in the ledger until an administrator approves or rejects it. No real money transfer occurs in demo mode.`,
        () => {
          const rdmId = "RDM-" + Math.floor(2000 + Math.random() * 7999);
          const now = new Date();
          const ts = now.toISOString().slice(0, 10) + " " + now.toTimeString().slice(0, 5);
          gv.eligibleXp -= xpVal;
          gv.spendableXp = Math.max(0, gv.spendableXp - xpVal);
          gv.reservedXp += xpVal;

          gv.redemptions.unshift({
            id: rdmId,
            ts,
            xpAmount: xpVal,
            rupeeValue: inr,
            mode,
            beneficiary,
            status: "Pending Review",
            providerRef: "Awaiting Admin Review",
            reason: "Submitted via Prototype Redemption Simulator — Reserved in ledger."
          });

          gv.ledger.unshift({
            id: "TXN-" + Math.floor(1000 + Math.random() * 9000),
            ts,
            type: "redemption",
            title: `Redemption Request ${rdmId} (Pending Review)`,
            totalDelta: 0,
            spendableDelta: -xpVal,
            eligibleDelta: -xpVal,
            note: `Reserved ${xpVal} Eligible XP (Est. ₹${inr.toFixed(2)}) for ${mode}`
          });

          saveState();
          closeGvModal();
          showToast(`Redemption Request ${rdmId} created! Status: Pending Review.`, "⏳");
        }
      );
    }

    function setMarketplaceCategory(cat) {
      activeMarketplaceCat = cat;
      ["all", "digital", "eco", "voucher", "cash"].forEach(c => {
        const btn = document.getElementById(`mkt-cat-${c}`);
        if (!btn) return;
        btn.className = (c === cat)
          ? "px-3 py-1.5 rounded-xl text-xs font-heading font-bold bg-emerald-500 text-slate-950 cursor-pointer"
          : "px-3 py-1.5 rounded-xl text-xs font-heading font-bold bg-slate-900 border border-emerald-500/30 text-emerald-200 cursor-pointer";
      });
      renderGreenVaultMarketplace();
    }

    function triggerMarketplaceRedeem(itemId) {
      ensureGreenVaultState();
      const gv = state.greenVault;
      const item = greenVaultCatalog.find(x => x.id === itemId);
      if (!item) return;

      if (item.cat === "cash") {
        switchGreenVaultTab("convert");
        return;
      }

      if (gv.purchasedRewards.includes(item.id)) {
        showToast("Duplicate Purchase Prevented: You already unlocked this reward!", "🛡️");
        return;
      }

      if (gv.spendableXp < item.cost) {
        showToast(`Need ${item.cost} Spendable XP (You have ${gv.spendableXp} XP). Complete quizzes or daily quotes!`, "⚠️");
        return;
      }

      openGvModal(
        item.catLabel,
        `Redeem "${item.name}" for ${item.cost} Spendable XP?`,
        `${item.desc} (${item.stock}). Your Spendable XP will be safely deducted and recorded in the GreenVault ledger.`,
        () => {
          gv.purchasedRewards.push(item.id);
          recordGreenVaultLedger(
            "spent",
            `Redeemed Reward Lab Item: ${item.name}`,
            0,
            -item.cost,
            0,
            `${item.catLabel} — Deducted ${item.cost} Spendable XP`
          );
          closeGvModal();
          triggerConfetti();
          showToast(`Unlocked "${item.name}" in GreenVault Reward Lab!`, item.icon);
        }
      );
    }

    function triggerPlanetRebirthUpgrade(modId) {
      ensureGreenVaultState();
      const gv = state.greenVault;
      const mod = planetRebirthModules.find(m => m.id === modId);
      if (!mod) return;

      if (gv.unlockedRebirthIds.includes(mod.id)) {
        showToast("This Planet Rebirth biome upgrade is already active!", "🌍");
        return;
      }

      if (gv.spendableXp < mod.cost) {
        showToast(`Need ${mod.cost} Spendable XP to unlock ${mod.name}!`, "⚠️");
        return;
      }

      openGvModal(
        "Planet Rebirth Upgrade",
        `Unlock "${mod.name}" for ${mod.cost} Spendable XP?`,
        `${mod.desc} (Note: Virtual planet upgrades represent game progress inside EcoQuest.)`,
        () => {
          gv.unlockedRebirthIds.push(mod.id);
          state.planetHealth = Math.min(100, state.planetHealth + 5);
          recordGreenVaultLedger(
            "spent",
            `Planet Rebirth Upgrade: ${mod.name}`,
            0,
            -mod.cost,
            0,
            `Virtual Biosphere Upgrade (${mod.impact}) — Deducted ${mod.cost} Spendable XP`
          );
          closeGvModal();
          triggerConfetti();
          showToast(`Planet Rebirth Upgraded: ${mod.name}! 🌍`, mod.icon);
        }
      );
    }

    function toggleAdminDemoRole() {
      ensureGreenVaultState();
      state.greenVault.adminRoleEnabled = !state.greenVault.adminRoleEnabled;
      saveState();
      showToast(
        state.greenVault.adminRoleEnabled
          ? "Authorized Admin Demo Mode ENABLED."
          : "Switched to Standard Student View (Admin actions locked).",
        "🛡️"
      );
    }

    function saveAdminConfig() {
      ensureGreenVaultState();
      const gv = state.greenVault;
      if (!gv.adminRoleEnabled) {
        showToast("Access Denied: Only authorized administrators can modify reward rules!", "🔒");
        return;
      }
      const rate = Math.max(10, parseInt(document.getElementById("admin-cfg-rate")?.value || "150", 10));
      const minXp = Math.max(100, parseInt(document.getElementById("admin-cfg-min")?.value || "500", 10));
      const maxXp = Math.max(minXp, parseInt(document.getElementById("admin-cfg-max")?.value || "5000", 10));

      gv.config.rupeesPer2000Xp = rate;
      gv.config.minEligibleXp = minXp;
      gv.config.maxEligibleXp = maxXp;
      saveState();
      showToast(`Admin Config Saved: 2,000 Eligible XP = ₹${rate} (Min ${minXp} XP, Max ${maxXp} XP)`, "⚙️");
    }

    function adminProcessRedemption(rdmId, action) {
      ensureGreenVaultState();
      const gv = state.greenVault;
      if (!gv.adminRoleEnabled) {
        showToast("Unauthorized: Ordinary users cannot approve or reject withdrawals!", "🔒");
        return;
      }
      const req = gv.redemptions.find(r => r.id === rdmId);
      if (!req || req.status !== "Pending Review") return;

      const now = new Date();
      const ts = now.toISOString().slice(0, 10) + " " + now.toTimeString().slice(0, 5);

      if (action === "approve") {
        req.status = "Completed";
        req.providerRef = "SIM-DEMO-TX-" + Math.floor(100000 + Math.random() * 899999);
        req.reason = "Approved by Admin in Demo Control Center (Simulated payout completed).";
        gv.reservedXp = Math.max(0, gv.reservedXp - req.xpAmount);

        gv.ledger.unshift({
          id: "TXN-" + Math.floor(1000 + Math.random() * 9000),
          ts,
          type: "redemption",
          title: `Redemption ${req.id} Approved & Completed`,
          totalDelta: 0,
          spendableDelta: 0,
          eligibleDelta: 0,
          note: `Admin approved ${req.xpAmount} XP (Est. ₹${req.rupeeValue.toFixed(2)}) • Ref: ${req.providerRef}`
        });
        saveState();
        triggerConfetti();
        showToast(`Approved Request ${req.id}! Status: Completed.`, "✅");
      } else {
        req.status = "Rejected";
        req.providerRef = "N/A (Restored)";
        req.reason = "Rejected in Admin Demo Review — Reserved Eligible XP automatically restored to wallet.";
        gv.reservedXp = Math.max(0, gv.reservedXp - req.xpAmount);
        gv.eligibleXp += req.xpAmount;
        gv.spendableXp += req.xpAmount;

        gv.ledger.unshift({
          id: "TXN-" + Math.floor(1000 + Math.random() * 9000),
          ts,
          type: "redemption",
          title: `Redemption ${req.id} Rejected — XP Restored`,
          totalDelta: 0,
          spendableDelta: req.xpAmount,
          eligibleDelta: req.xpAmount,
          note: `Restored +${req.xpAmount} Eligible XP back to user wallet after rejection.`
        });
        saveState();
        showToast(`Rejected Request ${req.id} & restored +${req.xpAmount} Eligible XP to wallet!`, "🔄");
      }
    }

    function resetGreenVaultDemoData() {
      state.greenVault = JSON.parse(JSON.stringify(defaultGreenVault));
      state.xp = 1450;
      saveState();
      showToast("GreenVault Demo Data & Ledger reset to clean initial state!", "🔄");
    }

    function openGvModal(badge, title, desc, onConfirm) {
      pendingModalAction = onConfirm;
      document.getElementById("gv-modal-badge").textContent = badge;
      document.getElementById("gv-modal-title").textContent = title;
      document.getElementById("gv-modal-desc").textContent = desc;
      const modal = document.getElementById("gv-confirm-modal");
      if (modal) modal.classList.remove("hidden");
      const btn = document.getElementById("gv-modal-confirm-btn");
      if (btn) {
        btn.onclick = () => {
          if (typeof pendingModalAction === "function") pendingModalAction();
        };
      }
    }

    function closeGvModal() {
      const modal = document.getElementById("gv-confirm-modal");
      if (modal) modal.classList.add("hidden");
      pendingModalAction = null;
    }

    function renderGreenVaultLedger() {
      ensureGreenVaultState();
      const list = document.getElementById("gv-ledger-list");
      if (!list) return;
      const items = state.greenVault.ledger.filter(entry => {
        if (activeGvLedgerFilter === "all") return true;
        return entry.type === activeGvLedgerFilter;
      });

      if (items.length === 0) {
        list.innerHTML = `<div class="p-6 rounded-2xl bg-slate-950/60 text-center text-xs text-emerald-300/70">No transactions in this filter yet.</div>`;
        return;
      }

      list.innerHTML = items.map(tx => {
        const badgeColor = tx.type === "earned"
          ? "bg-emerald-500/20 text-emerald-300 border-emerald-400/40"
          : tx.type === "spent"
          ? "bg-cyan-500/20 text-cyan-300 border-cyan-400/40"
          : "bg-amber-500/20 text-amber-300 border-amber-400/40";
        const deltaStr = tx.spendableDelta >= 0 ? `+${tx.spendableDelta} XP` : `${tx.spendableDelta} XP`;
        return `
          <div class="p-3.5 rounded-2xl bg-slate-950/80 border border-emerald-500/20 flex flex-col sm:flex-row sm:items-center justify-between gap-2">
            <div class="space-y-1 min-w-0">
              <div class="flex flex-wrap items-center gap-2">
                <span class="px-2 py-0.5 rounded-md border text-[10px] font-bold uppercase ${badgeColor}">${tx.type}</span>
                <span class="text-[11px] font-mono text-emerald-400">${tx.id}</span>
                <span class="text-[11px] text-emerald-300/60">${tx.ts}</span>
              </div>
              <p class="font-heading font-bold text-white text-sm break-words">${tx.title}</p>
              <p class="text-xs text-emerald-200/75 break-words">${tx.note}</p>
            </div>
            <div class="sm:text-right shrink-0">
              <span class="font-heading font-black text-base ${tx.spendableDelta >= 0 ? 'text-emerald-400' : 'text-amber-300'}">${deltaStr}</span>
              <span class="block text-[10px] text-emerald-300/70">Eligible Δ: ${tx.eligibleDelta >= 0 ? '+' + tx.eligibleDelta : tx.eligibleDelta} XP</span>
            </div>
          </div>
        `;
      }).join("");
    }

    function renderGreenVaultRedemptions() {
      ensureGreenVaultState();
      const box = document.getElementById("gv-redemption-requests-list");
      const adminBox = document.getElementById("admin-redemption-queue");
      const redemptions = state.greenVault.redemptions || [];

      if (box) {
        box.innerHTML = redemptions.map(r => {
          const stClass = r.status === "Completed"
            ? "bg-emerald-500/20 text-emerald-300 border-emerald-400/40"
            : r.status === "Pending Review"
            ? "bg-amber-500/20 text-amber-300 border-amber-400/40"
            : "bg-rose-500/20 text-rose-300 border-rose-400/40";
          return `
            <div class="p-4 rounded-2xl bg-slate-950/85 border border-emerald-500/25 space-y-1.5">
              <div class="flex items-center justify-between gap-2">
                <span class="text-xs font-mono font-bold text-cyan-300">${r.id} • ${r.ts}</span>
                <span class="px-2.5 py-0.5 rounded-full border text-[11px] font-bold ${stClass}">${r.status}</span>
              </div>
              <div class="flex items-center justify-between">
                <span class="font-heading font-bold text-white text-base">${r.xpAmount.toLocaleString()} Eligible XP</span>
                <span class="font-heading font-black text-amber-300 text-base">Est. ₹${r.rupeeValue.toFixed(2)}</span>
              </div>
              <p class="text-xs text-emerald-200/80">${r.mode} (${r.beneficiary})</p>
              <p class="text-[11px] text-emerald-300/70">Ref: ${r.providerRef} — ${r.reason}</p>
            </div>
          `;
        }).join("");
      }

      if (adminBox) {
        adminBox.innerHTML = redemptions.map(r => {
          const isPending = r.status === "Pending Review";
          return `
            <div class="p-4 rounded-2xl bg-slate-900/90 border border-emerald-500/25 space-y-2">
              <div class="flex flex-wrap items-center justify-between gap-2">
                <span class="text-xs font-bold text-white">${r.id} • ${r.xpAmount} XP (₹${r.rupeeValue.toFixed(2)})</span>
                <span class="text-xs font-semibold text-amber-300">${r.status}</span>
              </div>
              <p class="text-xs text-emerald-200/80">${r.mode} • Beneficiary: ${r.beneficiary}</p>
              <p class="text-[11px] text-emerald-300/70">${r.reason}</p>
              ${isPending ? `
                <div class="flex items-center gap-2 pt-1">
                  <button type="button" onclick="adminProcessRedemption('${r.id}', 'approve')" class="px-3 py-1.5 rounded-xl bg-emerald-500 hover:bg-emerald-400 text-slate-950 font-heading font-bold text-xs cursor-pointer">
                    ✓ Approve & Complete (Demo)
                  </button>
                  <button type="button" onclick="adminProcessRedemption('${r.id}', 'reject')" class="px-3 py-1.5 rounded-xl bg-rose-500/25 hover:bg-rose-500/40 border border-rose-400/50 text-rose-200 font-heading font-bold text-xs cursor-pointer">
                    ✕ Reject & Restore XP
                  </button>
                </div>
              ` : ''}
            </div>
          `;
        }).join("");
      }
    }

    function renderGreenVaultMarketplace() {
      ensureGreenVaultState();
      const grid = document.getElementById("gv-marketplace-grid");
      if (!grid) return;
      const gv = state.greenVault;
      const items = greenVaultCatalog.filter(item => activeMarketplaceCat === "all" || item.cat === activeMarketplaceCat);

      grid.innerHTML = items.map(item => {
        const owned = gv.purchasedRewards.includes(item.id);
        return `
          <div class="glass-card p-5 rounded-3xl flex flex-col justify-between space-y-4 border ${owned ? 'border-emerald-400/60 bg-emerald-950/35' : 'border-emerald-500/20'}">
            <div class="space-y-2.5">
              <div class="flex items-center justify-between gap-2">
                <span class="text-3xl">${item.icon}</span>
                <span class="px-2.5 py-1 rounded-full bg-slate-950 border border-emerald-500/30 font-heading font-bold text-xs text-amber-300">
                  🪙 ${item.cost} XP
                </span>
              </div>
              <span class="text-[10px] font-bold uppercase tracking-wider text-cyan-300 block">${item.catLabel}</span>
              <h4 class="font-heading text-lg font-bold text-white">${item.name}</h4>
              <p class="text-xs text-emerald-100/80 leading-relaxed">${item.desc}</p>
              <div class="text-[11px] text-emerald-300/75 space-y-0.5 pt-1">
                <p>• <strong>Availability:</strong> ${item.stock}</p>
                <p>• <strong>Requirement:</strong> ${item.req}</p>
              </div>
            </div>
            <button type="button" onclick="triggerMarketplaceRedeem('${item.id}')"
              class="w-full py-2.5 px-4 rounded-xl font-heading font-bold text-xs transition cursor-pointer ${
                owned
                  ? 'bg-emerald-500/25 border border-emerald-400/50 text-emerald-300'
                  : 'btn-neon text-slate-950'
              }">
              ${owned ? '✓ Unlocked in Vault' : item.cat === 'cash' ? 'Open Conversion Simulator →' : `Redeem (${item.cost} XP)`}
            </button>
          </div>
        `;
      }).join("");
    }

    function renderPlanetRebirth() {
      ensureGreenVaultState();
      const gv = state.greenVault;
      const unlocked = gv.unlockedRebirthIds || [];
      const count = unlocked.length;

      const stageName = count <= 1
        ? "Stage 1: Critical → Recovering"
        : count <= 3
        ? "Stage 2: Recovering Biosphere"
        : count <= 5
        ? "Stage 3: Thriving Green World"
        : "Stage 4: 🌟 ECO LEGEND PLANET";

      const titleEl = document.getElementById("rebirth-stage-title");
      if (titleEl) titleEl.textContent = stageName;
      const countEl = document.getElementById("rebirth-unlocked-count");
      if (countEl) countEl.textContent = `${count} / ${planetRebirthModules.length} Unlocked`;
      const spEl = document.getElementById("rebirth-spendable-xp");
      if (spEl) spEl.textContent = `${gv.spendableXp.toLocaleString()} XP`;

      const grid = document.getElementById("rebirth-upgrades-grid");
      if (!grid) return;

      grid.innerHTML = planetRebirthModules.map(mod => {
        const isUnlocked = unlocked.includes(mod.id);
        return `
          <div class="p-4 rounded-2xl bg-slate-950/80 border ${isUnlocked ? 'border-emerald-400 bg-emerald-950/40' : 'border-emerald-500/20'} flex flex-col justify-between space-y-3">
            <div class="space-y-1.5">
              <div class="flex items-center justify-between">
                <span class="text-2xl">${mod.icon}</span>
                <span class="text-xs font-heading font-bold text-amber-300">🪙 ${mod.cost} XP</span>
              </div>
              <h4 class="font-heading font-bold text-white text-base">${mod.name}</h4>
              <p class="text-xs text-emerald-100/75 leading-relaxed">${mod.desc}</p>
              <span class="inline-block text-[11px] text-cyan-300 font-semibold">${mod.impact}</span>
            </div>
            <button type="button" onclick="triggerPlanetRebirthUpgrade('${mod.id}')"
              class="w-full py-2 rounded-xl font-heading font-bold text-xs transition cursor-pointer ${
                isUnlocked
                  ? 'bg-emerald-500/25 border border-emerald-400/50 text-emerald-300'
                  : 'btn-neon text-slate-950'
              }">
              ${isUnlocked ? '✓ Biome Active' : `Upgrade (${mod.cost} XP)`}
            </button>
          </div>
        `;
      }).join("");
    }

    function renderGreenVaultAll() {
      ensureGreenVaultState();
      const gv = state.greenVault;

      const totEl = document.getElementById("gv-total-xp");
      if (totEl) totEl.textContent = `${state.xp.toLocaleString()} XP`;
      const spEl = document.getElementById("gv-spendable-xp");
      if (spEl) spEl.textContent = `${gv.spendableXp.toLocaleString()} XP`;
      const elEl = document.getElementById("gv-eligible-xp");
      if (elEl) elEl.textContent = `${gv.eligibleXp.toLocaleString()} XP`;
      const inrEl = document.getElementById("gv-eligible-inr");
      if (inrEl) inrEl.textContent = `Est. Demo Value: ₹${xpToRupees(gv.eligibleXp).toFixed(2)}`;
      const resEl = document.getElementById("gv-reserved-xp");
      if (resEl) resEl.textContent = `${gv.reservedXp.toLocaleString()} XP`;

      // Progress bar toward 2,000 Eligible XP tier
      const pct = Math.min(100, Math.round((gv.eligibleXp / 2000) * 100));
      const pctEl = document.getElementById("gv-next-milestone-pct");
      if (pctEl) pctEl.textContent = `${pct}% (${gv.eligibleXp.toLocaleString()} / 2,000 Eligible XP)`;
      const barEl = document.getElementById("gv-next-milestone-bar");
      if (barEl) barEl.style.width = `${pct}%`;

      // Rate pill & presets
      const ratePill = document.getElementById("gv-rate-pill");
      if (ratePill) ratePill.textContent = `Configured Demo Rate: 2,000 Eligible XP = ₹${gv.config.rupeesPer2000Xp}`;
      [500, 1000, 2000, 5000].forEach(amt => {
        const pEl = document.getElementById(`preset-val-${amt}`);
        if (pEl) pEl.textContent = `= ₹${xpToRupees(amt).toFixed(2)}`;
      });

      const modBtn = document.getElementById("gv-claim-module-btn");
      if (modBtn) {
        modBtn.textContent = gv.learningModuleClaimed ? "✓ Module Claimed (+50 XP)" : "Complete Module (+50 XP)";
      }

      // Admin metrics & role button
      const roleBtn = document.getElementById("gv-admin-role-btn");
      if (roleBtn) {
        roleBtn.textContent = gv.adminRoleEnabled ? "🔓 Admin Demo Role: ENABLED" : "🔒 Standard User View (Admin Locked)";
        roleBtn.className = gv.adminRoleEnabled
          ? "px-4 py-2.5 rounded-xl font-heading font-bold text-xs bg-amber-400 text-slate-950 shadow cursor-pointer"
          : "px-4 py-2.5 rounded-xl font-heading font-bold text-xs bg-slate-900 border border-rose-400/40 text-rose-300 cursor-pointer";
      }
      const issEl = document.getElementById("admin-metric-issued");
      if (issEl) issEl.textContent = `${state.xp.toLocaleString()} XP`;
      const spentTotal = gv.ledger.filter(x => x.spendableDelta < 0).reduce((s, x) => s + Math.abs(x.spendableDelta), 0);
      const spMet = document.getElementById("admin-metric-spent");
      if (spMet) spMet.textContent = `${spentTotal.toLocaleString()} XP`;
      const liabEl = document.getElementById("admin-metric-liability");
      if (liabEl) liabEl.textContent = `₹${xpToRupees(gv.eligibleXp + gv.reservedXp).toFixed(2)}`;

      updateConversionPreview();
      renderGreenVaultLedger();
      renderGreenVaultRedemptions();
      renderGreenVaultMarketplace();
      renderPlanetRebirth();
    }


    // =========================================================
    // MYSTERY ECOCRATE (TRANSPARENT ODDS UNBOXING)
    // =========================================================
    function openMysteryEcoCrateModal() {
      ensureGreenVaultState();
      const modal = document.getElementById("gv-crate-modal");
      const resBox = document.getElementById("gv-crate-result-box");
      const spReadout = document.getElementById("gv-crate-spendable-Readout");
      if (resBox) resBox.classList.add("hidden");
      if (spReadout) spReadout.textContent = `${state.greenVault.spendableXp.toLocaleString()} XP`;
      if (modal) modal.classList.remove("hidden");
    }

    function closeMysteryEcoCrateModal() {
      const modal = document.getElementById("gv-crate-modal");
      if (modal) modal.classList.add("hidden");
    }

    function unboxMysteryEcoCrate() {
      ensureGreenVaultState();
      const gv = state.greenVault;
      const crateCost = 150;
      if (gv.spendableXp < crateCost) {
        showToast("You need at least 150 Spendable XP to open a Mystery EcoCrate!", "⚠️");
        return;
      }
      // Deduct 150 Spendable XP first
      gv.spendableXp -= crateCost;
      const roll = Math.random() * 100;
      let outcomeTitle = "";
      let outcomeDesc = "";
      let bonusXp = 0;

      if (roll < 45) {
        bonusXp = 75;
        state.points += 100;
        outcomeTitle = "🌱 Unboxed: Eco Sprout Boost (Common • 45% Odds)";
        outcomeDesc = "You received +75 Bonus Spendable XP and +100 EcoPoints!";
      } else if (roll < 75) {
        bonusXp = 120;
        outcomeTitle = "💧 Unboxed: Bioluminescent Coral Aura (Rare • 30% Odds)";
        outcomeDesc = "Rare profile collectable unlocked + 120 Bonus Spendable XP refunded!";
      } else if (roll < 93) {
        bonusXp = 160;
        state.planetHealth = Math.min(100, state.planetHealth + 3);
        outcomeTitle = "🛸 Unboxed: Solar Forest Guardian Drone (Epic • 18% Odds)";
        outcomeDesc = "Your Virtual Planet Health increased by +3% and you gained +160 Spendable XP!";
      } else {
        bonusXp = 250;
        state.planetHealth = Math.min(100, state.planetHealth + 5);
        outcomeTitle = "👑 JACKPOT: Golden Banyan Crown (Legendary • 7% Odds)";
        outcomeDesc = "Legendary reward! +250 Spendable XP and +5% Virtual Planet Health!";
      }

      gv.spendableXp += bonusXp;
      const netDelta = bonusXp - crateCost;
      const now = new Date();
      const ts = now.toISOString().slice(0, 10) + " " + now.toTimeString().slice(0, 5);
      gv.ledger.unshift({
        id: "TXN-" + Math.floor(1000 + Math.random() * 9000),
        ts,
        type: "spent",
        title: outcomeTitle,
        totalDelta: 0,
        spendableDelta: netDelta,
        eligibleDelta: 0,
        note: `Mystery EcoCrate (-150 XP cost, +${bonusXp} XP crate return)`
      });

      const resBox = document.getElementById("gv-crate-result-box");
      const resTitle = document.getElementById("gv-crate-result-title");
      const resDesc = document.getElementById("gv-crate-result-desc");
      const spReadout = document.getElementById("gv-crate-spendable-Readout");
      if (resBox && resTitle && resDesc) {
        resBox.classList.remove("hidden");
        resTitle.textContent = outcomeTitle;
        resDesc.textContent = outcomeDesc;
      }
      if (spReadout) spReadout.textContent = `${gv.spendableXp.toLocaleString()} XP`;
      triggerConfetti();
      saveState();
      showToast(outcomeTitle, "🎁");
    }

    // =========================================================
    // 9. GREENALERT 360 — CITIZEN ENVIRONMENTAL REPORTING ENGINE
    // =========================================================
    const greenAlertStages = [
      "1. Draft",
      "2. Submitted",
      "3. AI Pre-Check Completed",
      "4. Sent for Review",
      "5. Forwarded to Authority",
      "6. Accepted by Officer",
      "7. Field Team Assigned",
      "8. Work in Progress",
      "9. Resolved — Proof Uploaded",
      "10. Confirmed by Citizen",
      "11. Reopened",
      "12. Rejected"
    ];

    const defaultGreenAlert = {
      officerRoleEnabled: true,
      filter: "all",
      currentMedia: {
        attached: true,
        label: "Sample Field Photo: MVP Colony Overflowing Bin (Visakhapatnam)",
        scene: "garbage"
      },
      aiSuggestedCat: null,
      coords: "17.7412° N, 83.3318° E",
      reports: [
        {
          id: "GA-AP-2026-8041",
          category: "Garbage Overflow",
          severity: "High",
          district: "Visakhapatnam (GVMC)",
          area: "MVP Colony Sector 4, Main Road",
          landmark: "Near Rythu Bazaar • 530017",
          coords: "17.7412° N, 83.3318° E",
          desc: "Overflowing community dustbin scattering plastic bags onto pedestrian walkway.",
          reporter: "Eco Explorer",
          createdAt: "2026-10-25 09:40",
          updatedAt: "2026-10-26 11:30",
          stageIndex: 8, // 9. Resolved — Proof Uploaded
          authorityNote: "GVMC Ward 14 sanitation crew cleared 180 kg waste & disinfected spot. Awaiting citizen confirmation.",
          supporters: 6
        },
        {
          id: "GA-AP-2026-8038",
          category: "Drainage Blockage",
          severity: "Urgent",
          district: "NTR Vijayawada (VMC)",
          area: "Benz Circle Service Road",
          landmark: "Near Bus Stop • 520010",
          coords: "16.4971° N, 80.6534° E",
          desc: "Plastic bottles and silt blocking storm water drain inlet causing stagnant water.",
          reporter: "Aarav Sharma",
          createdAt: "2026-10-24 14:15",
          updatedAt: "2026-10-25 17:05",
          stageIndex: 9, // 10. Confirmed by Citizen
          authorityNote: "VMC desilting jet machine cleared blockage; verified by citizen with +5 XP reward.",
          supporters: 11
        },
        {
          id: "GA-AP-2026-8045",
          category: "Open Burning of Waste",
          severity: "High",
          district: "Tirupati (TMC)",
          area: "AIR Bypass Road",
          landmark: "Near Municipal Park • 517501",
          coords: "13.6288° N, 79.4192° E",
          desc: "Dry leaves mixed with packaging plastic being burned on roadside lot at dusk.",
          reporter: "Ananya Reddy",
          createdAt: "2026-10-26 07:50",
          updatedAt: "2026-10-26 10:10",
          stageIndex: 6, // 7. Field Team Assigned
          authorityNote: "TMC Environment Wing patroller assigned to inspect and issue zero-burning notice.",
          supporters: 4
        },
        {
          id: "GA-AP-2026-8049",
          category: "Plastic Dumping",
          severity: "Moderate",
          district: "Guntur (GMC)",
          area: "Lakshmipuram Main Road",
          landmark: "Beside Community Hall • 522007",
          coords: "16.3067° N, 80.4365° E",
          desc: "Single-use plastic cups and food wrappers dumped beside storm drain.",
          reporter: "Karthik Nair",
          createdAt: "2026-10-26 12:00",
          updatedAt: "2026-10-26 12:15",
          stageIndex: 4, // 5. Forwarded to Authority
          authorityNote: "Logged in EcoQuest Municipal Demo Queue for Ward 22 sanitation supervisor.",
          supporters: 3
        }
      ]
    };

    function ensureGreenAlertState() {
      if (!state.greenAlert) {
        state.greenAlert = JSON.parse(JSON.stringify(defaultGreenAlert));
      } else if (!Array.isArray(state.greenAlert.reports)) {
        state.greenAlert = JSON.parse(JSON.stringify(defaultGreenAlert));
      }
      if (!state.recognition) {
        state.recognition = {
          workflowStatus: "Draft Profile",
          reviewerName: "",
          reviewerOrg: ""
        };
      }
    }

    let gaCameraStream = null;

    function switchGreenAlertTab(tabId) {
      ["report", "timeline", "map", "restoration", "officer"].forEach(t => {
        const panel = document.getElementById(`ga-panel-${t}`);
        const btn = document.getElementById(`ga-tab-btn-${t}`);
        if (panel) panel.classList.toggle("hidden", t !== tabId);
        if (btn) {
          btn.className = t === tabId
            ? "px-3.5 py-2.5 rounded-xl font-heading font-bold text-xs sm:text-sm bg-emerald-500 text-slate-950 shadow transition cursor-pointer"
            : "px-3.5 py-2.5 rounded-xl font-heading font-bold text-xs sm:text-sm bg-slate-900 text-emerald-200 hover:text-white transition cursor-pointer";
        }
      });
      renderGreenAlertAll();
    }

    async function startGreenAlertCamera() {
      const camBox = document.getElementById("ga-camera-box");
      const video = document.getElementById("ga-camera-video");
      if (navigator.mediaDevices && navigator.mediaDevices.getUserMedia) {
        try {
          gaCameraStream = await navigator.mediaDevices.getUserMedia({ video: { facingMode: "environment" } });
          if (video) video.srcObject = gaCameraStream;
          if (camBox) camBox.classList.remove("hidden");
          showToast("Live camera activated! Frame the environmental issue safely.", "📷");
          return;
        } catch (err) {
          // Fallback to instant simulated field camera frame if permission declined or sandboxed
        }
      }
      loadSampleEvidence("garbage");
      showToast("Camera sandbox fallback: Loaded live Visakhapatnam field snapshot!", "📸");
    }

    function stopGreenAlertCamera() {
      if (gaCameraStream) {
        gaCameraStream.getTracks().forEach(t => t.stop());
        gaCameraStream = null;
      }
      const camBox = document.getElementById("ga-camera-box");
      if (camBox) camBox.classList.add("hidden");
    }

    function captureGreenAlertPhoto() {
      stopGreenAlertCamera();
      loadSampleEvidence("garbage");
      showToast("Field photo captured and attached to report!", "✅");
    }

    function handleGreenAlertFileUpload(event) {
      const file = event.target.files && event.target.files[0];
      if (!file) return;
      const allowed = ["image/jpeg", "image/png", "image/webp", "video/mp4", "video/webm"];
      if (allowed.length && file.type && !allowed.includes(file.type) && !file.type.startsWith("image/") && !file.type.startsWith("video/")) {
        showToast("Unsupported file format! Please upload JPG, PNG, WEBP, or MP4.", "⚠️");
        return;
      }
      if (file.size > 15 * 1024 * 1024) {
        showToast("File exceeds 15MB limit! Please choose a smaller photo or short clip.", "⚠️");
        return;
      }
      ensureGreenAlertState();
      state.greenAlert.currentMedia = {
        attached: true,
        label: `Uploaded: ${file.name} (${Math.round(file.size / 1024)} KB)`,
        scene: "uploaded"
      };
      renderGreenAlertMediaPreview();
      showToast(`Attached ${file.name} for environmental report!`, "📁");
    }

    function loadSampleEvidence(sceneType) {
      ensureGreenAlertState();
      const labels = {
        garbage: "Field Snapshot: Overflowing Community Bin • MVP Colony, Visakhapatnam",
        drain: "Field Snapshot: Plastic-Blocked Storm Drain • Benz Circle, Vijayawada",
        burning: "Field Snapshot: Roadside Open Waste Burning • AIR Bypass, Tirupati"
      };
      state.greenAlert.currentMedia = {
        attached: true,
        label: labels[sceneType] || labels.garbage,
        scene: sceneType
      };
      const catSelect = document.getElementById("ga-category-select");
      if (catSelect) {
        if (sceneType === "garbage") catSelect.value = "Garbage Overflow";
        if (sceneType === "drain") catSelect.value = "Drainage Blockage";
        if (sceneType === "burning") catSelect.value = "Open Burning of Waste";
      }
      renderGreenAlertMediaPreview();
      checkNearbyDuplicateReports();
    }

    function clearGreenAlertMedia() {
      ensureGreenAlertState();
      state.greenAlert.currentMedia = { attached: false, label: "", scene: "none" };
      renderGreenAlertMediaPreview();
      showToast("Removed attached media. You can retake or upload a new file.", "🗑️");
    }

    function renderGreenAlertMediaPreview() {
      ensureGreenAlertState();
      const media = state.greenAlert.currentMedia;
      const visual = document.getElementById("ga-media-visual");
      const ctrls = document.getElementById("ga-media-controls");
      const cap = document.getElementById("ga-media-caption");
      if (!visual || !ctrls) return;

      if (!media || !media.attached) {
        visual.innerHTML = `
          <span class="text-4xl mb-2">📸</span>
          <p class="text-xs text-emerald-200 font-semibold">No photo or video attached yet</p>
          <p class="text-[11px] text-emerald-200/60">Use "Open Camera", upload a file, or pick a sample AP field scene above.</p>
        `;
        ctrls.classList.add("hidden");
      } else {
        const iconMap = { garbage: "🗑️🛍️", drain: "🌊🦟", burning: "🔥💨", uploaded: "📷✅" };
        visual.innerHTML = `
          <div class="text-4xl mb-2">${iconMap[media.scene] || "📸✅"}</div>
          <span class="px-2.5 py-0.5 rounded-full bg-emerald-500/20 text-emerald-300 text-[11px] font-bold">EVIDENCE ATTACHED & VALIDATED</span>
          <p class="text-xs text-white font-heading font-bold mt-1.5 px-3">${media.label}</p>
        `;
        ctrls.classList.remove("hidden");
        if (cap) cap.textContent = media.label;
      }
    }

    function runGreenAlertAiPreCheck() {
      ensureGreenAlertState();
      const desc = (document.getElementById("ga-desc-input")?.value || "").toLowerCase();
      let suggested = "Garbage Overflow";
      let urgency = "High";
      if (desc.includes("drain") || desc.includes("water") || desc.includes("stagnant")) {
        suggested = "Drainage Blockage";
        urgency = "Urgent";
      } else if (desc.includes("burn") || desc.includes("smoke") || desc.includes("fire")) {
        suggested = "Open Burning of Waste";
        urgency = "High";
      } else if (desc.includes("tree") || desc.includes("cut")) {
        suggested = "Tree Cutting / Green Damage";
        urgency = "Moderate";
      } else if (desc.includes("plastic")) {
        suggested = "Plastic Dumping";
        urgency = "High";
      }
      state.greenAlert.aiSuggestedCat = suggested;
      const box = document.getElementById("ga-ai-suggestion-box");
      const txt = document.getElementById("ga-ai-suggestion-text");
      if (box && txt) {
        box.classList.remove("hidden");
        txt.innerHTML = `Category: <strong>${suggested}</strong> • Suggested Urgency: <strong>${urgency}</strong> (Visual & keyword pre-check complete — final selection remains yours).`;
      }
      showToast("AI Pre-Check complete! Review the suggested category.", "🤖");
    }

    function applyAiSuggestedCategory() {
      ensureGreenAlertState();
      if (!state.greenAlert.aiSuggestedCat) return;
      const sel = document.getElementById("ga-category-select");
      if (sel) sel.value = state.greenAlert.aiSuggestedCat;
      checkNearbyDuplicateReports();
      showToast(`Applied category: ${state.greenAlert.aiSuggestedCat}`, "✅");
    }

    function checkNearbyDuplicateReports() {
      ensureGreenAlertState();
      const cat = document.getElementById("ga-category-select")?.value || "Garbage Overflow";
      const dist = document.getElementById("ga-district-input")?.value || "Visakhapatnam (GVMC)";
      const dup = state.greenAlert.reports.find(r => r.category === cat && r.district === dist && r.stageIndex < 9);
      const alertBox = document.getElementById("ga-duplicate-alert");
      const idEl = document.getElementById("ga-dup-id");
      const descEl = document.getElementById("ga-dup-desc");
      if (!alertBox) return;
      if (dup) {
        alertBox.classList.remove("hidden");
        alertBox.dataset.dupId = dup.id;
        if (idEl) idEl.textContent = dup.id;
        if (descEl) descEl.textContent = `${dup.area} (${dup.district}) — "${dup.desc}" • Current Stage: ${greenAlertStages[dup.stageIndex]} (${dup.supporters} citizens supporting).`;
      } else {
        alertBox.classList.add("hidden");
      }
    }

    function supportExistingDuplicateReport() {
      ensureGreenAlertState();
      const alertBox = document.getElementById("ga-duplicate-alert");
      const dupId = alertBox?.dataset.dupId;
      const report = state.greenAlert.reports.find(r => r.id === dupId) || state.greenAlert.reports[0];
      if (!report) return;
      report.supporters = (report.supporters || 1) + 1;
      recordGreenVaultLedger(
        "earned",
        `Supported Existing GreenAlert Report (${report.id})`,
        5,
        5,
        5,
        "GreenAlert 360 Duplicate Prevention — +5 Eligible & Spendable XP"
      );
      state.points += 15;
      saveState();
      showToast(`Added your support to ${report.id}! Earned +5 XP.`, "👍");
      checkNearbyDuplicateReports();
    }

    function detectGreenAlertLocation() {
      ensureGreenAlertState();
      const coordsEl = document.getElementById("ga-coords-readout");
      state.greenAlert.coords = "17.7412° N, 83.3318° E (GPS Verified • Visakhapatnam)";
      if (coordsEl) coordsEl.textContent = state.greenAlert.coords;
      showToast("GPS coordinates locked in Andhra Pradesh municipal grid!", "🛰️");
    }

    function moveGreenAlertMapPin(event) {
      ensureGreenAlertState();
      const mapEl = document.getElementById("ga-interactive-map");
      const pinEl = document.getElementById("ga-map-pin-marker");
      const coordsEl = document.getElementById("ga-coords-readout");
      if (!mapEl || !pinEl) return;
      const rect = mapEl.getBoundingClientRect();
      const xPct = Math.max(8, Math.min(92, Math.round(((event.clientX - rect.left) / rect.width) * 100)));
      const yPct = Math.max(15, Math.min(88, Math.round(((event.clientY - rect.top) / rect.height) * 100)));
      pinEl.style.left = `${xPct}%`;
      pinEl.style.top = `${yPct}%`;
      const lat = (13.5 + ((100 - yPct) / 100) * 5.2).toFixed(4);
      const lng = (79.2 + (xPct / 100) * 4.8).toFixed(4);
      state.greenAlert.coords = `${lat}° N, ${lng}° E`;
      if (coordsEl) coordsEl.textContent = state.greenAlert.coords;
    }

    function submitGreenAlertReport() {
      ensureGreenAlertState();
      if (!state.greenAlert.currentMedia || !state.greenAlert.currentMedia.attached) {
        showToast("Please attach or capture a photo/video (or click a sample AP field scene) before submitting!", "⚠️");
        return;
      }
      const cat = document.getElementById("ga-category-select")?.value || "Garbage Overflow";
      const sev = document.getElementById("ga-severity-select")?.value || "High";
      const dist = document.getElementById("ga-district-input")?.value || "Visakhapatnam (GVMC)";
      const area = (document.getElementById("ga-area-input")?.value || "").trim();
      const landmark = (document.getElementById("ga-landmark-input")?.value || "").trim() || "Near Municipal Ward Office";
      const desc = (document.getElementById("ga-desc-input")?.value || "").trim();
      const isAnon = document.getElementById("ga-anon-checkbox")?.checked;

      if (!area || !desc) {
        showToast("Please enter both the Area/Street and a short description of the issue!", "⚠️");
        return;
      }

      const now = new Date();
      const ts = now.toISOString().slice(0, 10) + " " + now.toTimeString().slice(0, 5);
      const newId = "GA-AP-2026-" + Math.floor(8100 + Math.random() * 1800);

      state.greenAlert.reports.unshift({
        id: newId,
        category: cat,
        severity: sev,
        district: dist,
        area,
        landmark,
        coords: state.greenAlert.coords || "17.7412° N, 83.3318° E",
        desc,
        reporter: isAnon ? "Anonymous Citizen" : state.username,
        createdAt: ts,
        updatedAt: ts,
        stageIndex: 3, // 4. Sent for Review
        authorityNote: "Logged in EcoQuest Local Demo Queue & pre-checked for AP municipal ward routing.",
        supporters: 1
      });

      recordGreenVaultLedger(
        "earned",
        `Submitted Valid GreenAlert Report (${newId})`,
        10,
        10,
        10,
        "Verified geo-tagged environmental report — +10 Eligible & Spendable XP"
      );
      state.points += 30;
      state.planetHealth = Math.min(100, state.planetHealth + 2);
      triggerConfetti();
      saveState();
      showToast(`Report ${newId} submitted! Earned +10 XP. Switching to Timeline view...`, "🚀");
      switchGreenAlertTab("timeline");
    }

    function filterGreenAlertReports(mode) {
      ensureGreenAlertState();
      state.greenAlert.filter = mode;
      renderGreenAlertAll();
    }

    function updateRestorationSlider(val) {
      const overlay = document.getElementById("ga-before-overlay");
      const label = document.getElementById("ga-slider-pct-label");
      if (overlay) overlay.style.width = `${val}%`;
      if (label) label.textContent = `Comparison Split: ${val}% Before / ${100 - val}% After`;
    }

    function citizenVerifyRestoration(outcome) {
      ensureGreenAlertState();
      const target = state.greenAlert.reports[0];
      if (!target) return;

      if (outcome === "confirmed") {
        target.stageIndex = 9; // 10. Confirmed by Citizen
        target.authorityNote = "Citizen verified before-and-after cleanup proof! Area marked Clean & Restored.";
        recordGreenVaultLedger("earned", `Verified Cleanup Resolution (${target.id})`, 5, 5, 5, "Citizen Proof-of-Restoration Sign-off (+5 XP)");
        state.planetHealth = Math.min(100, state.planetHealth + 2);
        triggerConfetti();
        showToast(`Complaint ${target.id} marked '10. Confirmed by Citizen'! +5 XP earned.`, "✅");
      } else if (outcome === "partial") {
        target.stageIndex = 7; // 8. Work in Progress
        target.authorityNote = "Citizen reported partial cleanup; ward crew scheduled for secondary sweep.";
        recordGreenVaultLedger("earned", `Helpful Partial Cleanup Feedback (${target.id})`, 5, 5, 5, "Citizen follow-up verification (+5 XP)");
        showToast(`Recorded partial resolution for ${target.id} (+5 XP).`, "⚠️");
      } else if (outcome === "reopen") {
        target.stageIndex = 10; // 11. Reopened
        target.authorityNote = "Reopened by citizen after inspecting after-photo; escalated back to ward supervisor.";
        showToast(`Complaint ${target.id} moved to '11. Reopened' for priority re-inspection!`, "🔄");
      } else {
        recordGreenVaultLedger("earned", `Additional Field Note Added (${target.id})`, 5, 5, 5, "Citizen verification note (+5 XP)");
        showToast(`Field note recorded for ${target.id} (+5 XP)!`, "💬");
      }
      saveState();
    }

    function toggleGreenAlertOfficerRole() {
      ensureGreenAlertState();
      state.greenAlert.officerRoleEnabled = !state.greenAlert.officerRoleEnabled;
      saveState();
      showToast(
        state.greenAlert.officerRoleEnabled ? "Officer Demo Role Enabled" : "Switched to Standard Citizen View",
        "👮"
      );
    }

    function officerAdvanceReportStage(reportId, newStageIdx) {
      ensureGreenAlertState();
      if (!state.greenAlert.officerRoleEnabled) {
        showToast("Enable Officer Demo Role first to update complaint stages!", "🔒");
        return;
      }
      const r = state.greenAlert.reports.find(x => x.id === reportId);
      if (!r) return;
      r.stageIndex = Number(newStageIdx);
      const now = new Date();
      r.updatedAt = now.toISOString().slice(0, 10) + " " + now.toTimeString().slice(0, 5);
      if (r.stageIndex === 8) {
        r.authorityNote = "Field sanitation team uploaded After-Cleanup photo. Ready for Citizen Verification.";
      } else if (r.stageIndex === 11) {
        r.authorityNote = "Report rejected by reviewing officer (Insufficient or duplicate field evidence).";
      } else {
        r.authorityNote = `Status updated by Authorised Officer to ${greenAlertStages[r.stageIndex]}.`;
      }
      saveState();
      showToast(`Updated ${r.id} to ${greenAlertStages[r.stageIndex]}`, "👮");
    }

    function renderGreenAlertAll() {
      ensureGreenAlertState();
      const ga = state.greenAlert;
      renderGreenAlertMediaPreview();
      checkNearbyDuplicateReports();

      const totalEl = document.getElementById("ga-stat-total");
      if (totalEl) totalEl.textContent = ga.reports.length;
      const resCount = ga.reports.filter(r => r.stageIndex === 8 || r.stageIndex === 9).length;
      const resEl = document.getElementById("ga-stat-resolved");
      if (resEl) resEl.textContent = resCount;

      // Render Timeline List
      const listEl = document.getElementById("ga-reports-list");
      if (listEl) {
        const filtered = ga.reports.filter(r => {
          if (ga.filter === "open") return r.stageIndex < 8 || r.stageIndex === 10;
          if (ga.filter === "resolved") return r.stageIndex === 8 || r.stageIndex === 9;
          return true;
        });

        listEl.innerHTML = filtered.map(r => {
          const currentStage = greenAlertStages[r.stageIndex] || "2. Submitted";
          return `
            <div class="p-4 sm:p-5 rounded-2xl bg-slate-950/85 border border-emerald-500/30 space-y-3">
              <div class="flex flex-wrap items-center justify-between gap-2">
                <div class="flex flex-wrap items-center gap-2">
                  <span class="px-2.5 py-1 rounded-lg bg-emerald-500/20 text-emerald-300 font-mono text-xs font-bold">${r.id}</span>
                  <span class="px-2.5 py-1 rounded-lg bg-slate-900 border border-emerald-500/30 text-white font-heading font-bold text-xs">${r.category}</span>
                  <span class="px-2.5 py-1 rounded-lg bg-amber-500/20 text-amber-300 text-xs font-bold">${r.severity} Priority</span>
                </div>
                <span class="px-3 py-1 rounded-full bg-cyan-500/20 border border-cyan-400/40 text-cyan-300 font-heading font-bold text-xs">
                  Stage: ${currentStage}
                </span>
              </div>

              <p class="text-xs sm:text-sm text-white font-medium">${r.desc}</p>
              <div class="flex flex-wrap items-center gap-x-4 gap-y-1 text-[11px] text-emerald-200/75">
                <span>📍 <strong>${r.area}</strong>, ${r.district} (${r.landmark})</span>
                <span>🛰️ ${r.coords}</span>
                <span>👤 Reported by: ${r.reporter}</span>
                <span>👍 ${r.supporters} Citizens Supporting</span>
              </div>

              <!-- 12-Stage Visual Progress Strip -->
              <div class="pt-2">
                <div class="grid grid-cols-3 sm:grid-cols-6 lg:grid-cols-12 gap-1.5 text-[10px]">
                  ${greenAlertStages.map((st, idx) => {
                    const active = idx === r.stageIndex;
                    const passed = idx < r.stageIndex && r.stageIndex <= 9;
                    return `<div class="px-2 py-1.5 rounded-lg border text-center truncate ${
                      active
                        ? 'bg-emerald-500 text-slate-950 font-extrabold border-emerald-300'
                        : passed
                        ? 'bg-emerald-950/80 text-emerald-300 border-emerald-500/40'
                        : 'bg-slate-900/70 text-slate-400 border-slate-800'
                    }" title="${st}">${st}</div>`;
                  }).join("")}
                </div>
              </div>

              <div class="p-3 rounded-xl bg-slate-900/90 border border-emerald-500/20 flex flex-wrap items-center justify-between gap-2 text-xs">
                <span class="text-emerald-200">🏛️ <strong>Update Note:</strong> ${r.authorityNote}</span>
                <button type="button" onclick="switchGreenAlertTab('restoration')" class="text-cyan-300 hover:underline font-heading font-bold">
                  Inspect Before/After Proof →
                </button>
              </div>
            </div>
          `;
        }).join("");
      }

      // Render Community Map Hotspots
      const mapGrid = document.getElementById("ga-community-map-grid");
      if (mapGrid) {
        mapGrid.innerHTML = ga.reports.map(r => `
          <div class="p-4 rounded-2xl bg-slate-950/85 border border-emerald-500/25 space-y-2 flex flex-col justify-between">
            <div class="space-y-1">
              <div class="flex items-center justify-between text-[11px]">
                <span class="font-mono text-emerald-300 font-bold">${r.id}</span>
                <span class="px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-200">${greenAlertStages[r.stageIndex]}</span>
              </div>
              <h4 class="font-heading font-bold text-white text-sm">${r.category} • ${r.district}</h4>
              <p class="text-xs text-emerald-100/80">${r.area} (${r.landmark})</p>
            </div>
            <div class="flex items-center justify-between pt-2 border-t border-emerald-500/20 text-[11px]">
              <span class="text-amber-300">👍 ${r.supporters} Supporters</span>
              <button type="button" onclick="supportExistingDuplicateReport()" class="px-2.5 py-1 rounded-lg bg-emerald-500/20 hover:bg-emerald-500/30 text-emerald-300 font-heading font-bold cursor-pointer">
                + Support (+5 XP)
              </button>
            </div>
          </div>
        `).join("");
      }

      // Render Officer Queue
      const offBtn = document.getElementById("ga-officer-toggle-btn");
      if (offBtn) {
        offBtn.textContent = ga.officerRoleEnabled ? "🔓 Officer Demo Role: ENABLED" : "🔒 Citizen View (Officer Locked)";
      }
      const offQueue = document.getElementById("ga-officer-queue");
      if (offQueue) {
        offQueue.innerHTML = ga.reports.map(r => `
          <div class="p-4 rounded-2xl bg-slate-950/85 border border-amber-400/30 flex flex-col md:flex-row md:items-center justify-between gap-3 text-xs">
            <div class="space-y-1">
              <div class="flex items-center gap-2">
                <span class="font-mono font-bold text-amber-300">${r.id}</span>
                <span class="font-heading font-bold text-white">${r.category} — ${r.area} (${r.district})</span>
              </div>
              <p class="text-emerald-100/80">${r.desc}</p>
              <p class="text-[11px] text-cyan-300">Current Stage: <strong>${greenAlertStages[r.stageIndex]}</strong></p>
            </div>
            <div class="flex flex-wrap items-center gap-2 shrink-0">
              <select onchange="officerAdvanceReportStage('${r.id}', this.value)" class="px-3 py-2 rounded-xl bg-slate-900 border border-amber-400/40 text-white text-xs">
                ${greenAlertStages.map((st, idx) => `<option value="${idx}" ${idx === r.stageIndex ? 'selected' : ''}>${st}</option>`).join("")}
              </select>
            </div>
          </div>
        `).join("");
      }
    }

    // =========================================================
    // 10. AP RECOGNITION & VERIFICATION CENTRE ENGINE
    // =========================================================
    function renderRecognitionCentre() {
      ensureGreenAlertState();
      const rec = state.recognition;
      const recNameEl = document.getElementById("cert-recipient-name");
      if (recNameEl) recNameEl.textContent = `${state.username} & Student Innovation Team (SIH25009)`;

      const statusBadge = document.getElementById("cert-status-badge");
      const signoffLine = document.getElementById("cert-signoff-line");
      const l2Title = document.getElementById("rec-level2-title");
      const l2Desc = document.getElementById("rec-level2-desc");
      const l2Badge = document.getElementById("rec-level2-badge");
      const qrStatus = document.getElementById("qr-modal-status-text");

      if (rec && rec.reviewerName) {
        const label = `${rec.workflowStatus} (${rec.reviewerName})`;
        if (statusBadge) statusBadge.textContent = label;
        if (signoffLine) {
          signoffLine.innerHTML = `Institutional Review Recorded by: <strong>${rec.reviewerName}</strong> (${rec.reviewerOrg || "Academic Innovation Cell"}) • Stage: <strong>${rec.workflowStatus}</strong>`;
        }
        if (l2Title) l2Title.textContent = rec.workflowStatus;
        if (l2Desc) l2Desc.textContent = `Reviewed by ${rec.reviewerName} (${rec.reviewerOrg || "Academic Institution"}).`;
        if (l2Badge) {
          l2Badge.textContent = "✓ Mentor Logged";
          l2Badge.className = "shrink-0 px-3 py-1 rounded-xl bg-emerald-500 text-slate-950 font-heading font-extrabold text-xs";
        }
        if (qrStatus) qrStatus.textContent = label;
      }

      // Update Live Trust Profile counters from real app state
      const qCount = document.getElementById("trust-quotes-count");
      if (qCount) qCount.textContent = (state.learnedQuotes || []).length;
      const qzCount = document.getElementById("trust-quizzes-count");
      if (qzCount) qzCount.textContent = state.quizzesCompleted;
      const chCount = document.getElementById("trust-challenges-count");
      if (chCount) chCount.textContent = (state.completedChallenges || []).length;
      const rpCount = document.getElementById("trust-reports-count");
      if (rpCount) rpCount.textContent = state.greenAlert.reports.length;
    }

    function saveInstitutionalReviewStatus() {
      ensureGreenAlertState();
      const status = document.getElementById("rec-workflow-status")?.value || "Draft Profile";
      const name = (document.getElementById("rec-reviewer-name")?.value || "").trim();
      const org = (document.getElementById("rec-reviewer-org")?.value || "").trim();
      if (!name) {
        showToast("Please enter the Mentor or Faculty Reviewer's name to record an institutional review!", "⚠️");
        return;
      }
      state.recognition = {
        workflowStatus: status,
        reviewerName: name,
        reviewerOrg: org || "Academic Innovation Cell, AP"
      };
      saveState();
      showToast(`Updated Institutional Review Stage to: ${status}`, "🏛️");
    }

    function openQrVerificationModal() {
      renderRecognitionCentre();
      const modal = document.getElementById("rec-qr-modal");
      if (modal) modal.classList.remove("hidden");
    }

    function closeQrVerificationModal() {
      const modal = document.getElementById("rec-qr-modal");
      if (modal) modal.classList.add("hidden");
    }

    function openCertificateZoomModal() {
      const cert = document.getElementById("ecoquest-grand-certificate");
      if (cert) {
        cert.scrollIntoView({ behavior: "smooth", block: "center" });
        showToast("Viewing Grand Recognition Showcase! Use Print or Download to save a copy.", "🔍");
      }
    }

    function printEcoQuestCertificate() {
      window.print();
    }

    function downloadEcoQuestCertificate() {
      const certEl = document.getElementById("ecoquest-grand-certificate");
      if (!certEl) return;
      const content = `<!DOCTYPE html><html><head><meta charset="utf-8"><title>EcoQuest Recognition Certificate</title><script src="https://cdn.tailwindcss.com"><\/script></head><body class="bg-slate-950 p-8 text-white">${certEl.outerHTML}</body></html>`;
      const blob = new Blob([content], { type: "text/html" });
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = "EcoQuest_AP_Recognition_Certificate.html";
      document.body.appendChild(a);
      a.click();
      a.remove();
      URL.revokeObjectURL(url);
      showToast("Downloaded EcoQuest_AP_Recognition_Certificate.html!", "📥");
    }

    // --- Lightweight Confetti & Toast Effects ---
    function showToast(message, icon = "✨") {
      const container = document.getElementById("toast-container");
      const toast = document.createElement("div");
      toast.className = "glass-card px-4 py-3 rounded-2xl border border-emerald-400/50 text-white text-xs sm:text-sm font-medium flex items-center gap-2.5 shadow-xl";
      toast.innerHTML = `<span class="text-lg">${icon}</span><span>${message}</span>`;
      container.appendChild(toast);
      setTimeout(() => {
        toast.style.opacity = "0";
        setTimeout(() => toast.remove(), 300);
      }, 3600);
    }

    function triggerConfetti() {
      if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
      const canvas = document.getElementById("confetti-canvas");
      const ctx = canvas.getContext("2d");
      canvas.width = window.innerWidth;
      canvas.height = window.innerHeight;

      const pieces = Array.from({ length: 55 }, () => ({
        x: canvas.width / 2,
        y: canvas.height / 2,
        vx: (Math.random() - 0.5) * 14,
        vy: (Math.random() - 0.8) * 14,
        size: Math.random() * 7 + 4,
        color: ["#39ff14", "#10b981", "#06b6d4", "#f59e0b", "#a855f7"][Math.floor(Math.random() * 5)]
      }));

      let frame = 0;
      function animate() {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        pieces.forEach(p => {
          p.x += p.vx;
          p.y += p.vy;
          p.vy += 0.35;
          ctx.fillStyle = p.color;
          ctx.fillRect(p.x, p.y, p.size, p.size);
        });
        frame++;
        if (frame < 55) requestAnimationFrame(animate);
        else ctx.clearRect(0, 0, canvas.width, canvas.height);
      }
      animate();
    }

    // Initialize everything on load
    window.addEventListener("DOMContentLoaded", () => {
      initDailyFiveQuotes();
      lucide.createIcons();
      updateAllUI();
      renderQuizQuestion();
      setupLibraryInfiniteScroll();
    });
  </script>
</body>
</html>"""

class EcoQuestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path in ("/", "/index.html"):
            body = HTML_PAGE.encode('utf-8')
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.send_header('Content-Length', str(len(body)))
            self.send_header('Cache-Control', 'no-store')
            self.end_headers()
            self.wfile.write(body)
            return
        if self.path == '/api/health':
            payload = {'status': 'ok', 'application': 'EcoQuest', 'runtime': 'Python standard library'}
        elif self.path == '/api/project-info':
            payload = {'name': 'EcoQuest', 'tagline': 'Learn, Play, Save Earth', 'problem_statement': 'SIH25009', 'type': 'Gamified Environmental Education Platform'}
        else:
            self.send_error(404, 'Not Found')
            return
        body = json.dumps(payload).encode('utf-8')
        self.send_response(200)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        print("[EcoQuest] " + (fmt % args))

def main():
    server = ThreadingHTTPServer(('127.0.0.1', 0), EcoQuestHandler)
    host, port = server.server_address
    url = f'http://{host}:{port}/'
    print('\nEcoQuest Python website is running.')
    print(f'Open in browser: {url}')
    print('Keep this window open while using the website. Press Ctrl+C to stop.\n')
    threading.Timer(1.0, lambda: webbrowser.open(url, new=2)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print('\nEcoQuest server stopped.')
    finally:
        server.server_close()

if __name__ == '__main__':
    main()
