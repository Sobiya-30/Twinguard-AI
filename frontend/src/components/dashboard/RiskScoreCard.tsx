import React from 'react';
import type { RiskAssessmentData } from '../../types';
import { ShieldCheck, AlertCircle } from 'lucide-react';

interface RiskScoreCardProps {
  risk: RiskAssessmentData;
}

export const RiskScoreCard: React.FC<RiskScoreCardProps> = ({ risk }) => {
  // Percentage for progress ring (14/100 -> 14%)
  const percentage = Math.min(100, Math.max(0, (risk.score / risk.maxScore) * 100));
  
  // Calculate SVG stroke offset for gauge
  const radius = 42;
  const circumference = 2 * Math.PI * radius;
  const strokeDashoffset = circumference - (percentage / 100) * circumference;

  return (
    <div className="bg-slate-900/80 border border-slate-800 rounded-xl p-5 shadow-sm space-y-4 flex flex-col justify-between">
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-2">
          <div className="p-2 bg-slate-950 rounded-lg text-emerald-400">
            <ShieldCheck className="h-5 w-5" />
          </div>
          <div>
            <h3 className="font-semibold text-slate-100 text-base">AI Machine Risk</h3>
            <p className="text-xs text-slate-400">Predictive Anomaly Metric</p>
          </div>
        </div>
        <span className="px-2.5 py-0.5 text-xs font-semibold rounded-full bg-emerald-500/10 border border-emerald-500/30 text-emerald-400">
          {risk.level}
        </span>
      </div>

      <div className="flex items-center justify-around py-2">
        {/* SVG Circular Progress Gauge */}
        <div className="relative flex items-center justify-center">
          <svg className="w-28 h-28 transform -rotate-90">
            {/* Track Circle */}
            <circle
              cx="56"
              cy="56"
              r={radius}
              stroke="#1e293b"
              strokeWidth="8"
              fill="transparent"
            />
            {/* Risk Score Gauge Circle */}
            <circle
              cx="56"
              cy="56"
              r={radius}
              stroke="#10b981"
              strokeWidth="8"
              fill="transparent"
              strokeDasharray={circumference}
              strokeDashoffset={strokeDashoffset}
              strokeLinecap="round"
              className="transition-all duration-700 ease-out"
            />
          </svg>

          {/* Centered Gauge Value */}
          <div className="absolute flex flex-col items-center justify-center text-center">
            <span className="text-2xl font-bold font-mono text-slate-100">{risk.score}</span>
            <span className="text-[10px] text-slate-400 uppercase tracking-wider font-semibold">/ {risk.maxScore}</span>
          </div>
        </div>

        <div className="space-y-2">
          <div className="bg-slate-950/80 p-3 rounded-lg border border-slate-800/80 space-y-1">
            <div className="flex items-center gap-1.5 text-xs text-slate-300 font-medium">
              <AlertCircle className="h-3.5 w-3.5 text-emerald-400" />
              <span>Risk Status</span>
            </div>
            <p className="text-sm font-semibold text-emerald-400">{risk.level}</p>
          </div>
          <p className="text-[11px] text-slate-400 max-w-[130px] leading-tight">
            Based on real-time multi-sensor baseline alignment.
          </p>
        </div>
      </div>
    </div>
  );
};
