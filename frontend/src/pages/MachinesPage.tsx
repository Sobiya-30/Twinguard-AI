import React from 'react';

export const MachinesPage: React.FC = () => {
  return (
    <div className="space-y-6">
      <div className="flex flex-col gap-1">
        <h2 className="text-2xl font-bold text-slate-100">Industrial Machines</h2>
        <p className="text-sm text-slate-400">
          Overview of registered physical assets and health scores.
        </p>
      </div>

      <div className="p-8 bg-slate-900/40 border border-slate-800/80 rounded-xl text-center">
        <p className="text-slate-400 text-sm">
          Machines page placeholder initialized. Route: <code className="text-cyan-400">/machines</code>
        </p>
      </div>
    </div>
  );
};
