import React from 'react';
import { Activity, Cpu, ShieldCheck } from 'lucide-react';

export const DashboardPage: React.FC = () => {
  return (
    <div className="space-y-6">
      <div className="flex flex-col gap-1">
        <h2 className="text-2xl font-bold text-slate-100">Digital Twin Dashboard</h2>
        <p className="text-sm text-slate-400">
          Real-time industrial asset telemetry, AI health predictions, and predictive maintenance alerts.
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="p-5 bg-slate-900/60 border border-slate-800 rounded-xl flex items-center gap-4">
          <div className="p-3 bg-cyan-500/10 rounded-lg text-cyan-400">
            <Cpu className="h-6 w-6" />
          </div>
          <div>
            <p className="text-xs text-slate-400">Monitored Assets</p>
            <p className="text-lg font-semibold text-slate-200">Ready for Integration</p>
          </div>
        </div>

        <div className="p-5 bg-slate-900/60 border border-slate-800 rounded-xl flex items-center gap-4">
          <div className="p-3 bg-emerald-500/10 rounded-lg text-emerald-400">
            <Activity className="h-6 w-6" />
          </div>
          <div>
            <p className="text-xs text-slate-400">Telemetry Pipeline</p>
            <p className="text-lg font-semibold text-slate-200">TanStack Query Ready</p>
          </div>
        </div>

        <div className="p-5 bg-slate-900/60 border border-slate-800 rounded-xl flex items-center gap-4">
          <div className="p-3 bg-indigo-500/10 rounded-lg text-indigo-400">
            <ShieldCheck className="h-6 w-6" />
          </div>
          <div>
            <p className="text-xs text-slate-400">AI Health Models</p>
            <p className="text-lg font-semibold text-slate-200">Awaiting Backend API</p>
          </div>
        </div>
      </div>

      <div className="p-8 bg-slate-900/40 border border-slate-800/80 rounded-xl text-center">
        <p className="text-slate-400 text-sm">
          Primary Dashboard route initialized. Ready for Digital Twin 3D/telemetry components.
        </p>
      </div>
    </div>
  );
};
