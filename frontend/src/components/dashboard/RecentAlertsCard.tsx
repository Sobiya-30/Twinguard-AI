import React from 'react';
import type { SystemAlert } from '../../types';
import { Bell, AlertTriangle, Info, CheckCircle } from 'lucide-react';

interface RecentAlertsCardProps {
  alerts: SystemAlert[];
}

export const RecentAlertsCard: React.FC<RecentAlertsCardProps> = ({ alerts }) => {
  const getSeverityBadge = (severity: SystemAlert['severity']) => {
    switch (severity) {
      case 'CRITICAL':
        return {
          badge: 'bg-rose-500/10 text-rose-400 border-rose-500/30',
          icon: <AlertTriangle className="h-4 w-4 text-rose-400" />,
        };
      case 'WARNING':
        return {
          badge: 'bg-amber-500/10 text-amber-400 border-amber-500/30',
          icon: <AlertTriangle className="h-4 w-4 text-amber-400" />,
        };
      default:
        return {
          badge: 'bg-cyan-500/10 text-cyan-400 border-cyan-500/30',
          icon: <Info className="h-4 w-4 text-cyan-400" />,
        };
    }
  };

  return (
    <div className="bg-slate-900/80 border border-slate-800 rounded-xl p-5 shadow-sm space-y-4 flex flex-col justify-between">
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-2.5">
          <div className="p-2 bg-slate-950 rounded-lg text-amber-400">
            <Bell className="h-5 w-5" />
          </div>
          <div>
            <h3 className="font-semibold text-slate-100 text-base">Recent System Alerts</h3>
            <p className="text-xs text-slate-400">Telemetry event log</p>
          </div>
        </div>
        <span className="text-xs text-slate-400 font-mono">{alerts.length} events</span>
      </div>

      {alerts.length === 0 ? (
        <div className="p-6 bg-slate-950/60 rounded-lg border border-slate-800/60 text-center space-y-2">
          <CheckCircle className="h-6 w-6 text-emerald-400 mx-auto" />
          <p className="text-xs text-slate-300 font-medium">No active critical alerts.</p>
        </div>
      ) : (
        <div className="space-y-2.5">
          {alerts.map((alt) => {
            const sev = getSeverityBadge(alt.severity);
            return (
              <div
                key={alt.id}
                className="flex items-center justify-between bg-slate-950/80 p-3 rounded-lg border border-slate-800/70"
              >
                <div className="flex items-center gap-3">
                  <div className="p-1.5 bg-slate-900 rounded">{sev.icon}</div>
                  <div>
                    <p className="text-xs font-semibold text-slate-200">{alt.title}</p>
                    <p className="text-[10px] text-slate-500 font-mono">{alt.timeAgo}</p>
                  </div>
                </div>
                <span
                  className={`px-2 py-0.5 text-[10px] font-semibold rounded border ${sev.badge}`}
                >
                  {alt.severity}
                </span>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
};
