import React from 'react';
import type { SensorReading } from '../../types';
import { Thermometer, Activity, Gauge, Zap, TrendingUp, TrendingDown, Minus } from 'lucide-react';

interface SensorCardProps {
  sensor: SensorReading;
}

export const SensorCard: React.FC<SensorCardProps> = ({ sensor }) => {
  // Select Lucide Icon based on sensor ID
  const getIcon = () => {
    switch (sensor.id) {
      case 'temp':
        return <Thermometer className="h-5 w-5 text-amber-400" />;
      case 'vib':
        return <Activity className="h-5 w-5 text-purple-400" />;
      case 'spd':
        return <Gauge className="h-5 w-5 text-cyan-400" />;
      case 'pwr':
        return <Zap className="h-5 w-5 text-emerald-400" />;
      default:
        return <Activity className="h-5 w-5 text-slate-400" />;
    }
  };

  // Select trend icon
  const getTrendIcon = () => {
    if (sensor.trend === 'up') {
      return <TrendingUp className="h-3.5 w-3.5 text-emerald-400" />;
    }
    if (sensor.trend === 'down') {
      return <TrendingDown className="h-3.5 w-3.5 text-emerald-400" />;
    }
    return <Minus className="h-3.5 w-3.5 text-slate-400" />;
  };

  return (
    <div className="bg-slate-900/80 border border-slate-800 rounded-xl p-4 shadow-sm hover:border-slate-700 transition-colors flex flex-col justify-between">
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-2.5">
          <div className="p-2 bg-slate-950/80 border border-slate-800/80 rounded-lg">
            {getIcon()}
          </div>
          <span className="text-xs font-medium text-slate-300">{sensor.name}</span>
        </div>
        <span className="px-2 py-0.5 text-[10px] font-semibold rounded bg-emerald-500/10 border border-emerald-500/30 text-emerald-400">
          {sensor.status}
        </span>
      </div>

      <div className="mt-4 flex items-baseline justify-between">
        <div>
          <span className="text-2xl font-bold font-mono tracking-tight text-slate-100">
            {sensor.value}
          </span>
          <span className="ml-1 text-xs text-slate-400 font-normal">{sensor.unit}</span>
        </div>

        <div className="flex items-center gap-1 text-xs text-slate-400 bg-slate-950/60 px-2 py-1 rounded border border-slate-800/50">
          {getTrendIcon()}
          <span className="font-mono text-[11px]">
            {sensor.trendChange > 0 ? `+${sensor.trendChange}` : sensor.trendChange}
          </span>
        </div>
      </div>
    </div>
  );
};
