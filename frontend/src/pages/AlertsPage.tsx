import React from 'react';

export const AlertsPage: React.FC = () => {
  return (
    <div className="space-y-6">
      <div className="flex flex-col gap-1">
        <h2 className="text-2xl font-bold text-slate-100">System Alerts</h2>
        <p className="text-sm text-slate-400">
          Predictive anomaly alerts and maintenance notifications log.
        </p>
      </div>

      <div className="p-8 bg-slate-900/40 border border-slate-800/80 rounded-xl text-center">
        <p className="text-slate-400 text-sm">
          Alerts page placeholder initialized. Route: <code className="text-cyan-400">/alerts</code>
        </p>
      </div>
    </div>
  );
};
