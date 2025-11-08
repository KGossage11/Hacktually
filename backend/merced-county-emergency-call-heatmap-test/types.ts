export enum CallType {
  HIGH = 'HIGH',
  LOW = 'LOW'
}

export interface EmergencyCall {
  id: string;
  lat: number;
  lng: number;
  type: CallType;
  intensity: number; // Re-enabled for heatmap
  timestamp: Date;
}

export interface CallTypeInfo {
  type: CallType;
  label: string;
  color: string;
}

export interface Hotspot {
  name: string;
  lat: number;
  lng: number;
  weight: number;
  highPriorityBias: number;
}