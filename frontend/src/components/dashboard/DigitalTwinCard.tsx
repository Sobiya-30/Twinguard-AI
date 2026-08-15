import React from 'react';
import type { StatusLevel } from '../../types';
import { Cpu, ShieldCheck } from 'lucide-react';

interface DigitalTwinCardProps {
  machineName: string;
  status: StatusLevel;
  health: number; // Stored as a raw number e.g. 92
  temperature: number;
  vibration: number;
  speed: number;
}

export const DigitalTwinCard: React.FC<DigitalTwinCardProps> = ({
  machineName,
  status,
  health,
  temperature,
  vibration,
  speed,
}) => {
  // Format health number to string
  const formattedHealth = `${health}%`;

  // Status-based styling
  const getStatusBadge = () => {
    switch (status) {
      case 'NORMAL':
        return 'bg-emerald-500/10 text-emerald-400 border-emerald-500/30';
      case 'WARNING':
        return 'bg-amber-500/10 text-amber-400 border-amber-500/30';
      case 'CRITICAL':
        return 'bg-rose-500/10 text-rose-400 border-rose-500/30';
      default:
        return 'bg-slate-500/10 text-slate-400 border-slate-500/30';
    }
  };

  const statusColor = status === 'NORMAL' ? '#10b981' : status === 'WARNING' ? '#f59e0b' : '#f43f5e';

  return (
    <div className="bg-slate-900/80 border border-slate-800 rounded-xl p-5 shadow-sm space-y-4">
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-2.5">
          <div className="p-2 bg-slate-950 rounded-lg text-cyan-400">
            <Cpu className="h-5 w-5" />
          </div>
          <div>
            <h3 className="font-semibold text-slate-100 text-base">2D Digital Twin schematic</h3>
            <p className="text-xs text-slate-400">Asset telemetry mapping ({machineName})</p>
          </div>
        </div>

        <div className="flex items-center gap-2">
          <span className={`px-2.5 py-0.5 text-xs font-semibold rounded-full border ${getStatusBadge()}`}>
            {status}
          </span>
          <span className="text-xs text-slate-400 font-mono">Health: {formattedHealth}</span>
        </div>
      </div>

      {/* 2D Machine Diagram Canvas */}
      <div className="relative bg-slate-950 border border-slate-800/80 rounded-lg p-6 flex flex-col items-center justify-center overflow-hidden min-h-[220px]">
        {/* Subtle background industrial grid */}
        <div
          className="absolute inset-0 opacity-10 pointer-events-none"
          style={{
            backgroundImage: `radial-gradient(${statusColor} 1px, transparent 1px)`,
            backgroundSize: '16px 16px',
          }}
        ></div>

        <svg viewBox="0 0 500 180" className="w-full max-w-lg h-auto">
          <defs>
            {/* Soft glow filter */}
            <filter id="twin-glow" x="-20%" y="-20%" width="140%" height="140%">
              <feGaussianBlur stdDeviation="3" result="blur" />
              <feComposite in="SourceGraphic" in2="blur" operator="over" />
            </filter>
          </defs>

          {/* Machine Structural Frame Base */}
          <rect x="40" y="130" width="420" height="16" rx="4" fill="#1e293b" stroke="#334155" strokeWidth="1.5" />
          
          {/* Main Motor Assembly Housing */}
          <rect x="60" y="50" width="120" height="80" rx="8" fill="#0f172a" stroke="#334155" strokeWidth="2" />
          <rect x="70" y="60" width="100" height="60" rx="4" fill="#1e293b" opacity="0.6" />
          
          {/* Motor Fins Details */}
          <line x1="80" y1="65" x2="80" y2="115" stroke="#475569" strokeWidth="2" />
          <line x1="95" y1="65" x2="95" y2="115" stroke="#475569" strokeWidth="2" />
          <line x1="110" y1="65" x2="110" y2="115" stroke="#475569" strokeWidth="2" />
          <line x1="125" y1="65" x2="125" y2="115" stroke="#475569" strokeWidth="2" />
          <line x1="140" y1="65" x2="140" y2="115" stroke="#475569" strokeWidth="2" />

          {/* Drive Shaft Shaft Coupling */}
          <rect x="180" y="82" width="60" height="16" fill="#334155" rx="2" />
          
          {/* Subtle Shaft Rotation Indicator Line communicating Speed (RPM) */}
          <line x1="180" y1="90" x2="240" y2="90" stroke="#06b6d4" strokeWidth="3" strokeDasharray="6 4">
            <animate attributeName="stroke-dashoffset" from="0" to="20" dur="1s" repeatCount="indefinite" />
          </line>

          {/* Weaving Loom Head Gearbox */}
          <rect x="240" y="40" width="160" height="90" rx="8" fill="#0f172a" stroke="#334155" strokeWidth="2" />
          
          {/* Rotating Spindle Gear Wheel */}
          <g transform="translate(320, 85)">
            <circle r="28" fill="#1e293b" stroke="#06b6d4" strokeWidth="2" filter="url(#twin-glow)" />
            <circle r="6" fill="#06b6d4" />
            {/* Subtle RPM Spoke Rotation */}
            <g>
              <line x1="0" y1="-24" x2="0" y2="24" stroke="#06b6d4" strokeWidth="2" />
              <line x1="-24" y1="0" x2="24" y2="0" stroke="#06b6d4" strokeWidth="2" />
              <animateTransform
                attributeName="transform"
                type="rotate"
                from="0"
                to="360"
                dur={`${Math.max(0.4, 6000 / (speed || 1450))}s`}
                repeatCount="indefinite"
              />
            </g>
          </g>

          {/* Telemetry Sensor Node Markers */}
          {/* 1. Temp Sensor Node on Motor */}
          <circle cx="120" cy="50" r="6" fill="#f59e0b" stroke="#0f172a" strokeWidth="2" />
          <line x1="120" y1="50" x2="120" y2="25" stroke="#f59e0b" strokeWidth="1" strokeDasharray="2 2" />
          <text x="120" y="18" fill="#fbbf24" fontSize="10" textAnchor="middle" fontFamily="monospace">
            {temperature}°C
          </text>

          {/* 2. Vibration Sensor Node on Gearbox */}
          <circle cx="280" cy="40" r="6" fill="#a855f7" stroke="#0f172a" strokeWidth="2" />
          <line x1="280" y1="40" x2="280" y2="25" stroke="#a855f7" strokeWidth="1" strokeDasharray="2 2" />
          <text x="280" y="18" fill="#c084fc" fontSize="10" textAnchor="middle" fontFamily="monospace">
            {vibration} mm/s
          </text>

          {/* 3. Speed Encoder Node */}
          <circle cx="390" cy="85" r="6" fill="#06b6d4" stroke="#0f172a" strokeWidth="2" />
          <line x1="390" y1="85" x2="430" y2="85" stroke="#06b6d4" strokeWidth="1" strokeDasharray="2 2" />
          <text x="435" y="88" fill="#22d3ee" fontSize="10" textAnchor="start" fontFamily="monospace">
            {speed} RPM
          </text>

          {/* Machine Status Pulse Overlay (Communicating Telemetry Status) */}
          <circle cx="320" cy="85" r="36" fill="none" stroke={statusColor} strokeWidth="1.5" opacity="0.4">
            <animate attributeName="r" values="30;42;30" dur="3s" repeatCount="indefinite" />
            <animate attributeName="opacity" values="0.6;0.1;0.6" dur="3s" repeatCount="indefinite" />
          </circle>
        </svg>

        {/* Legend */}
        <div className="flex items-center gap-4 text-[11px] text-slate-400 mt-2">
          <span className="flex items-center gap-1">
            <span className="h-2 w-2 rounded-full bg-amber-400"></span> Temp Sensor
          </span>
          <span className="flex items-center gap-1">
            <span className="h-2 w-2 rounded-full bg-purple-400"></span> Vibration Node
          </span>
          <span className="flex items-center gap-1">
            <span className="h-2 w-2 rounded-full bg-cyan-400"></span> Speed Encoder
          </span>
          <span className="flex items-center gap-1 text-slate-300">
            <ShieldCheck className="h-3 w-3 text-emerald-400" /> Digital Twin Active
          </span>
        </div>
      </div>
    </div>
  );
};
