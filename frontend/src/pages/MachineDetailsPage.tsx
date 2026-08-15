import React from 'react';
import { useParams } from 'react-router-dom';

export const MachineDetailsPage: React.FC = () => {
  const { id } = useParams<{ id: string }>();

  return (
    <div className="space-y-6">
      <div className="flex flex-col gap-1">
        <h2 className="text-2xl font-bold text-slate-100">Machine Details</h2>
        <p className="text-sm text-slate-400">
          Telemetry trends, sensor charts, and Remaining Useful Life (RUL) metrics.
        </p>
      </div>

      <div className="p-8 bg-slate-900/40 border border-slate-800/80 rounded-xl text-center space-y-2">
        <p className="text-slate-200 font-medium">
          Machine Identifier: <span className="text-cyan-400 font-mono">{id || 'Unknown'}</span>
        </p>
        <p className="text-slate-400 text-sm">
          Machine Details page placeholder initialized. Route: <code className="text-cyan-400">/machines/:id</code>
        </p>
      </div>
    </div>
  );
};
