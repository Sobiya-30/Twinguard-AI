import React, { useState } from 'react';
import {
  ResponsiveContainer,
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
} from 'recharts';
import type { TelemetryPoint } from '../../types';
import { Activity, Thermometer, Gauge, Zap } from 'lucide-react';

interface SensorTrendChartProps {
  data: TelemetryPoint[];
}

type MetricKey = 'temperature' | 'vibration' | 'speed' | 'power';

interface MetricConfig {
  key: MetricKey;
  label: string;
  unit: string;
  color: string;
  stroke: string;
  icon: React.ReactNode;
}

export const SensorTrendChart: React.FC<SensorTrendChartProps> = ({ data }) => {
  const [activeMetric, setActiveMetric] = useState<MetricKey>('temperature');

  const metrics: Record<MetricKey, MetricConfig> = {
    temperature: {
      key: 'temperature',
      label: 'Temperature',
      unit: '°C',
      color: '#f59e0b',
      stroke: '#fbbf24',
      icon: <Thermometer className="h-4 w-4" />,
    },
    vibration: {
      key: 'vibration',
      label: 'Vibration',
      unit: 'mm/s',
      color: '#c084fc',
      stroke: '#a855f7',
      icon: <Activity className="h-4 w-4" />,
    },
    speed: {
      key: 'speed',
      label: 'Speed',
      unit: 'RPM',
      color: '#22d3ee',
      stroke: '#06b6d4',
      icon: <Gauge className="h-4 w-4" />,
    },
    power: {
      key: 'power',
      label: 'Power',
      unit: 'kW',
      color: '#34d399',
      stroke: '#10b981',
      icon: <Zap className="h-4 w-4" />,
    },
  };

  const currentMetric = metrics[activeMetric];

  return (
    <div className="bg-slate-900/80 border border-slate-800 rounded-xl p-5 shadow-sm space-y-4">
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
        <div>
          <h3 className="font-semibold text-slate-100 text-base">Telemetry Trend Charts</h3>
          <p className="text-xs text-slate-400">Historical sensor telemetry (35 minutes baseline)</p>
        </div>

        {/* Metric Switcher Tabs */}
        <div className="flex items-center gap-1 bg-slate-950/80 p-1 rounded-lg border border-slate-800/80">
          {(Object.keys(metrics) as MetricKey[]).map((key) => {
            const m = metrics[key];
            const isActive = activeMetric === key;
            return (
              <button
                key={key}
                onClick={() => setActiveMetric(key)}
                className={`flex items-center gap-1.5 px-2.5 py-1 rounded text-xs font-medium transition-all ${
                  isActive
                    ? 'bg-slate-800 text-slate-100 shadow-sm border border-slate-700'
                    : 'text-slate-400 hover:text-slate-200'
                }`}
              >
                <span style={{ color: m.color }}>{m.icon}</span>
                <span>{m.label}</span>
              </button>
            );
          })}
        </div>
      </div>

      {/* Recharts Canvas */}
      <div className="h-64 w-full pt-2">
        <ResponsiveContainer width="100%" height="100%">
          <LineChart data={data} margin={{ top: 10, right: 10, left: -20, bottom: 0 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="#1e293b" vertical={false} />
            <XAxis
              dataKey="time"
              stroke="#64748b"
              fontSize={11}
              tickLine={false}
              axisLine={{ stroke: '#334155' }}
            />
            <YAxis
              stroke="#64748b"
              fontSize={11}
              tickLine={false}
              axisLine={{ stroke: '#334155' }}
              domain={['auto', 'auto']}
            />
            <Tooltip
              contentStyle={{
                backgroundColor: '#0f172a',
                borderColor: '#334155',
                borderRadius: '8px',
                color: '#f8fafc',
                fontSize: '12px',
                boxShadow: '0 4px 6px -1px rgba(0, 0, 0, 0.5)',
              }}
              formatter={(val) => [`${val ?? 0} ${currentMetric.unit}`, currentMetric.label]}
              labelFormatter={(label) => `Time: ${label}`}
            />
            <Line
              type="monotone"
              dataKey={currentMetric.key}
              stroke={currentMetric.stroke}
              strokeWidth={2}
              dot={false}
              activeDot={{ r: 5, fill: currentMetric.color, stroke: '#0f172a', strokeWidth: 2 }}
            />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
};
