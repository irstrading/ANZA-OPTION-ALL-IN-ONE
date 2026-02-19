import React, { useState, useEffect } from 'react';
import { Brain, Activity, ShieldAlert, Settings, Palette } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';

const themes = {
  obsidian: 'bg-slate-950 text-slate-50',
  blue: 'bg-[#106EBE] text-white',
  cream: 'bg-[#FFFDF2] text-black',
  mint: 'bg-[#0FFCBE] text-black',
  beige: 'bg-[#DDD0C8] text-[#323232]'
};

const App = () => {
  const [data, setData] = useState<any>(null);
  const [theme, setTheme] = useState<keyof typeof themes>('obsidian');

  useEffect(() => {
    const fetchData = async () => {
      try {
        const response = await fetch('http://localhost:8000/api/market-summary');
        setData(await response.json());
      } catch (e) {}
    };
    fetchData();
    const interval = setInterval(fetchData, 2000);
    return () => clearInterval(interval);
  }, []);

  return (
    <div className={`min-h-screen ${themes[theme]} transition-colors duration-500 p-8 font-sans overflow-hidden`}>
      <header className="flex justify-between items-center mb-10">
        <div>
          <h1 className="text-4xl font-black tracking-tighter uppercase">Anza Neural Hub</h1>
          <p className="opacity-60 text-sm font-bold tracking-widest uppercase mt-1">Quant Derivatives Infrastructure</p>
        </div>
        <div className="flex items-center space-x-4">
          <div className="flex bg-black/10 p-1 rounded-full border border-white/10">
            {Object.keys(themes).map((t) => (
              <button
                key={t}
                onClick={() => setTheme(t as any)}
                className={`w-6 h-6 rounded-full m-1 border border-white/20 ${t === 'obsidian' ? 'bg-slate-900' : t === 'blue' ? 'bg-[#106EBE]' : t === 'cream' ? 'bg-[#FFFDF2]' : t === 'mint' ? 'bg-[#0FFCBE]' : 'bg-[#DDD0C8]'}`}
              />
            ))}
          </div>
          <div className="flex items-center space-x-2 bg-black/20 px-4 py-2 rounded-full border border-white/5">
            <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></span>
            <span className="text-xs font-black uppercase">Live</span>
          </div>
        </div>
      </header>

      <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
        {/* Spot Card */}
        <div className="md:col-span-3 bg-white/5 backdrop-blur-2xl border border-white/10 rounded-[2rem] p-10 shadow-2xl relative overflow-hidden group">
          <div className="relative z-10 flex justify-between items-start">
            <div>
              <p className="opacity-50 text-xs font-black uppercase tracking-[0.3em]">NIFTY Spot Index</p>
              <h2 className="text-7xl font-black mt-4 tracking-tighter">₹{data?.spot?.lp || '22,000.00'}</h2>
            </div>
            <div className="text-right">
              <p className="opacity-50 text-xs font-black uppercase tracking-[0.3em]">Net Gamma Exp</p>
              <p className="text-3xl font-black mt-2 text-emerald-400">+{data?.greeks?.total_gex ? (data.greeks.total_gex / 1000000).toFixed(2) : '1.20'}M</p>
            </div>
          </div>

          <div className="h-48 mt-12 w-full flex items-end justify-between gap-1">
            {Array.from({ length: 24 }).map((_, i) => (
              <motion.div
                key={i}
                initial={{ height: 0 }}
                animate={{ height: `${Math.random() * 80 + 20}%` }}
                className="flex-1 bg-gradient-to-t from-emerald-500/20 to-emerald-400/40 rounded-t-sm border-t border-emerald-400/30"
              />
            ))}
          </div>
        </div>

        {/* Bias Card */}
        <div className="bg-white/5 backdrop-blur-2xl border border-white/10 rounded-[2rem] p-8 shadow-2xl flex flex-col">
          <div className="flex items-center space-x-2 mb-8">
            <Brain className="w-6 h-6 text-blue-400" />
            <h3 className="text-sm font-black uppercase tracking-widest opacity-60">AI Bias Score</h3>
          </div>

          <div className="flex-1 flex flex-col justify-center">
            <span className="text-6xl font-black text-emerald-400">+{data?.bias?.score || '0.85'}</span>
            <p className="text-xl font-bold mt-2 uppercase tracking-tight">{data?.bias?.regime || 'Trending'}</p>
          </div>

          <div className="mt-8 space-y-4">
            <div className="flex justify-between items-center py-3 border-t border-white/5">
              <span className="text-xs font-black opacity-40 uppercase">PCR (OI)</span>
              <span className="font-black">1.15</span>
            </div>
            <div className="flex justify-between items-center py-3 border-t border-white/5">
              <span className="text-xs font-black opacity-40 uppercase">Max Pain</span>
              <span className="font-black">22,000</span>
            </div>
          </div>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mt-6">
        {['Gamma Wall', 'Vanna Flow', 'Charm Decay', 'Delta Accel'].map((m) => (
          <div key={m} className="bg-white/5 backdrop-blur-lg border border-white/5 rounded-2xl p-6">
            <p className="text-[10px] font-black opacity-40 uppercase tracking-widest">{m}</p>
            <p className="text-xl font-black mt-1">STABLE</p>
          </div>
        ))}
      </div>
    </div>
  );
};

export default App;
