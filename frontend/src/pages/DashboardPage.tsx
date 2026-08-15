import React from 'react';
import {
  mockMachineOverview,
  mockSensorReadings,
  mockTelemetryHistory,
  mockRiskAssessment,
  mockAIInsight,
  mockRecentAlerts,
} from '../data/mockData';

import { DashboardHeader } from '../components/dashboard/DashboardHeader';
import { MachineOverviewCard } from '../components/dashboard/MachineOverviewCard';
import { SensorCard } from '../components/dashboard/SensorCard';
import { SensorTrendChart } from '../components/dashboard/SensorTrendChart';
import { DigitalTwinCard } from '../components/dashboard/DigitalTwinCard';
import { RiskScoreCard } from '../components/dashboard/RiskScoreCard';
import { AIInsightCard } from '../components/dashboard/AIInsightCard';
import { RecentAlertsCard } from '../components/dashboard/RecentAlertsCard';

export const DashboardPage: React.FC = () => {
  return (
    <div className="space-y-6 max-w-7xl mx-auto pb-10">
      {/* 1. Header with Live Badge & Context */}
      <DashboardHeader
        machineName={mockMachineOverview.name}
        lastUpdated={mockMachineOverview.lastUpdated}
      />

      {/* 2. Prominent Machine Overview */}
      <MachineOverviewCard machine={mockMachineOverview} />

      {/* 3. Four Live Sensor Cards Grid */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        {mockSensorReadings.map((sensor) => (
          <SensorCard key={sensor.id} sensor={sensor} />
        ))}
      </div>

      {/* Main Responsive Grid Layout */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Left / Primary Column (2 Columns wide on LG screens) */}
        <div className="lg:col-span-2 space-y-6">
          {/* 4. Sensor Trend Charts */}
          <SensorTrendChart data={mockTelemetryHistory} />

          {/* 5. 2D Digital Twin Visualization */}
          <DigitalTwinCard
            machineName={mockMachineOverview.name}
            status={mockMachineOverview.status}
            health={mockMachineOverview.health}
            temperature={mockSensorReadings[0].value}
            vibration={mockSensorReadings[1].value}
            speed={mockSensorReadings[2].value}
          />
        </div>

        {/* Right / Secondary Column (1 Column wide on LG screens) */}
        <div className="space-y-6">
          {/* 6. AI Machine Risk Score */}
          <RiskScoreCard risk={mockRiskAssessment} />

          {/* 7. AI Explanation Insights */}
          <AIInsightCard insight={mockAIInsight} />

          {/* 8. Recent System Alerts */}
          <RecentAlertsCard alerts={mockRecentAlerts} />
        </div>
      </div>
    </div>
  );
};
