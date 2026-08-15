/**
 * TwinGuard AI - Frontend Type Contracts
 * Note: These are initial frontend data models that will be aligned with the backend API.
 */

export type MachineStatus = 'operational' | 'warning' | 'critical' | 'offline';

export interface Machine {
  id: string;
  name: string;
  type: string;
  location: string;
  status: MachineStatus;
  healthScore: number;
  lastUpdated: string;
}

export interface SensorData {
  id: string;
  machineId: string;
  timestamp: string;
  temperature: number;
  vibration: number;
  pressure: number;
  rpm: number;
  powerKw: number;
}

export type RiskLevel = 'low' | 'medium' | 'high' | 'critical';

export interface Prediction {
  id: string;
  machineId: string;
  timestamp: string;
  rulHours: number; // Remaining Useful Life in hours
  failureProbability: number; // 0 to 1
  riskLevel: RiskLevel;
  predictedAnomalyType?: string;
}

export type AlertSeverity = 'info' | 'warning' | 'critical';
export type AlertStatus = 'unacknowledged' | 'acknowledged' | 'resolved';

export interface Alert {
  id: string;
  machineId: string;
  machineName: string;
  timestamp: string;
  severity: AlertSeverity;
  title: string;
  message: string;
  status: AlertStatus;
}
