/**
 * TwinGuard AI - Frontend Type Contracts & Dashboard Models
 */

export type StatusLevel = 'NORMAL' | 'WARNING' | 'CRITICAL' | 'OFFLINE';
export type RiskLevel = 'LOW RISK' | 'MEDIUM RISK' | 'HIGH RISK' | 'CRITICAL RISK';

export interface MachineOverviewData {
  id: string;
  name: string;
  type: string;
  code: string;
  status: StatusLevel;
  health: number; // Stored as a raw number e.g. 92 (for 92%)
  riskScore: number; // Raw number out of 100
  lastUpdated: string;
}

export interface SensorReading {
  id: string;
  name: string;
  value: number; // Raw numerical value e.g. 72.5
  unit: string;
  status: StatusLevel;
  trend: 'up' | 'down' | 'stable';
  trendChange: number; // e.g. +0.4 or -1.2
}

export interface TelemetryPoint {
  timestamp: string;
  time: string;
  temperature: number; // °C
  vibration: number;   // mm/s
  speed: number;       // RPM
  power: number;       // kW
}

export interface RiskAssessmentData {
  score: number;
  maxScore: number;
  level: RiskLevel;
}

export interface SignalCheck {
  id: string;
  label: string;
  isNormal: boolean;
}

export interface AIInsightData {
  headline: string;
  signals: SignalCheck[];
  recommendedAction: string;
}

export interface SystemAlert {
  id: string;
  severity: 'INFO' | 'WARNING' | 'CRITICAL';
  title: string;
  timeAgo: string;
  timestamp: string;
}

// Legacy / aligned backend contracts
export interface Machine {
  id: string;
  name: string;
  type: string;
  location: string;
  status: 'operational' | 'warning' | 'critical' | 'offline';
  healthScore: number;
  lastUpdated: string;
}
