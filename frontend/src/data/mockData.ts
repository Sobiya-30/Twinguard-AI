import type {
  MachineOverviewData,
  SensorReading,
  TelemetryPoint,
  RiskAssessmentData,
  AIInsightData,
  SystemAlert,
} from '../types';

export const mockMachineOverview: MachineOverviewData = {
  id: 'loom-01',
  name: 'Loom-01',
  type: 'Textile Weaving Machine',
  code: 'M001',
  status: 'NORMAL',
  health: 92, // Raw numerical health score
  riskScore: 14, // Raw numerical risk score out of 100
  lastUpdated: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit', second: '2-digit' }),
};

export const mockSensorReadings: SensorReading[] = [
  {
    id: 'temp',
    name: 'Temperature',
    value: 72.5,
    unit: '°C',
    status: 'NORMAL',
    trend: 'stable',
    trendChange: 0.2,
  },
  {
    id: 'vib',
    name: 'Vibration',
    value: 3.2,
    unit: 'mm/s',
    status: 'NORMAL',
    trend: 'stable',
    trendChange: -0.1,
  },
  {
    id: 'spd',
    name: 'Speed',
    value: 1450,
    unit: 'RPM',
    status: 'NORMAL',
    trend: 'stable',
    trendChange: 5,
  },
  {
    id: 'pwr',
    name: 'Power Consumption',
    value: 3.1,
    unit: 'kW',
    status: 'NORMAL',
    trend: 'stable',
    trendChange: 0.05,
  },
];

// Generate realistic time-series data with 35 historical readings
export const mockTelemetryHistory: TelemetryPoint[] = Array.from({ length: 35 }, (_, i) => {
  const minuteAgo = 35 - i;
  const now = new Date(Date.now() - minuteAgo * 60 * 1000);
  const timeStr = now.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  
  // Sine/random micro-fluctuations around stable baseline
  const tempVariance = Math.sin(i * 0.4) * 1.5 + (Math.random() - 0.5) * 0.4;
  const vibVariance = Math.cos(i * 0.3) * 0.2 + (Math.random() - 0.5) * 0.1;
  const spdVariance = Math.sin(i * 0.5) * 10 + (Math.random() - 0.5) * 4;
  const pwrVariance = Math.cos(i * 0.2) * 0.12 + (Math.random() - 0.5) * 0.05;

  return {
    timestamp: now.toISOString(),
    time: timeStr,
    temperature: parseFloat((71.5 + tempVariance).toFixed(1)),
    vibration: parseFloat((3.15 + vibVariance).toFixed(2)),
    speed: Math.round(1448 + spdVariance),
    power: parseFloat((3.08 + pwrVariance).toFixed(2)),
  };
});

export const mockRiskAssessment: RiskAssessmentData = {
  score: 14,
  maxScore: 100,
  level: 'LOW RISK',
};

export const mockAIInsight: AIInsightData = {
  headline: 'Machine operating within expected behavior.',
  signals: [
    { id: '1', label: 'Temperature stable', isNormal: true },
    { id: '2', label: 'Vibration within baseline', isNormal: true },
    { id: '3', label: 'Speed stable', isNormal: true },
    { id: '4', label: 'Power consumption normal', isNormal: true },
  ],
  recommendedAction: 'Continue normal monitoring.',
};

export const mockRecentAlerts: SystemAlert[] = [
  {
    id: 'alt-101',
    severity: 'WARNING',
    title: 'Temperature trending upward',
    timeAgo: '10 minutes ago',
    timestamp: new Date(Date.now() - 10 * 60 * 1000).toISOString(),
  },
  {
    id: 'alt-102',
    severity: 'INFO',
    title: 'Routine monitoring active',
    timeAgo: '25 minutes ago',
    timestamp: new Date(Date.now() - 25 * 60 * 1000).toISOString(),
  },
];
