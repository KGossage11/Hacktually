
export enum CallType { // severity/priority
  // MEDICAL = 'MEDICAL',
  // FIRE = 'FIRE',
  // POLICE = 'POLICE',
  // TRAFFIC = 'TRAFFIC',
  HIGH = 'HIGH',
  LOW = 'LOW'
}

export interface EmergencyCall {
  id: string;
  lat: number;
  lng: number;
  type: CallType;
  // intensity: number;
  timestamp: Date;
}

export interface CallTypeInfo {
  type: CallType;
  label: string;
  color: string;
}
