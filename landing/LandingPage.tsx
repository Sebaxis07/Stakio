import React, { useState, useEffect } from 'react';
import {
  Download,
  Github,
  ShieldCheck,
  Zap,
  HardDrive,
  Key,
  Shield,
  Binary,
  Monitor,
  Apple,
  Terminal as TerminalIcon,
  Code,
  GitBranch,
  FileCode,
  ChevronDown,
  Cpu,
  Layers,
  Clock,
  ShieldAlert,
  Code2,
  Hammer
} from 'lucide-react';

export default function LandingPage() {
  // OS Detection State
  const [osText, setOsText] = useState('Descargar Stakio para Windows (.exe)');
  const [osDropdownOpen, setOsDropdownOpen] = useState(false);

  // Interactive Playground State (IKEA Effect & Endowment Effect)
  const [frontend, setFrontend] = useState<'react' | 'next'>('react');
  const [backend, setBackend] = useState<'express' | 'fastify'>('express');
  const [db, setDb] = useState<'prisma' | 'drizzle'>('prisma');
  const [extraPkgs, setExtraPkgs] = useState<{ zod: boolean; axios: boolean; tailwind: boolean }>({
    zod: true,
    axios: true,
    tailwind: true,
  });

  // FAQ Accordion State
  const [openFaq, setOpenFaq] = useState<number | null>(1);

  useEffect(() => {
    if (typeof window !== 'undefined') {
      const ua = window.navigator.userAgent.toLowerCase();
      if (ua.includes('mac')) {
        setOsText('Descargar Stakio para macOS (.dmg)');
      } else if (ua.includes('linux')) {
        setOsText('Descargar Stakio para Linux (.AppImage)');
      } else {
        setOsText('Descargar Stakio para Windows (.exe)');
      }
    }
  }, []);

  const togglePkg = (pkg: 'zod' | 'axios' | 'tailwind') => {
    setExtraPkgs((prev) => ({ ...prev, [pkg]: !prev[pkg] }));
  };

  const toggleFaq = (id: number) => {
    setOpenFaq(openFaq === id ? null : id);
  };

  // Dynamic package.json computation
  const getPackageJson = () => {
    const deps: Record<string, string> = {};
    const devDeps: Record<string, string> = {};

    if (frontend === 'react') {
      deps['react'] = '^18.3.1';
      deps['react-dom'] = '^18.3.1';
      devDeps['vite'] = '^5.4.0';
    } else {
      deps['next'] = '^14.2.5';
      deps['react'] = '^18.3.1';
    }

    if (backend === 'express') {
      deps['express'] = '^4.19.2';
      deps['cors'] = '^2.8.5';
    } else {
      deps['fastify'] = '^4.28.1';
    }

    if (db === 'prisma') {
      deps['@prisma/client'] = '^5.17.0';
      devDeps['prisma'] = '^5.17.0';
    } else {
      deps['drizzle-orm'] = '^0.32.0';
      deps['postgres'] = '^3.4.4';
    }

    if (extraPkgs.zod) deps['zod'] = '^3.23.8';
    if (extraPkgs.axios) deps['axios'] = '^1.7.2';
    if (extraPkgs.tailwind) devDeps['tailwindcss'] = '^3.4.7';

    const devScript = frontend === 'next' ? 'next dev' : backend === 'express' ? 'ts-node-dev src/server.ts' : 'fastify start';

    return JSON.stringify(
      {
        name: 'mi-fullstack-app',
        version: '0.1.0',
        private: true,
        scripts: {
          dev: devScript,
          build: 'tsc',
        },
        dependencies: deps,
        devDependencies: devDeps,
      },
      null,
      2
    );
  };

  return (
    <div className="min-h-screen bg-[#0B0F19] text-[#F1F5F9] font-sans antialiased selection:bg-[#0070F3] selection:text-white">
      
      {/* 1. HEADER / NAVBAR */}
      <header className="sticky top-0 z-50 w-full backdrop-blur-md bg-[#0B0F19]/85 border-b border-[#1E293B]">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
          <a href="#" className="flex items-center gap-3 group">
            <div className="w-9 h-9 rounded-lg bg-[#111827] border border-[#1E293B] flex items-center justify-center group-hover:border-[#00D9FF] transition-colors shadow-[0_0_20px_rgba(0,217,255,0.2)]">
              <Layers className="w-5 h-5 text-[#00D9FF]" />
            </div>
            <div className="flex flex-col">
              <span className="font-bold text-lg tracking-tight text-white flex items-center gap-1.5">
                Stakio <span className="text-[11px] px-1.5 py-0.5 rounded bg-[#16243A] text-[#00D9FF] border border-[#00D9FF]/30 font-mono">v1.0</span>
              </span>
              <span className="text-[10px] text-[#64748B] tracking-wide font-mono uppercase">Software Architecture Forge</span>
            </div>
          </a>

          <nav className="hidden md:flex items-center gap-8 text-sm font-medium text-slate-300">
            <a href="#como-funciona" className="hover:text-[#00D9FF] transition-colors">Cómo Funciona</a>
            <a href="#comparativa" className="hover:text-[#00D9FF] transition-colors">Antes vs Stakio</a>
            <a href="#playground" className="hover:text-[#00D9FF] transition-colors">Playground</a>
            <a href="#seguridad" className="hover:text-[#00D9FF] transition-colors">Seguridad</a>
            <a href="#faq" className="hover:text-[#00D9FF] transition-colors">FAQ</a>
          </nav>

          <div className="flex items-center gap-3">
            <a href="https://github.com/stakio-app" target="_blank" rel="noopener noreferrer"
               className="hidden sm:flex items-center gap-2 px-3 py-1.5 rounded-lg bg-[#111827] border border-[#1E293B] hover:border-slate-500 text-xs font-mono text-slate-300 transition-all">
              <Github className="w-4 h-4 text-white" />
              <span>GitHub</span>
              <span className="w-1.5 h-1.5 rounded-full bg-[#10B981]"></span>
              <span className="text-slate-400">★ 1.4k</span>
            </a>

            <span className="hidden lg:inline-flex items-center gap-1 px-2.5 py-1 rounded-md bg-[#16243A] border border-[#1E293B] text-[11px] font-mono text-[#10B981]">
              <ShieldCheck className="w-3.5 h-3.5" /> 100% Free & MIT
            </span>

            <a href="#download" className="inline-flex items-center gap-2 px-4 py-2 rounded-lg bg-[#0070F3] hover:bg-[#3AA0FF] text-white text-xs font-semibold shadow-[0_0_20px_rgba(0,112,243,0.3)] transition-all">
              <Download className="w-3.5 h-3.5" />
              <span>Descargar</span>
            </a>
          </div>
        </div>
      </header>

      {/* 2. HERO SECTION */}
      <section className="relative pt-20 pb-24 overflow-hidden">
        <div className="absolute top-1/4 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[650px] h-[380px] bg-[#0070F3]/15 blur-[130px] rounded-full pointer-events-none" />
        
        <div className="max-w-5xl mx-auto px-4 sm:px-6 lg:px-8 text-center relative z-10">
          <div className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-[#111827] border border-[#1E293B] text-xs font-medium text-slate-300 mb-8 shadow-lg">
            <span className="flex h-2 w-2 relative">
              <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-[#00D9FF] opacity-75" />
              <span className="relative inline-flex rounded-full h-2 w-2 bg-[#00D9FF]" />
            </span>
            <span className="text-[#00D9FF] font-semibold">Open Source</span>
            <span className="text-slate-600">·</span>
            <span>Cero Registro</span>
            <span className="text-slate-600">·</span>
            <span className="text-[#10B981] font-semibold">100% Local-first</span>
          </div>

          <h1 className="text-4xl sm:text-6xl lg:text-7xl font-extrabold tracking-tight text-white leading-[1.1] mb-6">
            Deja de perder 3 horas configurando <br className="hidden sm:inline" />
            <span className="text-transparent bg-clip-text bg-gradient-to-r from-[#00D9FF] via-[#0070F3] to-[#10B981]">
              tsconfig, CORS y bases de datos.
            </span>
          </h1>

          <p className="max-w-3xl mx-auto text-lg sm:text-xl text-slate-400 font-normal leading-relaxed mb-10">
            <strong className="text-slate-200 font-semibold">Stakio</strong> compone tu Frontend, Backend API, Base de Datos y librerías de npm en un solo flujo visual. Genera proyectos limpios con TypeScript estricto en tu propia máquina y publícalos en GitHub en 30 segundos.
          </p>

          <div id="download" className="flex flex-col sm:flex-row items-center justify-center gap-4 mb-6">
            <div className="relative inline-flex rounded-xl shadow-[0_0_25px_rgba(0,112,243,0.25)]">
              <a href="https://github.com/stakio-app" className="inline-flex items-center gap-3 px-6 py-4 rounded-l-xl bg-gradient-to-r from-[#0070F3] to-blue-600 hover:from-[#3AA0FF] hover:to-blue-500 text-white font-semibold text-base transition-all">
                <Download className="w-5 h-5" />
                <span>{osText}</span>
              </a>
              <button
                onClick={() => setOsDropdownOpen(!osDropdownOpen)}
                className="px-3.5 py-4 rounded-r-xl bg-blue-700 hover:bg-blue-600 text-white border-l border-blue-500/30 transition-all flex items-center justify-center"
              >
                <ChevronDown className="w-4 h-4" />
              </button>

              {osDropdownOpen && (
                <div className="absolute top-full left-0 mt-2 w-72 bg-[#111827] border border-[#334155] rounded-xl shadow-2xl overflow-hidden z-30 text-left py-2">
                  <div className="px-3 py-1 text-[11px] font-mono text-[#64748B] uppercase">Plataformas:</div>
                  <a href="https://github.com/stakio-app" className="flex items-center gap-3 px-4 py-2.5 hover:bg-[#16243A] text-xs font-medium text-white transition-colors">
                    <Monitor className="w-4 h-4 text-[#00D9FF]" />
                    <div>
                      <div className="font-semibold">Windows</div>
                      <div className="text-[10px] text-slate-400 font-mono">Instalador nativo (.exe / x64)</div>
                    </div>
                  </a>
                  <a href="https://github.com/stakio-app" className="flex items-center gap-3 px-4 py-2.5 hover:bg-[#16243A] text-xs font-medium text-white transition-colors">
                    <Apple className="w-4 h-4 text-slate-200" />
                    <div>
                      <div className="font-semibold">macOS</div>
                      <div className="text-[10px] text-slate-400 font-mono">Apple Silicon & Intel (.dmg)</div>
                    </div>
                  </a>
                  <a href="https://github.com/stakio-app" className="flex items-center gap-3 px-4 py-2.5 hover:bg-[#16243A] text-xs font-medium text-white transition-colors">
                    <TerminalIcon className="w-4 h-4 text-[#10B981]" />
                    <div>
                      <div className="font-semibold">Linux</div>
                      <div className="text-[10px] text-slate-400 font-mono">Universal AppImage (.AppImage)</div>
                    </div>
                  </a>
                </div>
              )}
            </div>

            <a href="https://github.com/stakio-app" target="_blank" rel="noopener noreferrer"
               className="inline-flex items-center gap-2 px-6 py-4 rounded-xl bg-[#111827] hover:bg-[#16243A] border border-[#1E293B] hover:border-slate-400 text-white font-medium text-base transition-all">
              <Github className="w-5 h-5" />
              <span>Explorar en GitHub</span>
            </a>
          </div>

          <div className="grid grid-cols-2 sm:grid-cols-4 gap-4 max-w-3xl mx-auto pt-6 text-left">
            <div className="p-3 rounded-lg bg-[#111827]/60 border border-[#1E293B]/60 flex items-center gap-3">
              <Clock className="w-5 h-5 text-[#00D9FF] shrink-0" />
              <div>
                <div className="text-xs font-bold text-white">&lt; 30 Segundos</div>
                <div className="text-[10px] text-slate-400">De la idea al código</div>
              </div>
            </div>
            <div className="p-3 rounded-lg bg-[#111827]/60 border border-[#1E293B]/60 flex items-center gap-3">
              <ShieldAlert className="w-5 h-5 text-[#10B981] shrink-0" />
              <div>
                <div className="text-xs font-bold text-white">0 Conflictos</div>
                <div className="text-[10px] text-slate-400">SemVer validado</div>
              </div>
            </div>
            <div className="p-3 rounded-lg bg-[#111827]/60 border border-[#1E293B]/60 flex items-center gap-3">
              <Cpu className="w-5 h-5 text-[#F59E0B] shrink-0" />
              <div>
                <div className="text-xs font-bold text-white">100% Nativo</div>
                <div className="text-[10px] text-slate-400">Sin servidores cloud</div>
              </div>
            </div>
            <div className="p-3 rounded-lg bg-[#111827]/60 border border-[#1E293B]/60 flex items-center gap-3">
              <Code2 className="w-5 h-5 text-[#0070F3] shrink-0" />
              <div>
                <div className="text-xs font-bold text-white">TypeScript Puro</div>
                <div className="text-[10px] text-slate-400">Estructura limpia</div>
              </div>
            </div>
          </div>

          <div className="mt-8 inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-[#16243A]/70 border border-[#00D9FF]/20 text-xs font-mono text-[#00D9FF]">
            <Zap className="w-3.5 h-3.5 text-[#F59E0B] animate-pulse" />
            <span>⚡ Extensión para VS Code — Próximamente (En desarrollo público)</span>
          </div>
        </div>
      </section>

      {/* 3. COMPARATIVA ANTES VS STAKIO */}
      <section id="comparativa" className="py-20 border-t border-[#1E293B] bg-[#111827]/30">
        <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center max-w-3xl mx-auto mb-16">
            <span className="text-xs font-mono text-[#00D9FF] uppercase tracking-widest">El Contraste</span>
            <h2 className="text-3xl sm:text-4xl font-extrabold text-white mt-2">La pesadilla del setup manual vs Stakio</h2>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
            <div className="p-6 sm:p-8 rounded-2xl bg-red-950/10 border border-red-900/40">
              <div className="flex items-center justify-between mb-6">
                <span className="px-3 py-1 rounded-md bg-red-900/30 text-red-400 text-xs font-mono font-bold uppercase">❌ Forma Tradicional</span>
                <span className="text-xs font-mono text-red-400">~2 a 3 Horas</span>
              </div>
              <ul className="space-y-4 text-sm text-slate-300">
                <li className="flex items-start gap-3">
                  <span className="text-red-400 font-bold shrink-0">✕</span>
                  <span>Ejecutar múltiples generadores CLI inconexos (create-vite, express-generator).</span>
                </li>
                <li className="flex items-start gap-3">
                  <span className="text-red-400 font-bold shrink-0">✕</span>
                  <span>Luchar con versiones incompatibles de TypeScript, NodeNext y tsconfig.</span>
                </li>
                <li className="flex items-start gap-3">
                  <span className="text-red-400 font-bold shrink-0">✕</span>
                  <span>Configurar manualmente CORS, variables de entorno y conexión con base de datos.</span>
                </li>
              </ul>
            </div>

            <div className="p-6 sm:p-8 rounded-2xl bg-emerald-950/15 border border-emerald-800/40 shadow-[0_0_30px_rgba(16,185,129,0.2)]">
              <div className="flex items-center justify-between mb-6">
                <span className="px-3 py-1 rounded-md bg-emerald-900/30 text-[#10B981] text-xs font-mono font-bold uppercase">⚡ Con Stakio</span>
                <span className="text-xs font-mono text-[#10B981] font-bold">&lt; 30 Segundos</span>
              </div>
              <ul className="space-y-4 text-sm text-slate-200">
                <li className="flex items-start gap-3">
                  <span className="text-[#10B981] font-bold shrink-0">✓</span>
                  <span><strong>Lienzo unificado:</strong> Frontend, Backend, ORM y npm conectados.</span>
                </li>
                <li className="flex items-start gap-3">
                  <span className="text-[#10B981] font-bold shrink-0">✓</span>
                  <span><strong>TypeScript estricto garantizado:</strong> Sin errores de módulos.</span>
                </li>
                <li className="flex items-start gap-3">
                  <span className="text-[#10B981] font-bold shrink-0">✓</span>
                  <span><strong>Cero fricción:</strong> Schemas listos para <code className="font-mono text-xs text-[#10B981]">npm run dev</code>.</span>
                </li>
              </ul>
            </div>
          </div>
        </div>
      </section>

      {/* 4. PLAYGROUND / DEMO INTERACTIVA */}
      <section id="playground" className="py-20 border-t border-[#1E293B] bg-[#111827]/40">
        <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-10">
            <span className="text-xs font-mono text-[#00D9FF] uppercase tracking-widest">Simulador Interactivo (IKEA Effect)</span>
            <h2 className="text-2xl sm:text-3xl font-bold text-white mt-1">Arma tu stack ahora mismo</h2>
            <p className="text-sm text-slate-400 mt-2">Haz clic para personalizar tu arquitectura y observa cómo se ensambla el package.json en tiempo real.</p>
          </div>

          <div className="rounded-2xl border border-[#1E293B] bg-[#0B0F19] shadow-2xl overflow-hidden">
            <div className="bg-[#111827] px-4 py-3 border-b border-[#1E293B] flex items-center justify-between">
              <div className="flex items-center gap-2">
                <span className="w-3 h-3 rounded-full bg-red-500/80 inline-block" />
                <span className="w-3 h-3 rounded-full bg-amber-500/80 inline-block" />
                <span className="w-3 h-3 rounded-full bg-emerald-500/80 inline-block" />
                <span className="ml-3 text-xs font-mono text-slate-400">stakio-composer // forge-workbench-preview</span>
              </div>
              <span className="px-2 py-0.5 rounded text-[10px] font-mono bg-[#10B981]/20 text-[#10B981] border border-[#10B981]/40">● Ready to Build</span>
            </div>

            <div className="grid grid-cols-1 lg:grid-cols-12 gap-0">
              <div className="lg:col-span-5 p-6 border-b lg:border-b-0 lg:border-r border-[#1E293B] space-y-4">
                
                {/* Layer 1: Frontend */}
                <div className="p-3.5 rounded-xl bg-[#111827] border border-[#0070F3]/40">
                  <div className="flex items-center justify-between mb-2">
                    <span className="text-xs font-mono font-bold text-[#0070F3] uppercase">Capa 1: Frontend</span>
                    <span className="text-[10px] font-mono text-[#10B981] bg-[#10B981]/10 px-2 py-0.5 rounded">Configured</span>
                  </div>
                  <div className="grid grid-cols-2 gap-2">
                    <button
                      onClick={() => setFrontend('react')}
                      className={`px-3 py-2 rounded-lg text-xs font-medium transition-all ${
                        frontend === 'react' ? 'bg-[#16243A] border border-[#00D9FF] text-white' : 'bg-[#111827] border border-[#1E293B] text-slate-400'
                      }`}
                    >
                      ⚛️ React + Vite
                    </button>
                    <button
                      onClick={() => setFrontend('next')}
                      className={`px-3 py-2 rounded-lg text-xs font-medium transition-all ${
                        frontend === 'next' ? 'bg-[#16243A] border border-[#00D9FF] text-white' : 'bg-[#111827] border border-[#1E293B] text-slate-400'
                      }`}
                    >
                      ▲ Next.js App
                    </button>
                  </div>
                </div>

                {/* Layer 2: Backend */}
                <div className="p-3.5 rounded-xl bg-[#111827] border border-[#10B981]/40">
                  <div className="flex items-center justify-between mb-2">
                    <span className="text-xs font-mono font-bold text-[#10B981] uppercase">Capa 2: Backend API</span>
                    <span className="text-[10px] font-mono text-[#10B981] bg-[#10B981]/10 px-2 py-0.5 rounded">Configured</span>
                  </div>
                  <div className="grid grid-cols-2 gap-2">
                    <button
                      onClick={() => setBackend('express')}
                      className={`px-3 py-2 rounded-lg text-xs font-medium transition-all ${
                        backend === 'express' ? 'bg-[#16243A] border border-[#10B981] text-white' : 'bg-[#111827] border border-[#1E293B] text-slate-400'
                      }`}
                    >
                      ⚡ Express (TS)
                    </button>
                    <button
                      onClick={() => setBackend('fastify')}
                      className={`px-3 py-2 rounded-lg text-xs font-medium transition-all ${
                        backend === 'fastify' ? 'bg-[#16243A] border border-[#10B981] text-white' : 'bg-[#111827] border border-[#1E293B] text-slate-400'
                      }`}
                    >
                      🚀 Fastify (TS)
                    </button>
                  </div>
                </div>

                {/* Layer 3: Database */}
                <div className="p-3.5 rounded-xl bg-[#111827] border border-[#F59E0B]/40">
                  <div className="flex items-center justify-between mb-2">
                    <span className="text-xs font-mono font-bold text-[#F59E0B] uppercase">Capa 3: Database & ORM</span>
                    <span className="text-[10px] font-mono text-[#10B981] bg-[#10B981]/10 px-2 py-0.5 rounded">Configured</span>
                  </div>
                  <div className="grid grid-cols-2 gap-2">
                    <button
                      onClick={() => setDb('prisma')}
                      className={`px-3 py-2 rounded-lg text-xs font-medium transition-all ${
                        db === 'prisma' ? 'bg-[#16243A] border border-[#F59E0B] text-white' : 'bg-[#111827] border border-[#1E293B] text-slate-400'
                      }`}
                    >
                      🐘 Postgres + Prisma
                    </button>
                    <button
                      onClick={() => setDb('drizzle')}
                      className={`px-3 py-2 rounded-lg text-xs font-medium transition-all ${
                        db === 'drizzle' ? 'bg-[#16243A] border border-[#F59E0B] text-white' : 'bg-[#111827] border border-[#1E293B] text-slate-400'
                      }`}
                    >
                      💧 Postgres + Drizzle
                    </button>
                  </div>
                </div>

                {/* Extra Packages */}
                <div className="pt-2">
                  <span className="text-xs font-mono text-slate-400 block mb-2">Paquetes de npm:</span>
                  <div className="flex flex-wrap gap-2">
                    <button
                      onClick={() => togglePkg('zod')}
                      className={`px-2.5 py-1 rounded-md text-xs font-mono transition-all ${
                        extraPkgs.zod ? 'bg-blue-950/80 border border-blue-600 text-cyan-300' : 'bg-[#111827] border border-[#1E293B] text-slate-500'
                      }`}
                    >
                      + zod
                    </button>
                    <button
                      onClick={() => togglePkg('axios')}
                      className={`px-2.5 py-1 rounded-md text-xs font-mono transition-all ${
                        extraPkgs.axios ? 'bg-blue-950/80 border border-blue-600 text-cyan-300' : 'bg-[#111827] border border-[#1E293B] text-slate-500'
                      }`}
                    >
                      + axios
                    </button>
                    <button
                      onClick={() => togglePkg('tailwind')}
                      className={`px-2.5 py-1 rounded-md text-xs font-mono transition-all ${
                        extraPkgs.tailwind ? 'bg-blue-950/80 border border-blue-600 text-cyan-300' : 'bg-[#111827] border border-[#1E293B] text-slate-500'
                      }`}
                    >
                      + tailwindcss (dev)
                    </button>
                  </div>
                </div>
              </div>

              {/* Live JSON Preview */}
              <div className="lg:col-span-7 bg-[#070D17] p-6 flex flex-col justify-between font-mono text-xs">
                <div>
                  <div className="flex items-center justify-between pb-3 mb-3 border-b border-[#1E293B]/60">
                    <div className="flex items-center gap-2">
                      <FileCode className="w-4 h-4 text-[#00D9FF]" />
                      <span className="text-slate-300">package.json (Ensamblado en vivo)</span>
                    </div>
                    <span className="text-[11px] text-[#10B981]">✓ Válido SemVer</span>
                  </div>
                  <pre className="text-slate-300 leading-relaxed overflow-x-auto whitespace-pre">
                    {getPackageJson()}
                  </pre>
                </div>
                <div className="mt-4 pt-3 border-t border-[#1E293B]/60 text-[11px] text-slate-400 flex items-center justify-between">
                  <div>
                    <span className="text-[#10B981]">➜</span>
                    <span className="text-slate-300"> $ stakio forge --local</span>
                  </div>
                  <a href="#download" className="text-[#00D9FF] hover:underline font-bold">
                    Descargar Stakio ➔
                  </a>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* 5. CÓMO FUNCIONA */}
      <section id="como-funciona" className="py-24 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="text-center max-w-3xl mx-auto mb-16">
          <span className="text-xs font-mono text-[#00D9FF] uppercase tracking-widest">Flujo de Trabajo</span>
          <h2 className="text-3xl sm:text-4xl font-extrabold text-white mt-2">Cómo funciona la forja</h2>
          <p className="text-slate-400 text-base mt-3">De cero a un repositorio listo para producción en 4 pasos transparentes.</p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          <div className="p-6 rounded-2xl bg-[#111827] border border-[#1E293B] hover:border-[#0070F3] transition-all">
            <div className="w-10 h-10 rounded-xl bg-[#0070F3]/10 border border-[#0070F3]/30 flex items-center justify-center text-[#00D9FF] mb-4 font-mono font-bold text-sm">
              01
            </div>
            <h3 className="text-lg font-bold text-white mb-2">1. Componer</h3>
            <p className="text-xs sm:text-sm text-slate-400 leading-relaxed">
              Elige Frontend (React, Next.js, Vue), Backend (Express, Fastify, NestJS) y ORM (Prisma, Drizzle, Mongoose) con soporte TypeScript.
            </p>
          </div>

          <div className="p-6 rounded-2xl bg-[#111827] border border-[#1E293B] hover:border-[#00D9FF] transition-all">
            <div className="w-10 h-10 rounded-xl bg-[#00D9FF]/10 border border-[#00D9FF]/30 flex items-center justify-center text-[#00D9FF] mb-4 font-mono font-bold text-sm">
              02
            </div>
            <h3 className="text-lg font-bold text-white mb-2">2. Inspeccionar</h3>
            <p className="text-xs sm:text-sm text-slate-400 leading-relaxed">
              Busca paquetes directamente en la API oficial de npm. Revisa versiones, salud (Healthy), licencias y clasifica entre prod y dev.
            </p>
          </div>

          <div className="p-6 rounded-2xl bg-[#111827] border border-[#1E293B] hover:border-[#10B981] transition-all">
            <div className="w-10 h-10 rounded-xl bg-[#10B981]/10 border border-[#10B981]/30 flex items-center justify-center text-[#10B981] mb-4 font-mono font-bold text-sm">
              03
            </div>
            <h3 className="text-lg font-bold text-white mb-2">3. Generar</h3>
            <p className="text-xs sm:text-sm text-slate-400 leading-relaxed">
              Escribe carpetas, package.json, .env.example y ejecuta npm install en segundo plano sin congelar la pantalla.
            </p>
          </div>

          <div className="p-6 rounded-2xl bg-[#111827] border border-[#1E293B] hover:border-[#F59E0B] transition-all">
            <div className="w-10 h-10 rounded-xl bg-[#F59E0B]/10 border border-[#F59E0B]/30 flex items-center justify-center text-[#F59E0B] mb-4 font-mono font-bold text-sm">
              04
            </div>
            <h3 className="text-lg font-bold text-white mb-2">4. Publicar</h3>
            <p className="text-xs sm:text-sm text-slate-400 leading-relaxed">
              Exporta tu stack como ZIP para compartir o crea el repositorio remoto público/privado en GitHub con su commit inicial en un clic.
            </p>
          </div>
        </div>
      </section>

      {/* 6. SEGURIDAD Y REQUISITOS */}
      <section id="seguridad" className="py-20 bg-[#111827]/50 border-t border-[#1E293B]">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center max-w-3xl mx-auto mb-16">
            <span className="text-xs font-mono text-[#10B981] uppercase tracking-widest">Confianza Técnica</span>
            <h2 className="text-3xl sm:text-4xl font-extrabold text-white mt-2">Seguridad y Transparencia Absoluta</h2>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-16">
            <div className="p-6 rounded-2xl bg-[#0B0F19] border border-[#1E293B]">
              <HardDrive className="w-8 h-8 text-[#00D9FF] mb-4" />
              <h4 className="text-base font-bold text-white mb-1">100% Local-First</h4>
              <p className="text-xs text-slate-400 leading-relaxed">Tus archivos se generan directamente en tu disco. Ningún código se envía a la nube.</p>
            </div>
            <div className="p-6 rounded-2xl bg-[#0B0F19] border border-[#1E293B]">
              <Key className="w-8 h-8 text-[#10B981] mb-4" />
              <h4 className="text-base font-bold text-white mb-1">Cero Secretos</h4>
              <p className="text-xs text-slate-400 leading-relaxed">Generación de .env.example limpia. Las credenciales de GitHub no se almacenan externamente.</p>
            </div>
            <div className="p-6 rounded-2xl bg-[#0B0F19] border border-[#1E293B]">
              <Shield className="w-8 h-8 text-[#F59E0B] mb-4" />
              <h4 className="text-base font-bold text-white mb-1">Permisos Mínimos</h4>
              <p className="text-xs text-slate-400 leading-relaxed">La integración con GitHub solo solicita el scope indispensable para crear el repositorio.</p>
            </div>
            <div className="p-6 rounded-2xl bg-[#0B0F19] border border-[#1E293B]">
              <Binary className="w-8 h-8 text-[#0070F3] mb-4" />
              <h4 className="text-base font-bold text-white mb-1">Checksums SHA-256</h4>
              <p className="text-xs text-slate-400 leading-relaxed">Cada ejecutable y binario público cuenta con firmas criptográficas verificables.</p>
            </div>
          </div>
        </div>
      </section>

      {/* 7. FAQ */}
      <section id="faq" className="py-24 max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="text-center mb-16">
          <span className="text-xs font-mono text-[#00D9FF] uppercase tracking-widest">Preguntas Frecuentes</span>
          <h2 className="text-3xl font-extrabold text-white mt-2">Dudas técnicas resueltas</h2>
        </div>

        <div className="space-y-4">
          {[
            {
              id: 1,
              q: '¿Es realmente 100% gratis y Open Source?',
              a: 'Sí. Todo el código fuente está disponible públicamente en GitHub bajo la licencia permisiva MIT. No hay suscripciones, planes premium bloqueados ni límites en la cantidad de proyectos que puedes generar.',
            },
            {
              id: 2,
              q: '¿Por qué usar Stakio en lugar de comandos individuales como create-vite o create-next-app?',
              a: 'Los generadores individuales solo resuelven una parte aislada (solo el frontend o solo el backend). Stakio unifica en una sola interfaz la conexión entre cliente, servidor API, base de datos relacional/NoSQL, ORM fuertemente tipado y librerías de npm, generando los archivos de configuración cruzada (.env, tsconfig, schemas de Prisma y scripts) en un solo flujo orquestado.',
            },
            {
              id: 3,
              q: '¿Qué pasará cuando se lance la extensión para Visual Studio Code?',
              a: 'La extensión de VS Code permitirá abrir este mismo lienzo de composición directamente desde tu editor, inspeccionar paquetes npm y agregar nuevas capas arquitectónicas a proyectos existentes sin salir de tu entorno de desarrollo.',
            },
            {
              id: 4,
              q: '¿Cómo reportar bugs o contribuir con nuevas plantillas de frameworks?',
              a: 'Puedes abrir un Issue o enviar un Pull Request en el repositorio oficial de GitHub. Toda la estructura de plantillas y presets está modularizada en archivos JSON y generadores de Python fáciles de extender.',
            },
          ].map((item) => (
            <div key={item.id} className="rounded-xl bg-[#111827] border border-[#1E293B] overflow-hidden">
              <button
                onClick={() => toggleFaq(item.id)}
                className="w-full px-6 py-4 text-left flex items-center justify-between text-white font-semibold text-sm sm:text-base hover:bg-[#16243A] transition-colors"
              >
                <span>{item.q}</span>
                <ChevronDown className={`w-5 h-5 text-[#00D9FF] transition-transform ${openFaq === item.id ? 'rotate-180' : ''}`} />
              </button>
              {openFaq === item.id && (
                <div className="px-6 pb-4 text-xs sm:text-sm text-slate-400 leading-relaxed border-t border-[#1E293B]/40 pt-3">
                  {item.a}
                </div>
              )}
            </div>
          ))}
        </div>
      </section>

      {/* 8. FINAL CALL TO ACTION */}
      <section className="py-20 border-t border-[#1E293B] bg-gradient-to-b from-[#0B0F19] to-[#070D17] text-center">
        <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="w-12 h-12 rounded-2xl bg-[#111827] border border-[#00D9FF] flex items-center justify-center mx-auto mb-6 shadow-[0_0_25px_rgba(0,217,255,0.25)]">
            <Hammer className="w-6 h-6 text-[#00D9FF]" />
          </div>
          <h2 className="text-3xl sm:text-5xl font-extrabold text-white tracking-tight mb-4">
            ¿Listo para forjar tu próximo proyecto?
          </h2>
          <p className="text-slate-400 text-base sm:text-lg mb-8 max-w-2xl mx-auto">
            Descarga Stakio gratis hoy mismo y ahorra horas de configuración en cada nuevo repositorio.
          </p>
          <div className="flex flex-col sm:flex-row items-center justify-center gap-4">
            <a href="#download" className="inline-flex items-center gap-2 px-8 py-4 rounded-xl bg-[#0070F3] hover:bg-[#3AA0FF] text-white font-bold text-base shadow-[0_0_30px_rgba(0,112,243,0.3)] transition-all">
              <Download className="w-5 h-5" />
              <span>Descargar Stakio v1.0</span>
            </a>
            <a href="https://github.com/stakio-app" target="_blank" rel="noopener noreferrer" className="inline-flex items-center gap-2 px-6 py-4 rounded-xl bg-[#111827] hover:bg-[#16243A] border border-[#1E293B] text-slate-300 font-medium text-base transition-all">
              <Github className="w-5 h-5" />
              <span>Ver Releases en GitHub</span>
            </a>
          </div>
        </div>
      </section>

      {/* 9. FOOTER */}
      <footer className="border-t border-[#1E293B] bg-[#0B0F19] py-12">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex flex-col md:flex-row items-center justify-between gap-6">
          <div className="flex items-center gap-3">
            <div className="w-8 h-8 rounded-lg bg-[#111827] border border-[#1E293B] flex items-center justify-center">
              <Layers className="w-4 h-4 text-[#00D9FF]" />
            </div>
            <div>
              <span className="font-bold text-sm text-white">Stakio</span>
              <p className="text-[11px] text-slate-500 font-mono">Software Architecture Forge · Open Source under MIT License.</p>
            </div>
          </div>

          <div className="flex items-center gap-6 text-xs text-slate-400 font-medium">
            <a href="https://github.com/stakio-app" target="_blank" rel="noopener noreferrer" className="hover:text-white transition-colors">Releases</a>
            <a href="#seguridad" className="hover:text-white transition-colors">Seguridad</a>
            <a href="https://github.com/stakio-app" target="_blank" rel="noopener noreferrer" className="hover:text-white transition-colors">Documentación</a>
            <a href="https://github.com/stakio-app" target="_blank" rel="noopener noreferrer" className="hover:text-white transition-colors">Licencia MIT</a>
          </div>

          <a href="https://github.com/stakio-app" target="_blank" rel="noopener noreferrer" className="flex items-center gap-2 text-xs font-mono text-[#00D9FF] hover:text-white transition-colors">
            <Github className="w-4 h-4" />
            <span>github.com/stakio-app</span>
          </a>
        </div>
      </footer>

    </div>
  );
}
