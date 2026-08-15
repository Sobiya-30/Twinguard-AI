import React from 'react';
import type { AIInsightData } from '../../types';
import { Sparkles, CheckCircle2, ArrowRight } from 'lucide-react';

interface AIInsightCardProps {
  insight: AIInsightData;
}

export const AIInsightCard: React.FC<AIInsightCardProps> = ({ insight }) => {
  return (
    <div className="bg-slate-900/80 border border-slate-800 rounded-xl p-5 shadow-sm space-y-4">
      <div className="flex items-center gap-2.5">
        <div className="p-2 bg-indigo-500/10 border border-indigo-500/30 rounded-lg text-indigo-400">
          <Sparkles className="h-5 w-5" />
        </div>
        <div>
          <h3 className="font-semibold text-slate-100 text-base">AI Diagnostic Insights</h3>
          <p className="text-xs text-slate-400">Automated machine health explanation</p>
        </div>
      </div>

      <div className="bg-slate-950/80 p-3.5 rounded-lg border border-slate-800/80 space-y-3">
        <p className="text-sm font-medium text-slate-200 flex items-center gap-2">
          <span className="h-2 w-2 rounded-full bg-cyan-400"></span>
          {insight.headline}
        </p>

        <div>
          <p className="text-xs font-semibold text-slate-400 mb-2 uppercase tracking-wider">
            Contributing Signals
          </p>
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
            {insight.signals.map((sig) => (
              <div
                key={sig.id}
                className="flex items-center gap-2 text-xs bg-slate-900/60 p-2 rounded border border-slate-800/40 text-slate-300"
              >
                <CheckCircle2 className="h-4 w-4 text-emerald-400 shrink-0" />
                <span>{sig.label}</span>
              </div>
            ))}
          </div>
        </div>
      </div>

      <div className="flex items-center justify-between bg-slate-950/60 p-3 rounded-lg border border-slate-800/50 text-xs">
        <div className="flex items-center gap-2 text-slate-300">
          <span className="font-semibold text-slate-400">Recommended Action:</span>
          <span className="text-cyan-400 font-medium">{insight.recommendedAction}</span>
        </div>
        <ArrowRight className="h-4 w-4 text-slate-500" />
      </div>
    </div>
  );
};
