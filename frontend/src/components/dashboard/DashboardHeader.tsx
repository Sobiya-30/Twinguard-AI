import React from 'react';
import { Cpu, ShieldCheck } from 'lucide-react';

interface DashboardHeaderProps {
  machineName: string;
  lastUpdated: string;
}

export const DashboardHeader: React.FC<DashboardHeaderProps> = ({ machineName, lastUpdated }) => {
  return (
    <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 pb-4 border-b border-slate-800">
      <div className="flex items-center gap-3">
        <div className="p-2.5 bg-cyan-500/10 border border-cyan-500/30 rounded-lg text-cyan-400">
          <ShieldCheck className="h-7 w-7" />
        </div>
        <div>
          <div className="flex items-center gap-3">
            <h1 className="text-2xl font-bold tracking-tight text-slate-100">TwinGuard AI</h1>
            <span className="inline-flex items-center gap-1.5 px-2.5 py-0.5 rounded-full text-xs font-semibold bg-emerald-500/10 border border-emerald-500/30 text-emerald-400">
              <span className="h-2 w-2 rounded-full bg-emerald-400 animate-pulse"></span>
              LIVE
            </span>
          </div>
          <p className="text-xs text-slate-400">Digital Twin & Predictive Maintenance</p>
        </div>
      </div>

      <div className="flex items-center gap-4 bg-slate-900/80 border border-slate-800/80 px-4 py-2 rounded-lg text-xs">
        <div className="flex items-center gap-2 text-slate-300">
          <Cpu className="h-4 w-4 text-cyan-400" />
          <span className="text-slate-400">Machine:</span>
          <span className="font-semibold text-slate-100">{machineName}</span>
        </div>
        <div className="h-4 w-[1px] bg-slate-800"></div>
        <div className="text-slate-400">
          Last updated: <span className="text-slate-200 font-mono">{lastUpdated}</span>
        </div>
      </div>
    </div>
  );
};
