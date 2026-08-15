import React from 'react';
import type { MachineOverviewData } from '../../types';
import { Cpu, Activity, AlertTriangle } from 'lucide-react';

interface MachineOverviewCardProps {
  machine: MachineOverviewData;
}

export const MachineOverviewCard: React.FC<MachineOverviewCardProps> = ({ machine }) => {
  // Format numerical health (92) as a string percentage (92%)
  const formattedHealth = `${machine.health}%`;

  return (
    <div className="bg-slate-900/80 border border-slate-800 rounded-xl p-5 shadow-sm space-y-4">
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-3">
          <div className="p-2 bg-slate-800 rounded-lg text-cyan-400">
            <Cpu className="h-5 w-5" />
          </div>
          <div>
            <h3 className="font-semibold text-slate-100 text-lg">{machine.name}</h3>
            <p className="text-xs text-slate-400">{machine.type}</p>
          </div>
        </div>
        <span className="px-3 py-1 text-xs font-semibold rounded-full bg-emerald-500/10 border border-emerald-500/30 text-emerald-400">
          {machine.status}
        </span>
      </div>

      <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 pt-2 border-t border-slate-800/60">
        <div className="bg-slate-950/60 p-3 rounded-lg border border-slate-800/40">
          <p className="text-xs text-slate-400">Machine ID</p>
          <p className="text-sm font-semibold font-mono text-slate-200 mt-0.5">{machine.code}</p>
        </div>

        <div className="bg-slate-950/60 p-3 rounded-lg border border-slate-800/40">
          <p className="text-xs text-slate-400">Current Status</p>
          <div className="flex items-center gap-1.5 mt-0.5">
            <span className="h-2 w-2 rounded-full bg-emerald-400"></span>
            <p className="text-sm font-semibold text-emerald-400">{machine.status}</p>
          </div>
        </div>

        <div className="bg-slate-950/60 p-3 rounded-lg border border-slate-800/40">
          <div className="flex items-center justify-between">
            <p className="text-xs text-slate-400">Machine Health</p>
            <Activity className="h-3.5 w-3.5 text-cyan-400" />
          </div>
          <p className="text-sm font-semibold text-cyan-400 mt-0.5">{formattedHealth}</p>
          {/* Visual health bar */}
          <div className="w-full bg-slate-800 h-1 rounded-full mt-2 overflow-hidden">
            <div
              className="bg-cyan-400 h-full rounded-full transition-all duration-500"
              style={{ width: `${machine.health}%` }}
            ></div>
          </div>
        </div>

        <div className="bg-slate-950/60 p-3 rounded-lg border border-slate-800/40">
          <div className="flex items-center justify-between">
            <p className="text-xs text-slate-400">Risk Assessment</p>
            <AlertTriangle className="h-3.5 w-3.5 text-emerald-400" />
          </div>
          <p className="text-sm font-semibold text-slate-200 mt-0.5">
            {machine.riskScore} <span className="text-xs text-slate-500 font-normal">/ 100</span>
          </p>
        </div>
      </div>
    </div>
  );
};
